import React, { useState, useEffect } from 'react';
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, ReferenceLine,
  BarChart, Bar
} from 'recharts';
import { motion } from 'framer-motion';
import './index.css';

const simulateBandits = (strategyMode) => {
  const budget = 10000;
  const means = { A: 0.8, B: 0.7, C: 0.5 };
  const arms = ['A', 'B', 'C'];
  
  const generateBinomial = (n, p) => Array.from({ length: n }, () => Math.random() < p ? 1 : 0);
  
  // Baselines for 10K pulls purely on A, B, C
  const baseA = generateBinomial(budget, means.A);
  const baseB = generateBinomial(budget, means.B);
  const baseC = generateBinomial(budget, means.C);
  
  let allRewards = [];
  let winner = '';
  let barData = [];
  
  if (strategyMode === 'AB_TEST') {
    const testBudget = 2000;
    const pullsPerArm = testBudget / 2;
    const resA = generateBinomial(pullsPerArm, means.A);
    const resB = generateBinomial(pullsPerArm, means.B);
    
    const testPhaseRewards = [];
    for (let i = 0; i < pullsPerArm; i++) {
        testPhaseRewards.push(resA[i]);
        testPhaseRewards.push(resB[i]);
    }
    
    const meanA = resA.reduce((a,b)=>a+b,0) / pullsPerArm;
    const meanB = resB.reduce((a,b)=>a+b,0) / pullsPerArm;
    winner = meanA > meanB ? 'A' : 'B';
    const winnerMean = means[winner];
    
    const remainingBudget = budget - testBudget;
    const exploitRewards = generateBinomial(remainingBudget, winnerMean);
    
    allRewards = [...testPhaseRewards, ...exploitRewards];
    
    barData = [
      { name: 'Bandit A', trueMean: means.A, estMean: Number((baseA.reduce((a,b)=>a+b,0) / budget).toFixed(4)) },
      { name: 'Bandit B', trueMean: means.B, estMean: Number((baseB.reduce((a,b)=>a+b,0) / budget).toFixed(4)) },
      { name: 'Bandit C', trueMean: means.C, estMean: Number((baseC.reduce((a,b)=>a+b,0) / budget).toFixed(4)) },
    ];
  } else if (strategyMode === 'EPSILON_GREEDY') {
    const epsilon = 0.1;
    let qValues = { A: 0.0, B: 0.0, C: 0.0 };
    let counts = { A: 0, B: 0, C: 0 };
    
    for (let i = 0; i < budget; i++) {
      let action;
      if (Math.random() < epsilon) {
        action = arms[Math.floor(Math.random() * arms.length)];
      } else {
        let maxQ = Math.max(qValues.A, qValues.B, qValues.C);
        let bestArms = arms.filter(a => qValues[a] === maxQ);
        action = bestArms[Math.floor(Math.random() * bestArms.length)];
      }
      
      let reward = Math.random() < means[action] ? 1 : 0;
      allRewards.push(reward);
      
      counts[action] += 1;
      qValues[action] += (reward - qValues[action]) / counts[action];
    }
    
    winner = Object.keys(qValues).reduce((a, b) => qValues[a] > qValues[b] ? a : b);
    
    barData = [
      { name: 'Bandit A', trueMean: means.A, estMean: Number(qValues.A.toFixed(4)) },
      { name: 'Bandit B', trueMean: means.B, estMean: Number(qValues.B.toFixed(4)) },
      { name: 'Bandit C', trueMean: means.C, estMean: Number(qValues.C.toFixed(4)) },
    ];
  } else if (strategyMode === 'OPTIMISTIC_IV') {
    let qValues = { A: 5.0, B: 5.0, C: 5.0 };
    let counts = { A: 1, B: 1, C: 1 };
    
    for (let i = 0; i < budget; i++) {
      let maxQ = Math.max(qValues.A, qValues.B, qValues.C);
      let bestArms = arms.filter(a => qValues[a] === maxQ);
      let action = bestArms[Math.floor(Math.random() * bestArms.length)];
      
      let reward = Math.random() < means[action] ? 1 : 0;
      allRewards.push(reward);
      
      counts[action] += 1;
      qValues[action] += (reward - qValues[action]) / counts[action];
    }
    
    winner = Object.keys(counts).reduce((a, b) => counts[a] > counts[b] ? a : b);
    
    barData = [
      { name: 'Bandit A', trueMean: means.A, estMean: Number(qValues.A.toFixed(4)) },
      { name: 'Bandit B', trueMean: means.B, estMean: Number(qValues.B.toFixed(4)) },
      { name: 'Bandit C', trueMean: means.C, estMean: Number(qValues.C.toFixed(4)) },
    ];
  } else if (strategyMode === 'SOFTMAX') {
    const tau = 0.1;
    let qValues = { A: 0.0, B: 0.0, C: 0.0 };
    let counts = { A: 0, B: 0, C: 0 };
    
    const softmax = (Q, t) => {
      const vals = arms.map(a => Math.exp(Q[a] / t));
      const sum = vals.reduce((a, b) => a + b, 0);
      return vals.map(v => v / sum);
    };
    
    for (let i = 0; i < budget; i++) {
      const probs = softmax(qValues, tau);
      const r = Math.random();
      let cumProb = 0;
      let action = arms[0];
      for (let j = 0; j < arms.length; j++) {
        cumProb += probs[j];
        if (r < cumProb) { action = arms[j]; break; }
      }
      
      let reward = Math.random() < means[action] ? 1 : 0;
      allRewards.push(reward);
      
      counts[action] += 1;
      qValues[action] += (reward - qValues[action]) / counts[action];
    }
    
    winner = Object.keys(qValues).reduce((a, b) => qValues[a] > qValues[b] ? a : b);
    
    barData = [
      { name: 'Bandit A', trueMean: means.A, estMean: Number(qValues.A.toFixed(4)) },
      { name: 'Bandit B', trueMean: means.B, estMean: Number(qValues.B.toFixed(4)) },
      { name: 'Bandit C', trueMean: means.C, estMean: Number(qValues.C.toFixed(4)) },
    ];
  }
  
  // Condense Data for Render
  const step = budget / 100;
  const plotData = [];
  let cumStrategy = 0, cumA = 0, cumB = 0, cumC = 0;
  
  for (let i = 1; i <= budget; i++) {
    cumStrategy += allRewards[i - 1];
    cumA += baseA[i - 1];
    cumB += baseB[i - 1];
    cumC += baseC[i - 1];
    
    if (i % step === 0 || i === budget) {
      plotData.push({
        pulls: i,
        strategy: Number((cumStrategy / i).toFixed(4)),
        baseA: Number((cumA / i).toFixed(4)),
        baseB: Number((cumB / i).toFixed(4)),
        baseC: Number((cumC / i).toFixed(4))
      });
    }
  }
  
  const totalReward = cumStrategy;
  return { plotData, barData, winner, totalReward, strategyMode };
};

