import React, { useState, useEffect } from 'react'
import { cryptoAPI } from '../api/client'
import '../styles/Strategy.css'

export default function Strategy() {
  const [results, setResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [selectedSymbol, setSelectedSymbol] = useState(null)

  useEffect(() => {
    fetchResults()
  }, [])

  const fetchResults = async () => {
    try {
      const response = await cryptoAPI.getStrategyResults(null, 20)
      setResults(response.data)
      setError(null)
    } catch (err) {
      setError('Failed to fetch strategy results')
      console.error(err)
    }
  }

  const handleRunStrategy = async () => {
    setLoading(true)
    try {
      await cryptoAPI.runStrategy(selectedSymbol)
      fetchResults()
      setError(null)
    } catch (err) {
      setError('Failed to run strategy')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const getSignalColor = (signal) => {
    switch(signal) {
      case 'BUY': return '#10b981'
      case 'SELL': return '#ef4444'
      default: return '#f59e0b'
    }
  }

  return (
    <div className="strategy">
      <h2>Trading Strategy</h2>
      <div className="strategy-controls">
        <input 
          type="text"
          placeholder="Enter symbol (optional)"
          value={selectedSymbol || ''}
          onChange={(e) => setSelectedSymbol(e.target.value || null)}
        />
        <button 
          onClick={handleRunStrategy}
          disabled={loading}
          className="run-button"
        >
          {loading ? 'Running...' : 'Run Strategy'}
        </button>
      </div>

      {error && <div className="error">{error}</div>}

      <div className="strategy-results">
        <h3>Latest Results</h3>
        <div className="results-container">
          {results.length > 0 ? (
            results.map((result, index) => (
              <div key={index} className="result-card">
                <div className="result-header">
                  <span className="symbol">{result.symbol}</span>
                  <span 
                    className="signal"
                    style={{ 
                      backgroundColor: getSignalColor(result.signal),
                      color: 'white',
                      padding: '4px 8px',
                      borderRadius: '4px',
                      fontSize: '12px'
                    }}
                  >
                    {result.signal}
                  </span>
                </div>
                <div className="result-body">
                  <p><strong>Price:</strong> ${result.price.toFixed(2)}</p>
                  <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(0)}%</p>
                  <p><strong>Strategy:</strong> {result.strategy_name}</p>
                  <p><strong>Time:</strong> {new Date(result.timestamp).toLocaleString()}</p>
                </div>
              </div>
            ))
          ) : (
            <div className="no-results">No strategy results yet</div>
          )}
        </div>
      </div>
    </div>
  )
}
