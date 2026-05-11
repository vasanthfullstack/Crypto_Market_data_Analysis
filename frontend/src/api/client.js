import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL
})

export const cryptoAPI = {
  getMarkets: () => api.get('/markets'),
  getPrice: (symbol) => api.get(`/markets/prices?symbol=${symbol}`),
  getHistory: (symbol, limit = 30) => api.get(`/markets/history?symbol=${symbol}&limit=${limit}`),
  getAnalytics: () => api.get('/analytics'),
  getSymbolAnalytics: (symbol) => api.get(`/analytics/${symbol}`),
  getRankingsByPrice: () => api.get('/analytics/rankings/by-price-change'),
  getRankingsByVolume: () => api.get('/analytics/rankings/by-volume-change'),
  runStrategy: (symbol = null) => api.post(`/strategy/run?symbol=${symbol || ''}`),
  getStrategyResults: (symbol = null, limit = 10) => 
    api.get(`/strategy/results?symbol=${symbol || ''}&limit=${limit}`)
}

export default api
