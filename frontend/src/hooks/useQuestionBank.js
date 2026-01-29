/**
 * Custom hook for managing question bank operations
 */

import { useState, useCallback } from 'react'
import { questionService } from '../services/api'

export const useQuestionBank = () => {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [questions, setQuestions] = useState([])
  const [stats, setStats] = useState(null)

  const bulkUpload = useCallback(async (questionsData) => {
    setLoading(true)
    setError(null)
    try {
      const result = await questionService.bulkUpload(questionsData)
      return result
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const uploadCSV = useCallback(async (file) => {
    setLoading(true)
    setError(null)
    try {
      const result = await questionService.uploadCSV(file)
      return result
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const fetchStats = useCallback(async (subject = null) => {
    setLoading(true)
    setError(null)
    try {
      const result = await questionService.getStats(subject)
      setStats(result)
      return result
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message
      setError(errorMsg)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const deleteAllQuestions = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const result = await questionService.deleteAll()
      setStats(null)
      return result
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
    questions,
    stats,
    bulkUpload,
    uploadCSV,
    fetchStats,
    deleteAllQuestions
  }
}
