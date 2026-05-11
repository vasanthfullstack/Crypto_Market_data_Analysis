import React, { useState, useEffect } from 'react'
import { Line } from 'react-chartjs-2'
import { cryptoAPI } from '../api/client'
import '../styles/PriceChart.css'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
)

export default function PriceChart({ symbol }) {
  const [chartData, setChartData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchPriceHistory()
  }, [symbol])

  const fetchPriceHistory = async () => {
    try {
      const response = await cryptoAPI.getHistory(symbol, 30)
      const data = response.data.data

      const labels = data.map(d => new Date(d.timestamp).toLocaleDateString())
      const prices = data.map(d => d.price)

      setChartData({
        labels,
        datasets: [
          {
            label: `${symbol} Price (USD)`,
            data: prices,
            borderColor: '#3b82f6',
            backgroundColor: 'rgba(59, 130, 246, 0.1)',
            tension: 0.4,
            fill: true,
          },
        ],
      })
      setError(null)
    } catch (err) {
      setError(`Failed to fetch price history for ${symbol}`)
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  if (loading) return <div className="loading">Loading chart...</div>
  if (error) return <div className="error">{error}</div>
  if (!chartData) return <div>No data available</div>

  return (
    <div className="price-chart">
      <h3>{symbol} Price History (30 Days)</h3>
      <Line data={chartData} options={{
        responsive: true,
        plugins: {
          legend: {
            display: true,
          },
          title: {
            display: false,
          },
        },
        scales: {
          y: {
            ticks: {
              callback: function(value) {
                return '$' + value.toFixed(2)
              }
            }
          }
        }
      }} />
    </div>
  )
}
