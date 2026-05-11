import React, { useState, useEffect } from 'react'
import { cryptoAPI } from '../api/client'
import '../styles/MarketData.css'

export default function MarketData() {
  const [markets, setMarkets] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchMarkets()
    const interval = setInterval(fetchMarkets, 60000) // Refresh every minute
    return () => clearInterval(interval)
  }, [])

  const fetchMarkets = async () => {
    try {
      const response = await cryptoAPI.getMarkets()
      setMarkets(response.data)
      setError(null)
    } catch (err) {
      setError('Failed to fetch market data')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  if (loading) return <div className="loading">Loading market data...</div>
  if (error) return <div className="error">{error}</div>

  return (
    <div className="market-data">
      <h2>Crypto Market Data</h2>
      <div className="market-grid">
        {markets.map((market) => (
          <div key={market.symbol} className="market-card">
            <h3>{market.name}</h3>
            <p className="symbol">{market.symbol}</p>
            <div className="price">${market.price.toFixed(2)}</div>
            <div className="volume">Volume: ${(market.volume / 1e9).toFixed(2)}B</div>
            {market.price_change_24h !== null && (
              <div className={`change ${market.price_change_24h >= 0 ? 'positive' : 'negative'}`}>
                24h: {market.price_change_24h.toFixed(2)}%
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
