import React, { useState, useEffect } from 'react'
import { cryptoAPI } from '../api/client'
import '../styles/Analytics.css'

export default function Analytics() {
  const [analytics, setAnalytics] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [sortBy, setSortBy] = useState('price_change')

  useEffect(() => {
    fetchAnalytics()
  }, [])

  const fetchAnalytics = async () => {
    try {
      if (sortBy === 'price_change') {
        const response = await cryptoAPI.getRankingsByPrice()
        setAnalytics(response.data.rankings)
      } else {
        const response = await cryptoAPI.getRankingsByVolume()
        setAnalytics(response.data.rankings)
      }
      setError(null)
    } catch (err) {
      setError('Failed to fetch analytics')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchAnalytics()
  }, [sortBy])

  if (loading) return <div className="loading">Loading analytics...</div>
  if (error) return <div className="error">{error}</div>

  return (
    <div className="analytics">
      <h2>Analytics</h2>
      <div className="analytics-controls">
        <button 
          className={sortBy === 'price_change' ? 'active' : ''}
          onClick={() => setSortBy('price_change')}
        >
          Sort by Price Change
        </button>
        <button 
          className={sortBy === 'volume_change' ? 'active' : ''}
          onClick={() => setSortBy('volume_change')}
        >
          Sort by Volume Change
        </button>
      </div>
      <div className="analytics-table">
        <table>
          <thead>
            <tr>
              <th>Rank</th>
              <th>Symbol</th>
              <th>Name</th>
              <th>Price</th>
              <th>24h Price Change</th>
              <th>24h Volume Change</th>
            </tr>
          </thead>
          <tbody>
            {analytics.map((item, index) => (
              <tr key={item.symbol}>
                <td>{index + 1}</td>
                <td>{item.symbol}</td>
                <td>{item.name}</td>
                <td>${item.price.toFixed(2)}</td>
                <td className={item.price_change >= 0 ? 'positive' : 'negative'}>
                  {item.price_change.toFixed(2)}%
                </td>
                <td className={item.volume_change >= 0 ? 'positive' : 'negative'}>
                  {item.volume_change.toFixed(2)}%
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