export default function App() {
  const [strategy, setStrategy] = useState('AB_TEST');
  const [data, setData] = useState(null);
  const [key, setKey] = useState(0);

  useEffect(() => {
    setData(simulateBandits(strategy));
  }, [strategy, key]);

  if (!data) return null;

  return (
    <div className="dashboard">
      <header className="header">
        <motion.h1 initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }}>
          Bandit Simulation Engine
        </motion.h1>
        
        <motion.div className="strategy-selector" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.1 }}>
            <label htmlFor="strategy-select">Active Strategy: </label>
            <select 
              id="strategy-select" 
              value={strategy} 
              onChange={(e) => setStrategy(e.target.value)}
              className="select-dropdown"
            >
              <option value="AB_TEST">A/B Testing (A/B Only Exploit)</option>
              <option value="EPSILON_GREEDY">ε-Greedy (Epsilon = 0.1)</option>
              <option value="OPTIMISTIC_IV">Optimistic Initial Values (Q=5.0)</option>
              <option value="SOFTMAX">Softmax / Boltzmann (τ=0.1)</option>
            </select>
        </motion.div>
      </header>
      
      <motion.div className="stats-grid" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }}>
        <div className="stat-card">
          <div className="stat-title">Guessed Best Bandit</div>
          <div className="stat-value" style={{ color: '#2563eb' }}>{data.winner} {data.winner === 'A' ? '🎯' : '⚠️'}</div>
        </div>
        <div className="stat-card">
          <div className="stat-title">Optimal Expected Return</div>
          <div className="stat-value">{(10000 * 0.8).toLocaleString()}</div>
        </div>
        <div className="stat-card">
          <div className="stat-title">Current Simulation Reward</div>
          <div className="stat-value" style={{ color: '#16a34a' }}>
            {data.totalReward.toLocaleString()}
          </div>
        </div>
        <div className="stat-card">
          <div className="stat-title">Regret (Expected - Actual)</div>
          <div className="stat-value" style={{ color: '#dc2626' }}>
            {((10000 * 0.8) - data.totalReward).toLocaleString()}
          </div>
        </div>
      </motion.div>

      <div className="charts-container">
        <motion.div className="chart-panel line-panel" initial={{ opacity: 0, x: -10 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.3 }}>
          <h2>Performance Trajectory</h2>
          <div style={{ height: 400, width: '100%' }}>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={data.plotData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" vertical={false} />
                <XAxis dataKey="pulls" stroke="#888888" tick={{ fill: '#888888' }} />
                <YAxis domain={[0.45, 0.95]} stroke="#888888" tick={{ fill: '#888888' }} />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#ffffff', border: '1px solid #eaeaea', borderRadius: '8px', color: '#111', boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1)' }} 
                />
                <Legend iconType="circle" wrapperStyle={{ paddingTop: '20px' }} />
                {strategy === 'AB_TEST' && <ReferenceLine x={2000} stroke="#dc2626" strokeDasharray="3 3" label={{ value: "A/B Ends", position: "insideTopLeft", fill: "#dc2626" }} />}
                <ReferenceLine y={0.8} stroke="#888888" strokeDasharray="3 3" />
                
                <Line type="monotone" dataKey="strategy" name={{AB_TEST: 'A/B Strategy', EPSILON_GREEDY: 'ε-Greedy Strategy', OPTIMISTIC_IV: 'Optimistic Strategy', SOFTMAX: 'Softmax Strategy'}[strategy]} stroke="#2563eb" strokeWidth={3} dot={false} activeDot={{ r: 6 }} />
                <Line type="monotone" dataKey="baseA" name="Bandit A Only (0.8)" stroke="#f59e0b" strokeWidth={1.5} dot={false} opacity={0.6} activeDot={false} />
                <Line type="monotone" dataKey="baseB" name="Bandit B Only (0.7)" stroke="#16a34a" strokeWidth={1.5} dot={false} opacity={0.6} activeDot={false} />
                <Line type="monotone" dataKey="baseC" name="Bandit C Only (0.5)" stroke="#9333ea" strokeWidth={1.5} dot={false} opacity={0.6} activeDot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </motion.div>

        <motion.div className="chart-panel bar-panel" initial={{ opacity: 0, x: 10 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.4 }}>
          <h2>True vs Estimated Mean</h2>
          <div style={{ height: 400, width: '100%' }}>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data.barData} margin={{ top: 20 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" vertical={false} />
                <XAxis dataKey="name" stroke="#888888" tick={{ fill: '#888888' }} />
                <YAxis domain={[0, 1.0]} stroke="#888888" tick={{ fill: '#888888' }} />
                <Tooltip 
                  cursor={{ fill: 'rgba(0,0,0,0.02)' }}
                  contentStyle={{ backgroundColor: '#ffffff', border: '1px solid #eaeaea', borderRadius: '8px', color: '#111' }} 
                />
                <Legend iconType="circle" wrapperStyle={{ paddingTop: '20px' }} />
                <Bar dataKey="trueMean" name="True Mean" fill="#93c5fd" radius={[2, 2, 0, 0]} />
                <Bar dataKey="estMean" name="Estimated Mean" fill="#fcd34d" radius={[2, 2, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </motion.div>
      </div>

      <motion.div className="controls" initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.5 }}>
        <button onClick={() => setKey(k => k + 1)}>Rerun Random Simulation</button>
      </motion.div>
    </div>
  );
}
