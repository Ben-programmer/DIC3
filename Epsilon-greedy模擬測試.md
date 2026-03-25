**USER:**
參考@[/Users/benlu/Desktop/NCHU/02-資訊工程學系/114-2/深度強化學習/DIC3/ab_test_simulation.py] ，採用ε‑Greedy 策略，並新增epsilon_greedy_simulation.py，並執行，輸出圖檔到此資料夾。

**ASSISTANT:**
已為你建立並執行 `epsilon_greedy_simulation.py`，採用 $\epsilon$-Greedy 策略（設定 $\epsilon = 0.1$）。

程式執行結果如下：
```
最優機台: Bandit A (0.8)
最終預估最高機台: Bandit A (預估機率: 0.797)
各機台拉動次數: {'A': 8034, 'B': 1588, 'C': 378}
總累計報酬: $7700.0
```

生成的兩張圖檔也已輸出至相同資料夾中：
1. `epsilon_greedy_simulation_result.png` (累積報酬軌跡)
2. `epsilon_greedy_mean_comparison.png` (真實期望值與 Q-value 估計值比較)

> **說明**：$\epsilon$-Greedy 在每次探索時（10%機率）會完全隨機挑選機台，剩餘的（90%機率）只投資目前預期報酬（Q 值）最高的機台。因此相比純 A/B Test 在測試階段的強制分配，它能在更早期就將大部分預算傾向表現較佳的機台 (A)。

**USER:**
不要改動任何內容，同時保持格式，把整個目前的對話匯出到 ./Epsilon-greedy模擬測試.md
