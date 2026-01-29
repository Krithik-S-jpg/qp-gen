import { useState } from 'react'
import { Card, ErrorMessage, SuccessMessage, LoadingSpinner, Button } from '../components/Common'
import { questionService } from '../services/api'

export const UploadDocuments = () => {
  const [file, setFile] = useState(null)
  const [subject, setSubject] = useState('')
  const [fileType, setFileType] = useState('pdf')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [success, setSuccess] = useState(null)

  const handleFileChange = (e) => {
    const uploadedFile = e.target.files[0]
    if (uploadedFile) {
      // Validate file type
      const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'application/vnd.ms-excel', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet']
      if (!validTypes.includes(uploadedFile.type)) {
        setError('Please upload a valid PDF, Word (.docx), or Excel file')
        setFile(null)
        return
      }
      setFile(uploadedFile)
      setError(null)
    }
  }

  const handleUpload = async (e) => {
    e.preventDefault()

    if (!file) {
      setError('Please select a file')
      return
    }

    if (!subject.trim()) {
      setError('Please enter a subject name')
      return
    }

    setLoading(true)
    setError(null)
    setSuccess(null)

    try {
      const formData = new FormData()
      formData.append('file', file)
      formData.append('subject', subject)
      formData.append('file_type', file.type.includes('pdf') ? 'pdf' : file.type.includes('spreadsheet') ? 'excel' : 'word')

      await questionService.uploadDocument(formData)
      setSuccess(`Document uploaded successfully! Questions extracted from ${file.name}`)
      setFile(null)
      setSubject('')
      
      // Reset file input
      document.getElementById('file-input').value = ''
    } catch (err) {
      setError(err.message || 'Failed to upload document. Please check the file format.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-2xl mx-auto p-6">
      <Card>
        <h1 className="text-3xl font-bold mb-2">📄 Upload Question Documents</h1>
        <p className="text-gray-600 mb-6">Upload PDF, Word, or Excel files containing questions</p>

        {error && <ErrorMessage message={error} />}
        {success && <SuccessMessage message={success} />}

        <form onSubmit={handleUpload} className="space-y-6">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Subject Name *
            </label>
            <input
              type="text"
              value={subject}
              onChange={(e) => setSubject(e.target.value)}
              placeholder="e.g., Mathematics, Physics, Chemistry"
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Upload File (PDF, Word, or Excel) *
            </label>
            <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center">
              <input
                id="file-input"
                type="file"
                accept=".pdf,.docx,.xlsx,.xls"
                onChange={handleFileChange}
                className="hidden"
              />
              <label
                htmlFor="file-input"
                className="cursor-pointer block"
              >
                <div className="text-4xl mb-3">📁</div>
                <div className="font-semibold text-blue-600 hover:text-blue-700">
                  Click to upload
                </div>
                <p className="text-sm text-gray-500 mt-1">
                  Supported: PDF, Word (.docx), Excel (.xlsx, .xls)
                </p>
              </label>
              {file && (
                <div className="mt-4 bg-green-50 border border-green-200 rounded p-3">
                  <p className="text-sm font-medium text-green-800">✓ File selected: {file.name}</p>
                </div>
              )}
            </div>
          </div>

          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <p className="text-sm text-gray-700">
              <strong>Note:</strong> The system will automatically extract questions from your document. 
              Ensure questions follow the format:
            </p>
            <ul className="text-sm text-gray-600 mt-2 ml-4 list-disc">
              <li>Include question text, marks, unit/topic, and difficulty level</li>
              <li>For 10-mark questions, indicate OR pairs (a) and (b)</li>
            </ul>
          </div>

          <Button
            onClick={handleUpload}
            disabled={loading}
            className="w-full"
          >
            {loading ? 'Uploading...' : '📤 Upload Document'}
          </Button>
        </form>
      </Card>
    </div>
  )
}
