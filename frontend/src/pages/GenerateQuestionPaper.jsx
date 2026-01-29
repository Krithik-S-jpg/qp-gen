/**
 * Generate Question Paper page
 */

import { useState } from 'react'
import { usePaperGenerator } from '../hooks/usePaperGenerator'
import { Card, Button, ErrorMessage, LoadingSpinner } from '../components/Common'

const COLLEGES = [
  'XYZ College',
  'ABC University',
  'Mumbai Institute',
  'Delhi College'
]

const EXAMS = [
  'End Semester Examination',
  'Mid Semester Examination',
  'Final Examination',
  'Quarterly Examination'
]

const PAPER_CONFIG_TEMPLATE = {
  subject: '',
  college_name: 'XYZ College',
  exam_name: 'End Semester Examination',
  time_limit: '3 Hours',
  total_marks: 60
}

export const GenerateQuestionPaper = () => {
  const { loading, error, paper, previewHtml, generatePaper, previewPaper, downloadPDF, downloadWord } = usePaperGenerator()
  const [config, setConfig] = useState(PAPER_CONFIG_TEMPLATE)
  const [showPreview, setShowPreview] = useState(false)
  const [generatedSuccessfully, setGeneratedSuccessfully] = useState(false)

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setConfig(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleGenerate = async (e) => {
    e.preventDefault()
    setGeneratedSuccessfully(false)

    if (!config.subject.trim()) {
      alert('Please enter a subject name')
      return
    }

    try {
      await generatePaper(config)
      setGeneratedSuccessfully(true)
      setShowPreview(false)
    } catch (err) {
      console.error('Generation failed:', err)
    }
  }

  const handlePreview = async (e) => {
    e.preventDefault()

    if (!config.subject.trim()) {
      alert('Please enter a subject name')
      return
    }

    try {
      await previewPaper(config)
      setShowPreview(true)
    } catch (err) {
      console.error('Preview failed:', err)
    }
  }

  const handleDownloadPDF = async () => {
    try {
      await downloadPDF(config)
    } catch (err) {
      console.error('PDF download failed:', err)
    }
  }

  const handleDownloadWord = async () => {
    try {
      await downloadWord(config)
    } catch (err) {
      console.error('Word download failed:', err)
    }
  }

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-8">Generate Question Paper</h1>

      {error && <ErrorMessage message={error} />}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Configuration Form */}
        <div className="lg:col-span-1">
          <Card>
            <h2 className="text-2xl font-semibold mb-6">Configuration</h2>
            <form onSubmit={handleGenerate} className="space-y-4">
              <div>
                <label className="block text-gray-700 font-medium mb-2">
                  Subject Name *
                </label>
                <input
                  type="text"
                  name="subject"
                  value={config.subject}
                  onChange={handleInputChange}
                  placeholder="e.g., Mathematics, Physics"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  required
                />
              </div>

              <div>
                <label className="block text-gray-700 font-medium mb-2">
                  College Name
                </label>
                <select
                  name="college_name"
                  value={config.college_name}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  {COLLEGES.map(college => (
                    <option key={college} value={college}>{college}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-gray-700 font-medium mb-2">
                  Exam Name
                </label>
                <select
                  name="exam_name"
                  value={config.exam_name}
                  onChange={handleInputChange}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                >
                  {EXAMS.map(exam => (
                    <option key={exam} value={exam}>{exam}</option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-gray-700 font-medium mb-2">
                  Time Limit
                </label>
                <input
                  type="text"
                  name="time_limit"
                  value={config.time_limit}
                  onChange={handleInputChange}
                  placeholder="e.g., 3 Hours"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
              </div>

              <div>
                <label className="block text-gray-700 font-medium mb-2">
                  Total Marks
                </label>
                <input
                  type="number"
                  name="total_marks"
                  value={config.total_marks}
                  onChange={handleInputChange}
                  min="60"
                  max="100"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
              </div>

              <div className="space-y-3 pt-4">
                <Button
                  onClick={handleGenerate}
                  disabled={loading || !config.subject.trim()}
                  variant="primary"
                >
                  {loading ? 'Generating...' : 'Generate Paper'}
                </Button>

                {generatedSuccessfully && (
                  <div className="space-y-2">
                    <Button
                      onClick={handleDownloadPDF}
                      disabled={loading}
                      variant="success"
                    >
                      📥 Download PDF
                    </Button>
                    <Button
                      onClick={handleDownloadWord}
                      disabled={loading}
                      variant="success"
                    >
                      📥 Download Word
                    </Button>
                  </div>
                )}
              </div>
            </form>
          </Card>
        </div>

        {/* Paper Summary or Preview */}
        <div className="lg:col-span-2">
          {loading ? (
            <Card>
              <LoadingSpinner />
            </Card>
          ) : paper ? (
            <>
              {/* Paper Summary */}
              <Card className="mb-8">
                <h3 className="text-xl font-semibold mb-6">Paper Summary</h3>
                
                <div className="mb-6 p-4 bg-gray-50 rounded-lg">
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <p className="text-gray-600 text-sm">Subject</p>
                      <p className="font-semibold text-lg">{paper.subject}</p>
                    </div>
                    <div>
                      <p className="text-gray-600 text-sm">College</p>
                      <p className="font-semibold text-lg">{paper.college_name}</p>
                    </div>
                    <div>
                      <p className="text-gray-600 text-sm">Total Marks</p>
                      <p className="font-semibold text-lg">{paper.total_marks}</p>
                    </div>
                    <div>
                      <p className="text-gray-600 text-sm">Time</p>
                      <p className="font-semibold text-lg">{paper.time_limit}</p>
                    </div>
                  </div>
                </div>

                <div className="border-t pt-6">
                  <h4 className="font-semibold mb-4">Part A: 2-Mark Questions</h4>
                  <div className="space-y-3 mb-6 max-h-48 overflow-y-auto">
                    {paper.part_a_questions.map((q, idx) => (
                      <div key={idx} className="text-sm p-3 bg-blue-50 rounded">
                        <p className="font-medium text-blue-900">{idx + 1}. {q.question_text}</p>
                        <p className="text-xs text-blue-700 mt-1">Unit: {q.unit} | Level: {q.difficulty}</p>
                      </div>
                    ))}
                  </div>

                  <h4 className="font-semibold mb-4">Part B: 10-Mark Questions (OR Pairs)</h4>
                  <div className="space-y-4 max-h-48 overflow-y-auto">
                    {paper.part_b_questions.map((pair, idx) => (
                      <div key={idx} className="text-sm p-3 bg-purple-50 rounded">
                        <p className="font-medium text-purple-900">Q{idx + 1} (a): {pair[0].question_text}</p>
                        <p className="text-xs text-purple-700 my-2">OR</p>
                        <p className="font-medium text-purple-900">Q{idx + 1} (b): {pair[1].question_text}</p>
                      </div>
                    ))}
                  </div>
                </div>

                {generatedSuccessfully && (
                  <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-lg">
                    <p className="text-green-700 font-semibold">✓ Paper generated successfully!</p>
                    <p className="text-green-600 text-sm mt-1">Download as PDF or Word format above.</p>
                  </div>
                )}
              </Card>
            </>
          ) : (
            <Card>
              <p className="text-gray-600 text-center py-8">
                Configure the options on the left and click "Generate Paper" to create a question paper.
              </p>
            </Card>
          )}
        </div>
      </div>
    </div>
  )
}
