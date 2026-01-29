/**
 * API service for communication with backend
 */

import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  }
})

// Question endpoints
export const questionService = {
  /**
   * Upload questions via JSON
   */
  async bulkUpload(questions) {
    const response = await api.post('/questions/bulk-upload', {
      questions
    })
    return response.data
  },

  /**
   * Upload questions via CSV file
   */
  async uploadCSV(file) {
    const formData = new FormData()
    formData.append('file', file)
    const response = await api.post('/questions/upload-csv', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    return response.data
  },

  /**
   * Upload questions via PDF/Word/Excel document
   */
  async uploadDocument(formData) {
    const response = await api.post('/questions/upload-document', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    return response.data
  },

  /**
   * Get all questions
   */
  async getAll(filters = {}) {
    const response = await api.get('/questions/', { params: filters })
    return response.data
  },

  /**
   * Get question stats
   */
  async getStats(subject = null) {
    const params = subject ? { subject } : {}
    const response = await api.get('/questions/stats/summary', { params })
    return response.data
  },

  /**
   * Delete all questions
   */
  async deleteAll() {
    const response = await api.delete('/questions/')
    return response.data
  }
}

// Paper endpoints
export const paperService = {
  /**
   * Generate question paper
   */
  async generatePaper(config) {
    const response = await api.post('/papers/generate', config)
    return response.data
  },

  /**
   * Preview question paper as HTML
   */
  async previewPaper(config) {
    const response = await api.post('/papers/preview', config)
    return response.data
  },

  /**
   * Export paper as PDF
   */
  async exportPDF(config) {
    const response = await api.post('/papers/export-pdf', config, {
      responseType: 'blob'
    })
    return response.data
  },

  /**
   * Export paper as Word
   */
  async exportWord(config) {
    const response = await api.post('/papers/export-word', config, {
      responseType: 'blob'
    })
    return response.data
  }
}

export default api
