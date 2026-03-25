# 🎰 Multi-Armed Bandit Simulation Engine

> 深度強化學習課程作業 — 互動式多臂吃角子老虎機策略模擬儀表板

🔗 **Live Demo**: [https://ben-programmer.github.io/DIC3/](https://ben-programmer.github.io/DIC3/)

## ✨ 功能

透過互動式圖表比較四種經典 Bandit 策略：

| 策略 | 說明 |
|------|------|
| **A/B Testing** | 先探索再利用（Explore-then-Exploit） |
| **ε-Greedy** | 以 ε=0.1 機率隨機探索 |
| **Optimistic Initial Values** | 初始 Q=5.0 鼓勵早期探索 |
| **Softmax / Boltzmann** | 以溫度 τ=0.1 進行機率選擇 |

每次模擬 10,000 次拉桿，即時顯示：
- 📈 累積平均報酬軌跡圖
- 📊 真實均值 vs 估計均值長條圖
- 🏆 最佳 Bandit 判斷結果與 Regret 計算

## 🛠 Tech Stack

- **React 19** + **Vite 8**
- **Recharts** — 資料視覺化
- **Framer Motion** — 動畫效果
- **GitHub Actions** — 自動部署至 GitHub Pages

## 🚀 本地運行

```bash
git clone https://github.com/Ben-programmer/DIC3.git
cd DIC3
npm install
npm run dev
```

## 📦 部署

Push 到 `main` branch 即自動觸發 GitHub Actions 部署至 GitHub Pages。

> **首次部署**：前往 repo **Settings → Pages → Source**，選擇 **GitHub Actions**。

## 📁 專案結構

```
DIC3/
├── src/
│   ├── App.jsx          # 主應用程式（模擬邏輯 + 圖表）
│   ├── index.css        # 全域樣式
│   └── main.jsx         # 進入點
├── .github/workflows/
│   └── deploy.yml       # GitHub Actions 部署設定
├── *_simulation.py      # Python 模擬腳本（課堂作業）
├── *.md                 # 各策略模擬測試文件
├── vite.config.js
└── package.json
```

## 📄 License

MIT
