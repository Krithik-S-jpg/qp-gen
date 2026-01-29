/**
 * Navigation bar component
 */

export const Navbar = ({ currentPage, onPageChange }) => {
  const pages = [
    { id: 'upload', label: 'Upload Documents' },
    { id: 'generate', label: 'Generate Paper' }
  ]

  return (
    <nav className="bg-gradient-to-r from-blue-600 to-blue-800 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center">
            <h1 className="text-2xl font-bold">📋 Question Paper Generator</h1>
          </div>
          <div className="flex gap-6">
            {pages.map(page => (
              <button
                key={page.id}
                onClick={() => onPageChange(page.id)}
                className={`px-4 py-2 rounded-lg font-medium transition ${
                  currentPage === page.id
                    ? 'bg-white text-blue-600'
                    : 'hover:bg-blue-700'
                }`}
              >
                {page.label}
              </button>
            ))}
          </div>
        </div>
      </div>
    </nav>
  )
}
