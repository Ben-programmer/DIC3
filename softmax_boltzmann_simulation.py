import numpy as np
import matplotlib.pyplot as plt

def softmax(Q, tau):
    """計算 Softmax / Boltzmann 機率分佈"""
    exp_q = np.exp(Q / tau)
    return exp_q / exp_q.sum()

def run_softmax_simulation(tau=0.1):
    budget = 10000
    means = {'A': 0.8, 'B': 0.7, 'C': 0.5}
    arms = list(means.keys())
    n_arms = len(arms)

    # === 對照組：完全只投其中一台機器的變化 ===
    baseline_A = np.cumsum(np.random.binomial(1, means['A'], budget)) / np.arange(1, budget + 1)
    baseline_B = np.cumsum(np.random.binomial(1, means['B'], budget)) / np.arange(1, budget + 1)
    baseline_C = np.cumsum(np.random.binomial(1, means['C'], budget)) / np.arange(1, budget + 1)

    # === Softmax / Boltzmann 策略 ===
    Q = np.zeros(n_arms)        # 各臂的估計值
    N = np.zeros(n_arms)        # 各臂被拉的次數
    rewards = np.zeros(budget)

    for t in range(budget):
        probs = softmax(Q, tau)
        chosen = np.random.choice(n_arms, p=probs)

        reward = np.random.binomial(1, means[arms[chosen]])
        rewards[t] = reward

        N[chosen] += 1
        Q[chosen] += (reward - Q[chosen]) / N[chosen]  # incremental mean update

    softmax_returns = np.cumsum(rewards) / np.arange(1, budget + 1)
    total_reward = rewards.sum()

    return total_reward, softmax_returns, Q, N, baseline_A, baseline_B, baseline_C

# === 執行多個 τ 的模擬 ===
taus = [0.01, 0.1, 0.5, 1.0]
results = {}
for tau in taus:
    total_reward, softmax_returns, Q, N, ret_A, ret_B, ret_C = run_softmax_simulation(tau)
    results[tau] = {
        'total_reward': total_reward,
        'returns': softmax_returns,
        'Q': Q,
        'N': N,
    }
    print(f"τ = {tau:.2f} | 總累計報酬: ${total_reward:.0f} | 最終平均: {softmax_returns[-1]:.4f}")
    print(f"  估計值 Q = {Q}, 拉取次數 N = {N}")

# === 繪製效能折線圖 ===
plt.style.use('default')
fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(1, 10001)

# 對照組軌跡
ax.plot(x, ret_A, label='Bandit A Only (0.8)', color='#ff7f0e', alpha=0.4, linewidth=1)
ax.plot(x, ret_B, label='Bandit B Only (0.7)', color='#2ca02c', alpha=0.4, linewidth=1)
ax.plot(x, ret_C, label='Bandit C Only (0.5)', color='#9467bd', alpha=0.4, linewidth=1)

# 各 τ 的 Softmax 策略線
colors = ['#1f77b4', '#d62728', '#e377c2', '#17becf']
for i, tau in enumerate(taus):
    ax.plot(x, results[tau]['returns'], label=f'Softmax τ={tau}', color=colors[i], linewidth=2)

ax.axhline(y=0.8, color='black', linestyle='--', label='Optimal Expected (0.8)', linewidth=1)

ax.set_title('Softmax / Boltzmann Strategy Simulation\n(Multiple τ values)', fontsize=14, pad=10)
ax.set_xlabel('Dollars Spent (Pulls)', fontsize=12)
ax.set_ylabel('Cumulative Average Return', fontsize=12)
ax.set_ylim(0.3, 0.9)

ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right', frameon=False, fontsize=9)

plt.tight_layout()
plt.savefig('softmax_simulation_result.png', dpi=300, bbox_inches='tight')

# === 繪圖 2: True Mean vs Estimated Mean (使用 τ=0.1 的結果) ===
fig2, ax2 = plt.subplots(figsize=(8, 5))
labels = ['Bandit A', 'Bandit B', 'Bandit C']
true_vals = [0.8, 0.7, 0.5]
est_vals = list(results[0.1]['Q'])

x_idx = np.arange(len(labels))
width = 0.35

ax2.bar(x_idx - width/2, true_vals, width, label='True Mean', color='#8bd3c7')
ax2.bar(x_idx + width/2, est_vals, width, label='Estimated Mean (τ=0.1)', color='#fd7f6f')

ax2.set_ylabel('Reward Probability', fontsize=12)
ax2.set_title('Softmax / Boltzmann: True Mean vs Estimated Mean\n(τ=0.1, 10,000 pulls)', fontsize=14, pad=10)
ax2.set_xticks(x_idx)
ax2.set_xticklabels(labels, fontsize=11)
ax2.set_ylim(0, 1.05)

ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.legend(frameon=False, loc='upper right')

for i, v in enumerate(true_vals):
    ax2.text(x_idx[i] - width/2, v + 0.015, f'{v:.2f}', ha='center', fontsize=10)
for i, v in enumerate(est_vals):
    ax2.text(x_idx[i] + width/2, v + 0.015, f'{v:.3f}', ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('softmax_mean_comparison.png', dpi=300, bbox_inches='tight')

plt.show()
