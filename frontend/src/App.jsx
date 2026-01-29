/**
 * Main App component
 */

import { useState } from 'react'
import { Navbar } from './components/Navbar'
import { UploadDocuments } from './pages/UploadDocuments'
import { GenerateQuestionPaper } from './pages/GenerateQuestionPaper'
import './index.css'

export default function App() {
  const [currentPage, setCurrentPage] = useState('upload')

  const renderPage = () => {
    switch (currentPage) {
      case 'upload':
        return <UploadDocuments />
      case 'generate':
        return <GenerateQuestionPaper />
      default:
        return <UploadDocuments />
    }
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar currentPage={currentPage} onPageChange={setCurrentPage} />
      <main>
        {renderPage()}
      </main>
      <footer className="bg-gray-800 text-white text-center py-6 mt-12">
        <p>Question Paper Generator © 2024 | All Rights Reserved</p>
      </footer>
    </div>
  )
}
