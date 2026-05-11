import React, { useState } from 'react'
import MarketData from './components/MarketData'
import Analytics from './components/Analytics'
import Strategy from './components/Strategy'
import PriceChart from './components/PriceChart'
import './App.css'

export default function App() {
  const [activeTab, setActiveTab] = useState('market')
  const [selectedSymbol, setSelectedSymbol] = useState('BTC')

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>📈 Crypto Market Analytics</h1>
          <p>Real-time cryptocurrency market data and trading signals</p>
        </div>
      </header>

      <nav className="app-nav">
        <button 
          className={`nav-btn ${activeTab === 'market' ? 'active' : ''}`}
          onClick={() => setActiveTab('market')}
        >
          Market Data
        </button>
        <button 
          className={`nav-btn ${activeTab === 'chart' ? 'active' : ''}`}
          onClick={() => setActiveTab('chart')}
        >
          Price Charts
        </button>
        <button 
          className={`nav-btn ${activeTab === 'analytics' ? 'active' : ''}`}
          onClick={() => setActiveTab('analytics')}
        >
          Analytics
        </button>
        <button 
          className={`nav-btn ${activeTab === 'strategy' ? 'active' : ''}`}
          onClick={() => setActiveTab('strategy')}
        >
          Trading Strategy
        </button>
      </nav>

      <main className="app-content">
        {activeTab === 'market' && <MarketData />}
        
        {activeTab === 'chart' && (
          <div className="chart-section">
            <div className="chart-selector">
              <label>Select Cryptocurrency:</label>
              <select value={selectedSymbol} onChange={(e) => setSelectedSymbol(e.target.value)}>
                <option value="BTC">Bitcoin (BTC)</option>
                <option value="ETH">Ethereum (ETH)</option>
                <option value="USDT">Tether (USDT)</option>
                <option value="BNB">Binance Coin (BNB)</option>
                <option value="XRP">Ripple (XRP)</option>
                <option value="ADA">Cardano (ADA)</option>
                <option value="DOGE">Dogecoin (DOGE)</option>
                <option value="SOL">Solana (SOL)</option>
                <option value="USDC">USD Coin (USDC)</option>
                <option value="STETH">Staked ETH (STETH)</option>
              </select>
            </div>
            <PriceChart symbol={selectedSymbol} />
          </div>
        )}
        
        {activeTab === 'analytics' && <Analytics />}
        
        {activeTab === 'strategy' && <Strategy />}
      </main>

      <footer className="app-footer">
        <p>Data Source: CoinGecko API • Last Updated: {new Date().toLocaleString()}</p>
      </footer>
    </div>
  )
}
