# Softmax / Boltzmann 模擬測試

## User

參考@[/Users/benlu/Desktop/NCHU/02-資訊工程學系/114-2/深度強化學習/DIC3/ab_test_simulation.py]，新增softmax_boltzmann_simulation.py，採用Softmax / Boltzmann策略模擬，輸出圖檔到此資料夾。

以下為Softmax / Boltzmann策略的描述

根据估值归一化成概率选择：

[

P(i) = \frac{e^{Q(i)/τ}}{\sum_j e^{Q(j)/τ}}

]

τ 越大，分布越均匀 → 更多探索

## Assistant

```python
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
```

已建立 `softmax_boltzmann_simulation.py` 並成功執行，輸出兩張圖到資料夾：

- **`softmax_simulation_result.png`** — 不同 τ 值的累積平均回報折線圖
- **`softmax_mean_comparison.png`** — True Mean vs Estimated Mean 長條圖 (τ=0.1)

執行結果：

```
τ = 0.01 | 總累計報酬: $6996 | 最終平均: 0.6996
  估計值 Q = [0.     0.6996 0.    ], 拉取次數 N = [    0. 10000.     0.]
τ = 0.10 | 總累計報酬: $7942 | 最終平均: 0.7942
  估計值 Q = [0.79752531 0.72093023 0.3877551 ], 拉取次數 N = [9779.  172.   49.]
τ = 0.50 | 總累計報酬: $6999 | 最終平均: 0.6999
  估計值 Q = [0.8111578  0.69659353 0.49333925], 拉取次數 N = [4284. 3464. 2252.]
τ = 1.00 | 總累計報酬: $6806 | 最終平均: 0.6806
  估計值 Q = [0.79412557 0.70825064 0.49275887], 拉取次數 N = [3711. 3527. 2762.]
```

從結果可以觀察到：

| τ | 最終平均 | 行為 |
|---|---------|------|
| 0.01 | 0.6996 | 太貪心，過早鎖定某臂（甚至鎖錯） |
| **0.10** | **0.7942** | **最佳平衡，接近最優 0.8** |
| 0.50 | 0.6999 | 探索太多，拉取分散 |
| 1.00 | 0.6806 | 幾乎均勻探索，表現最差 |

τ=0.1 是這組參數下的甜蜜點，符合理論：τ 越小越貪心、τ 越大越均勻探索。

## User

不要改動任何內容，同時保持格式，把整個目前的對話匯出到 ./SoftmaxBoltzmann模擬測試.md
