import numpy as np
import matplotlib.pyplot as plt

def run_ab_test_simulation():
    budget = 10000
    test_budget = 2000
    means = {'A': 0.8, 'B': 0.7, 'C': 0.5}
    
    # === 對照組：完全只投其中一台機器的變化 ===
    baseline_A = np.cumsum(np.random.binomial(1, means['A'], budget)) / np.arange(1, budget + 1)
    baseline_B = np.cumsum(np.random.binomial(1, means['B'], budget)) / np.arange(1, budget + 1)
    baseline_C = np.cumsum(np.random.binomial(1, means['C'], budget)) / np.arange(1, budget + 1)
    
    # === 階段 1: A/B 測試 ===
    pulls_per_arm = test_budget // 2
    res_A = np.random.binomial(1, means['A'], pulls_per_arm)
    res_B = np.random.binomial(1, means['B'], pulls_per_arm)
    
    test_phase_rewards = np.empty(test_budget)
    test_phase_rewards[0::2] = res_A
    test_phase_rewards[1::2] = res_B
    
    mean_A = res_A.mean()
    mean_B = res_B.mean()
    winner = 'A' if mean_A > mean_B else 'B'
    
    # === 階段 2: 剩餘預算純利用 ===
    remaining_budget = budget - test_budget
    exploit_rewards = np.random.binomial(1, means[winner], remaining_budget)
    
    # 合併結果計算策略軌跡
    all_rewards = np.concatenate([test_phase_rewards, exploit_rewards])
    ab_test_returns = np.cumsum(all_rewards) / np.arange(1, budget + 1)
    total_reward = all_rewards.sum()
    
    return total_reward, ab_test_returns, winner, baseline_A, baseline_B, baseline_C

# 執行模擬
total_reward, ab_returns, winner, ret_A, ret_B, ret_C = run_ab_test_simulation()

print(f"勝出機台: Bandit {winner}")
print(f"總累計報酬: ${total_reward}")

# === 繪製效能折線圖 (白色簡約風格) ===
plt.style.use('default')
fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(1, 10001)

# 畫出獨立的 Bandit 軌跡 (使用不同顏色)
ax.plot(x, ret_A, label='Bandit A Only (0.8)', color='#ff7f0e', alpha=0.5, linewidth=1.2)
ax.plot(x, ret_B, label='Bandit B Only (0.7)', color='#2ca02c', alpha=0.5, linewidth=1.2)
ax.plot(x, ret_C, label='Bandit C Only (0.5)', color='#9467bd', alpha=0.5, linewidth=1.2)

# 主要強調的 A/B 測試策略線
ax.plot(x, ab_returns, label='A/B Test Strategy', color='#1f77b4', linewidth=2.5)

ax.axhline(y=0.8, color='black', linestyle='--', label='Optimal Expected (0.8)', linewidth=1)
ax.axvline(x=2000, color='#d62728', linestyle=':', label='End of A/B Test ($2000)', linewidth=1.5)

ax.set_title(f'Bandit A/B Test Simulation\nWinner: {winner} | Strategy Final Return: {ab_returns[-1]:.4f}', fontsize=14, pad=10)
ax.set_xlabel('Dollars Spent (Pulls)', fontsize=12)
ax.set_ylabel('Cumulative Average Return', fontsize=12)
ax.set_ylim(0.45, 0.9)

# 去除多餘邊框 (簡約風)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right', frameon=False, fontsize=10)

plt.tight_layout()
plt.savefig('simulation_result.png', dpi=300, bbox_inches='tight') # 將結果輸出儲存到資料夾

# === 繪圖 2: True Mean vs Estimated Mean ===
fig2, ax2 = plt.subplots(figsize=(8, 5))
labels = ['Bandit A', 'Bandit B', 'Bandit C']
true_vals = [0.8, 0.7, 0.5]
# 這裡使用 Baseline 10,000 次試驗的最終平均值作為 Estimated Mean
est_vals = [ret_A[-1], ret_B[-1], ret_C[-1]]

x_idx = np.arange(len(labels))
width = 0.35

ax2.bar(x_idx - width/2, true_vals, width, label='True Mean', color='#8bd3c7')
ax2.bar(x_idx + width/2, est_vals, width, label='Estimated Mean', color='#fd7f6f')

ax2.set_ylabel('Reward Probability', fontsize=12)
ax2.set_title('True Mean vs Estimated Mean\n(Estimated from 10,000 baseline pulls)', fontsize=14, pad=10)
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
plt.savefig('mean_comparison.png', dpi=300, bbox_inches='tight')

plt.show() # 一次彈出兩張圖表
