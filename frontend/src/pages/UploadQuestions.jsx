/**
 * Upload Questions page - Add questions to the bank
 */

import { useState } from 'react'
import { useQuestionBank } from '../hooks/useQuestionBank'
import { Card, Button, ErrorMessage, SuccessMessage, LoadingSpinner } from '../components/Common'

const SAMPLE_QUESTIONS = [
  {
    subject: "Mathematics",
    question_text: "What is the derivative of x^2?",
    marks: 2,
    unit: "Unit 1: Calculus",
    difficulty: "easy"
  },
  {
    subject: "Mathematics",
    question_text: "Solve the differential equation dy/dx = 2x",
    marks: 10,
    unit: "Unit 1: Calculus",
    difficulty: "medium"
  }
]

export const UploadQuestions = () => {
  const { bulkUpload, uploadCSV, loading, error } = useQuestionBank()
  const [uploadSuccess, setUploadSuccess] = useState('')
  const [jsonInput, setJsonInput] = useState('')
  const [csvFile, setCsvFile] = useState(null)
  const [showSample, setShowSample] = useState(false)

  const handleJsonUpload = async (e) => {
    e.preventDefault()
    setUploadSuccess('')

    if (!jsonInput.trim()) {
      return
    }

    try {
      const questions = JSON.parse(jsonInput)
      const questionsArray = Array.isArray(questions) ? questions : questions.questions

      const result = await bulkUpload(questionsArray)
      setUploadSuccess(result.message)
      setJsonInput('')
    } catch (err) {
      // Error is handled by the hook
    }
  }

  const handleCSVUpload = async (e) => {
    e.preventDefault()
    setUploadSuccess('')

    if (!csvFile) {
      return
    }

    try {
      const result = await uploadCSV(csvFile)
      setUploadSuccess(result.message)
      setCsvFile(null)
      // Reset file input
      const input = document.getElementById('csvInput')
      if (input) input.value = ''
    } catch (err) {
      // Error is handled by the hook
    }
  }

  const handleLoadSample = () => {
    setJsonInput(JSON.stringify(SAMPLE_QUESTIONS, null, 2))
    setShowSample(false)
  }

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-8">Upload Question Bank</h1>

      {error && <ErrorMessage message={error} />}
      {uploadSuccess && (
        <SuccessMessage
          message={uploadSuccess}
          onClose={() => setUploadSuccess('')}
        />
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* JSON Upload */}
        <Card>
          <h2 className="text-2xl font-semibold mb-4">Upload via JSON</h2>
          <form onSubmit={handleJsonUpload} className="space-y-4">
            <div>
              <label className="block text-gray-700 font-medium mb-2">
                Paste your questions as JSON:
              </label>
              <textarea
                value={jsonInput}
                onChange={(e) => setJsonInput(e.target.value)}
                placeholder={`[\n  {\n    "subject": "Mathematics",\n    "question_text": "...",\n    "marks": 2,\n    "unit": "Unit 1",\n    "difficulty": "easy"\n  }\n]`}
                rows="12"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 font-mono text-sm"
              />
            </div>

            <div className="flex gap-2">
              <Button
                onClick={handleJsonUpload}
                disabled={loading || !jsonInput.trim()}
                variant="primary"
              >
                {loading ? 'Uploading...' : 'Upload Questions'}
              </Button>
              <Button
                onClick={() => setShowSample(!showSample)}
                variant="secondary"
              >
                {showSample ? 'Hide Sample' : 'Show Sample'}
              </Button>
            </div>

            {showSample && (
              <div className="mt-4 p-4 bg-gray-100 rounded-lg">
                <p className="text-sm text-gray-700 mb-2">Sample format:</p>
                <pre className="text-xs overflow-auto max-h-40 mb-2">
                  {JSON.stringify(SAMPLE_QUESTIONS, null, 2)}
                </pre>
                <Button
                  onClick={handleLoadSample}
                  variant="secondary"
                  size="sm"
                >
                  Load Sample
                </Button>
              </div>
            )}

            <div className="p-4 bg-blue-50 rounded-lg text-sm text-blue-700">
              <p className="font-semibold mb-2">📝 JSON Format Requirements:</p>
              <ul className="list-disc list-inside space-y-1">
                <li><strong>subject</strong>: Subject name (string)</li>
                <li><strong>question_text</strong>: The question (string)</li>
                <li><strong>marks</strong>: 2 or 10 (number)</li>
                <li><strong>unit</strong>: Unit/Chapter name (string)</li>
                <li><strong>difficulty</strong>: easy, medium, or hard</li>
                <li><strong>or_group</strong>: (optional) Group ID for OR questions</li>
              </ul>
            </div>
          </form>
        </Card>

        {/* CSV Upload */}
        <Card>
          <h2 className="text-2xl font-semibold mb-4">Upload via CSV</h2>
          <form onSubmit={handleCSVUpload} className="space-y-4">
            <div>
              <label className="block text-gray-700 font-medium mb-2">
                Select CSV file:
              </label>
              <input
                id="csvInput"
                type="file"
                accept=".csv"
                onChange={(e) => setCsvFile(e.target.files?.[0])}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <Button
              onClick={handleCSVUpload}
              disabled={loading || !csvFile}
              variant="primary"
            >
              {loading ? 'Uploading...' : 'Upload CSV'}
            </Button>

            <div className="p-4 bg-green-50 rounded-lg text-sm text-green-700">
              <p className="font-semibold mb-2">📋 CSV Format:</p>
              <pre className="text-xs overflow-auto">
{`subject,question_text,marks,unit,difficulty,or_group
Mathematics,"What is 2+2?",2,Unit 1,easy,
Mathematics,"Solve 2x^2 + 3x + 1 = 0",10,Unit 2,medium,group1
Mathematics,"Find the roots",10,Unit 2,medium,group1`}
              </pre>
              <p className="mt-2">
                or_group can be left empty or omitted for non-OR questions.
              </p>
            </div>
          </form>
        </Card>
      </div>

      {loading && (
        <Card className="mt-8">
          <LoadingSpinner />
        </Card>
      )}
    </div>
  )
}
