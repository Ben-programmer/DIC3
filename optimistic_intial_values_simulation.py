import numpy as np
import matplotlib.pyplot as plt

def run_optimistic_initial_values_simulation():
    budget = 10000
    means = {'A': 0.8, 'B': 0.7, 'C': 0.5}
    arm_names = list(means.keys())
    true_means = np.array(list(means.values()))
    k = len(true_means)
    
    # === 對照組：完全只投其中一台機器的變化 ===
    baseline_A = np.cumsum(np.random.binomial(1, means['A'], budget)) / np.arange(1, budget + 1)
    baseline_B = np.cumsum(np.random.binomial(1, means['B'], budget)) / np.arange(1, budget + 1)
    baseline_C = np.cumsum(np.random.binomial(1, means['C'], budget)) / np.arange(1, budget + 1)
    
    # === Optimistic Initial Values (OIV) 策略 ===
    # 設定較高的初始預估值 Q(a) = 5.0 (大於真實預期)
    # 並將初始次數設為 1，避免第一次更新完全洗掉初始高估值，促使早期探索
    Q = np.array([5.0, 5.0, 5.0]) 
    N = np.ones(k)
    
    all_rewards = np.zeros(budget)
    
    for t in range(budget):
        # 選擇當前擁有最大預估值的機器 (Tie-breaking 可以隨機，這裡用 np.argmax 會取第一個最大值)
        action = np.argmax(Q)
        
        # 互動取得真實獎勵
        reward = np.random.binomial(1, true_means[action])
        all_rewards[t] = reward
        
        # 更新次數與 Q 值預估
        N[action] += 1
        Q[action] += (reward - Q[action]) / N[action]

    oiv_returns = np.cumsum(all_rewards) / np.arange(1, budget + 1)
    total_reward = all_rewards.sum()
    
    # 使用拉動最多次的 arm 視為最後認為的勝出者
    best_arm_idx = np.argmax(N)
    winner = arm_names[best_arm_idx]
    
    return total_reward, oiv_returns, winner, baseline_A, baseline_B, baseline_C, Q, N

if __name__ == "__main__":
    # 執行模擬
    total_reward, oiv_returns, winner, ret_A, ret_B, ret_C, final_Q, pull_counts = run_optimistic_initial_values_simulation()

    print(f"勝出機台: Bandit {winner} (拉動次數最多)")
    print(f"各機台拉動次數: A={int(pull_counts[0]-1)}, B={int(pull_counts[1]-1)}, C={int(pull_counts[2]-1)}")
    print(f"各機台最終估計值 (Q): A={final_Q[0]:.3f}, B={final_Q[1]:.3f}, C={final_Q[2]:.3f}")
    print(f"總累計報酬: ${total_reward}")

    # === 繪製效能折線圖 (白色簡約風格) ===
    plt.style.use('default')
    fig, ax = plt.subplots(figsize=(10, 6))

    x = np.arange(1, 10001)

    # 畫出獨立的 Bandit 軌跡 (使用不同顏色)
    ax.plot(x, ret_A, label='Bandit A Only (0.8)', color='#ff7f0e', alpha=0.5, linewidth=1.2)
    ax.plot(x, ret_B, label='Bandit B Only (0.7)', color='#2ca02c', alpha=0.5, linewidth=1.2)
    ax.plot(x, ret_C, label='Bandit C Only (0.5)', color='#9467bd', alpha=0.5, linewidth=1.2)

    # 主要強調的 OIV 策略線
    ax.plot(x, oiv_returns, label='Optimistic Initial Values', color='#d62728', linewidth=2.5)

    ax.axhline(y=0.8, color='black', linestyle='--', label='Optimal Expected (0.8)', linewidth=1)

    ax.set_title(f'Bandit Optimistic Initial Values Simulation\nWinner: {winner} | Strategy Final Return: {oiv_returns[-1]:.4f}', fontsize=14, pad=10)
    ax.set_xlabel('Dollars Spent (Pulls)', fontsize=12)
    ax.set_ylabel('Cumulative Average Return', fontsize=12)
    ax.set_ylim(0.45, 0.9)

    # 去除多餘邊框 (簡約風)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.legend(loc='lower right', frameon=False, fontsize=10)

    plt.tight_layout()
    # 將結果輸出儲存到資料夾 (避免 plt.show 卡住腳本)
    plt.savefig('optimistic_simulation_result.png', dpi=300, bbox_inches='tight') 

    # === 繪圖 2: True Mean vs Estimated Mean ===
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    labels = ['Bandit A', 'Bandit B', 'Bandit C']
    true_vals = [0.8, 0.7, 0.5]
    est_vals = final_Q.tolist()

    x_idx = np.arange(len(labels))
    width = 0.35

    ax2.bar(x_idx - width/2, true_vals, width, label='True Mean', color='#8bd3c7')
    ax2.bar(x_idx + width/2, est_vals, width, label='Estimated Mean (OIV)', color='#fd7f6f')

    ax2.set_ylabel('Reward Probability / Q-value', fontsize=12)
    ax2.set_title('True Mean vs Estimated Mean\n(Estimated from Optimistic Initial Values)', fontsize=14, pad=10)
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
    plt.savefig('optimistic_mean_comparison.png', dpi=300, bbox_inches='tight')
