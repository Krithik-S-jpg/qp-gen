/**
 * Custom hook for managing paper generation state and logic
 */

import { useState, useCallback } from 'react'
import { paperService } from '../services/api'

export const usePaperGenerator = () => {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [paper, setPaper] = useState(null)
  const [previewHtml, setPreviewHtml] = useState(null)

  const generatePaper = useCallback(async (config) => {
    setLoading(true)
    setError(null)
    try {
      const result = await paperService.generatePaper(config)
      setPaper(result)
      return result
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const previewPaper = useCallback(async (config) => {
    setLoading(true)
    setError(null)
    try {
      const result = await paperService.previewPaper(config)
      setPreviewHtml(result.html)
      return result.html
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const downloadPDF = useCallback(async (config) => {
    setLoading(true)
    setError(null)
    try {
      const blob = await paperService.exportPDF(config)
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `question_paper_${config.subject}.pdf`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const downloadWord = useCallback(async (config) => {
    setLoading(true)
    setError(null)
    try {
      const blob = await paperService.exportWord(config)
      const url = window.URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `question_paper_${config.subject}.docx`
      document.body.appendChild(a)
      a.click()
      window.URL.revokeObjectURL(url)
      document.body.removeChild(a)
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  return {
    loading,
    error,
    paper,
    previewHtml,
    generatePaper,
    previewPaper,
    downloadPDF,
    downloadWord
  }
}
