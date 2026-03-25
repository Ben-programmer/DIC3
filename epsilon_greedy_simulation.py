import numpy as np
import matplotlib.pyplot as plt

def run_epsilon_greedy_simulation(epsilon=0.1):
    budget = 10000
    arms = ['A', 'B', 'C']
    means = {'A': 0.8, 'B': 0.7, 'C': 0.5}
    
    # === 對照組：完全只投其中一台機器的變化 ===
    baseline_A = np.cumsum(np.random.binomial(1, means['A'], budget)) / np.arange(1, budget + 1)
    baseline_B = np.cumsum(np.random.binomial(1, means['B'], budget)) / np.arange(1, budget + 1)
    baseline_C = np.cumsum(np.random.binomial(1, means['C'], budget)) / np.arange(1, budget + 1)
    
    # === epsilon-greedy 策略 ===
    q_values = {arm: 0.0 for arm in arms}
    counts = {arm: 0 for arm in arms}
    rewards = np.zeros(budget)
    
    for i in range(budget):
        if np.random.rand() < epsilon:
            # Exploration: 隨機選擇
            action = np.random.choice(arms)
        else:
            # Exploitation: 選擇當前 Q 值最高的機器 (若有平手則隨機)
            max_q = max(q_values.values())
            best_arms = [arm for arm in arms if q_values[arm] == max_q]
            action = np.random.choice(best_arms)
        
        # 取得報酬
        reward = np.random.binomial(1, means[action])
        rewards[i] = reward
        
        # 更新計次與 Q 值
        counts[action] += 1
        q_values[action] += (reward - q_values[action]) / counts[action]
        
    epsilon_greedy_returns = np.cumsum(rewards) / np.arange(1, budget + 1)
    total_reward = rewards.sum()
    
    return total_reward, epsilon_greedy_returns, q_values, baseline_A, baseline_B, baseline_C, counts

# 執行模擬
epsilon = 0.1
total_reward, epsilon_returns, q_values, ret_A, ret_B, ret_C, counts = run_epsilon_greedy_simulation(epsilon)

# 找出最後 Q 值最高的機器
winner = max(q_values, key=q_values.get)

print(f"最優機台: Bandit A (0.8)")
print(f"最終預估最高機台: Bandit {winner} (預估機率: {q_values[winner]:.3f})")
print(f"各機台拉動次數: {counts}")
print(f"總累計報酬: ${total_reward}")

# === 繪製效能折線圖 (白色簡約風格) ===
plt.style.use('default')
fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(1, 10001)

# 畫出獨立的 Bandit 軌跡 (使用不同顏色)
ax.plot(x, ret_A, label='Bandit A Only (0.8)', color='#ff7f0e', alpha=0.5, linewidth=1.2)
ax.plot(x, ret_B, label='Bandit B Only (0.7)', color='#2ca02c', alpha=0.5, linewidth=1.2)
ax.plot(x, ret_C, label='Bandit C Only (0.5)', color='#9467bd', alpha=0.5, linewidth=1.2)

# 主要強調的 ε-greedy 策略線
ax.plot(x, epsilon_returns, label=f'ε-Greedy Strategy (ε={epsilon})', color='#1f77b4', linewidth=2.5)

ax.axhline(y=0.8, color='black', linestyle='--', label='Optimal Expected (0.8)', linewidth=1)

ax.set_title(f'ε-Greedy Simulation\nWinner (Est.): {winner} | Strategy Final Return: {epsilon_returns[-1]:.4f}', fontsize=14, pad=10)
ax.set_xlabel('Dollars Spent (Pulls)', fontsize=12)
ax.set_ylabel('Cumulative Average Return', fontsize=12)
ax.set_ylim(0.45, 0.9)

# 去除多餘邊框 (簡約風)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right', frameon=False, fontsize=10)

plt.tight_layout()
plt.savefig('epsilon_greedy_simulation_result.png', dpi=300, bbox_inches='tight')

# === 繪圖 2: True Mean vs Estimated Mean ===
fig2, ax2 = plt.subplots(figsize=(8, 5))
labels = ['Bandit A', 'Bandit B', 'Bandit C']
true_vals = [0.8, 0.7, 0.5]
# 這裡使用 epsilon-greedy 過程中估計的 Q 值作為 Estimated Mean
est_vals = [q_values['A'], q_values['B'], q_values['C']]

x_idx = np.arange(len(labels))
width = 0.35

ax2.bar(x_idx - width/2, true_vals, width, label='True Mean', color='#8bd3c7')
ax2.bar(x_idx + width/2, est_vals, width, label='Estimated Mean (Q-values)', color='#fd7f6f')

ax2.set_ylabel('Reward Probability', fontsize=12)
ax2.set_title(f'True Mean vs Estimated Mean\n(Estimated from ε-Greedy Q-values)', fontsize=14, pad=10)
ax2.set_xticks(x_idx)
ax2.set_xticklabels(labels, fontsize=11)
ax2.set_ylim(0, 1.05)

ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.legend(frameon=False, loc='upper right')

# 在長條圖上方標註具體數值
for i, v in enumerate(true_vals):
    ax2.text(x_idx[i] - width/2, v + 0.015, f'{v:.2f}', ha='center', fontsize=10)
for i, v in enumerate(est_vals):
    ax2.text(x_idx[i] + width/2, v + 0.015, f'{v:.3f}', ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('epsilon_greedy_mean_comparison.png', dpi=300, bbox_inches='tight')

# plt.show() # 如果需要開啟視窗請解除註解
