/**
 * Dashboard page - Overview of the system
 */

import { useState, useEffect } from 'react'
import { useQuestionBank } from '../hooks/useQuestionBank'
import { Card, ErrorMessage, LoadingSpinner } from '../components/Common'

export const Dashboard = () => {
  const { stats, loading, error, fetchStats } = useQuestionBank()
  const [subject, setSubject] = useState('')

  useEffect(() => {
    // Load initial stats
    const loadStats = async () => {
      try {
        await fetchStats()
      } catch (err) {
        console.error('Failed to load stats:', err)
      }
    }
    loadStats()
  }, [])

  const handleFilterBySubject = async (e) => {
    e.preventDefault()
    if (subject.trim()) {
      try {
        await fetchStats(subject)
      } catch (err) {
        console.error('Failed to filter stats:', err)
      }
    }
  }

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-8">Dashboard</h1>

      {error && <ErrorMessage message={error} />}

      {/* Filter by subject */}
      <Card className="mb-8">
        <h2 className="text-xl font-semibold mb-4">Filter Statistics</h2>
        <form onSubmit={handleFilterBySubject} className="flex gap-4">
          <input
            type="text"
            placeholder="Enter subject name (optional)"
            value={subject}
            onChange={(e) => setSubject(e.target.value)}
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
          <button
            type="submit"
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 font-semibold"
          >
            Filter
          </button>
          <button
            type="button"
            onClick={() => {
              setSubject('')
              fetchStats()
            }}
            className="px-6 py-2 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300 font-semibold"
          >
            Reset
          </button>
        </form>
      </Card>

      {/* Statistics */}
      {loading ? (
        <LoadingSpinner />
      ) : stats ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <Card>
            <div className="text-center">
              <p className="text-gray-600 text-sm font-semibold">Total Questions</p>
              <p className="text-4xl font-bold text-blue-600 mt-2">
                {stats.total_questions || 0}
              </p>
            </div>
          </Card>

          <Card>
            <div className="text-center">
              <p className="text-gray-600 text-sm font-semibold">2-Mark Questions</p>
              <p className="text-4xl font-bold text-green-600 mt-2">
                {stats.two_mark_questions || 0}
              </p>
            </div>
          </Card>

          <Card>
            <div className="text-center">
              <p className="text-gray-600 text-sm font-semibold">10-Mark Questions</p>
              <p className="text-4xl font-bold text-purple-600 mt-2">
                {stats.ten_mark_questions || 0}
              </p>
            </div>
          </Card>

          <Card>
            <div className="text-center">
              <p className="text-gray-600 text-sm font-semibold">Total Units</p>
              <p className="text-4xl font-bold text-orange-600 mt-2">
                {stats.total_units || 0}
              </p>
            </div>
          </Card>
        </div>
      ) : null}

      {/* Difficulty Distribution */}
      {stats && (
        <Card>
          <h3 className="text-lg font-semibold mb-4">Difficulty Distribution</h3>
          <div className="grid grid-cols-3 gap-4">
            <div className="text-center p-4 bg-blue-50 rounded-lg">
              <p className="text-gray-600 text-sm">Easy</p>
              <p className="text-2xl font-bold text-blue-600">
                {stats.difficulty_distribution?.easy || 0}
              </p>
            </div>
            <div className="text-center p-4 bg-yellow-50 rounded-lg">
              <p className="text-gray-600 text-sm">Medium</p>
              <p className="text-2xl font-bold text-yellow-600">
                {stats.difficulty_distribution?.medium || 0}
              </p>
            </div>
            <div className="text-center p-4 bg-red-50 rounded-lg">
              <p className="text-gray-600 text-sm">Hard</p>
              <p className="text-2xl font-bold text-red-600">
                {stats.difficulty_distribution?.hard || 0}
              </p>
            </div>
          </div>
        </Card>
      )}

      {/* Units List */}
      {stats && stats.units && stats.units.length > 0 && (
        <Card className="mt-8">
          <h3 className="text-lg font-semibold mb-4">Available Units</h3>
          <div className="flex flex-wrap gap-2">
            {stats.units.map((unit, idx) => (
              <span
                key={idx}
                className="px-4 py-2 bg-blue-100 text-blue-800 rounded-full text-sm font-medium"
              >
                {unit}
              </span>
            ))}
          </div>
        </Card>
      )}

      {!stats && !loading && (
        <Card>
          <p className="text-gray-600 text-center">
            No questions in the database yet. Upload questions to get started!
          </p>
        </Card>
      )}
    </div>
  )
}
