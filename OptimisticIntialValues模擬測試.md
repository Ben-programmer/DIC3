**User**: 
參考@[/Users/benlu/Desktop/NCHU/02-資訊工程學系/114-2/深度強化學習/DIC3/ab_test_simulation.py]，新增optimistic_intial_values_simulation.py，採用Optimistic Initial Values策略模擬，輸出圖檔到此資料夾。

以下為Optimistic Initial Values策略的描述

给每个臂初始估值设置较高：

```
初始 Q(i) = 大于真实预期
```

促使早期探索。

**Assistant**: 
我已經為您新增了 `optimistic_intial_values_simulation.py` 腳本，並實作了 **Optimistic Initial Values** 策略的模擬。程式中將每台機器的初始估計值 `Q` 皆設定為較高的值 `5.0`，並將初始次數 `N` 設定為 `1`，以促進早期的探索。

同時，我也幫您執行了該腳本，模擬的圖檔結果已成功輸出到目前資料夾下：
1. `optimistic_simulation_result.png` (模擬效能折線圖)
2. `optimistic_mean_comparison.png` (真實期望值與估計期望值的比較圖)

### 策略原理解釋：
在 Optimistic Initial Values (樂觀初始值) 策略中，我們故意將機台的初始估計勝算（Q-value）設定為一個「大於真實預期的值」（例如本例中的 5.0，而真實機率最高僅為 0.8）。

因為初始值估計很高，即使一開始拉動某些機台並獲得了最高單次的獎勵（1），該機率更新後仍會小於初始預期的 5.0（會逐步往真實平均值下降）。這會使得系統對這個已被拉過的機台感到「失望」，因此轉而去嘗試其他尚未被拉過的機台（其估值仍為 5.0）。透過這種高估的設計，演算法會自然被驅使去**探索未知的機台**，直到所有機台的估計值都逐漸收斂至真實表現，隨後便能穩定地選擇表現最好的（預估最高）機台。

**User**: 
不要改動任何內容，同時保持格式，把整個目前的對話匯出到 ./OptimisticIntialValues模擬測試.md
