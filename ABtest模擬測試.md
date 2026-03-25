# 模擬結果
![Simulation Result](./simulation_result.png)
![Mean Comparison](./mean_comparison.png)

---

# 最佳 ChatGPT 提示詞 (Explore vs Exploit: A/B 測試模擬)

請撰寫一段 Python 程式碼，模擬「Explore and Exploit」情境下的 A/B 測試策略，並對比各機台的純投入對照組。假設總預算為 10,000 元，有三個老虎機 (Bandits) A, B, C，其 Bernoulli 獎勵的真實期望值分別為 0.8, 0.7, 0.5。

**策略設計：**  
1. **探索階段 (A/B Test)**：前 2,000 元由 A 和 B 平分（各玩 1,000 次），忽略 C。  
2. **利用階段 (Exploitation)**：結算 A 和 B 的累積報酬，將剩餘的 8,000 元全部投入平均報酬較高的機台。  
3. **對照組 (Baselines)**：同時計算若將 10,000 元「全部單獨」投入 A、B 或 C 的累積平均報酬軌跡。

**任務要求：**  
1. **執行模擬**：算出「總獲得報酬」以及「Regret（最佳策略與此策略的預期報酬差值）」。  
2. **繪製效能折線圖 (Performance Plot)**：  
   - X 軸為「花費金額 ($0 \sim 10,000$)」，Y 軸為「目前的累積平均報酬 (Average Return)」。  
   - 在圖上標示出探索階段結束 ($2,000) 的垂直線，以及最佳機器 A (0.8) 的水平基準線。  
   - 同時畫出 A、B、C 三條 Baseline 的軌跡作為對照（請分別使用橘色、綠色、紫色，並設定透明度 0.5）。  
   - 將主要 A/B 策略線加粗（藍色）。  
   - 將圖表儲存為 `simulation_result.png`。  
3. **繪製平均值長條圖 (True Mean vs Estimated Mean)**：  
   - 繪製第二張長條圖，並排呈現 Bandit A、B、C 的「真實機率 (True Mean)」與「估計機率 (Estimated Mean, 需使用對照組跑完 10,000 次試驗的最終結果)」。  
   - 在每根長條上方標示具體精確數值。  
   - 將圖表儲存為 `mean_comparison.png`。  
4. **圖表風格設定**：兩張圖表都必須使用**白色簡約風格**，移除圖表上方與右方的多餘邊界線條 (Spines)，並且隱藏圖例 (Legend) 的外框，保持畫面乾淨。
