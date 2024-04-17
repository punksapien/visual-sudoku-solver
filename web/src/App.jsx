import { useState } from 'react'
import Upload from './components/Upload'
import SudokuGrid from './components/SudokuGrid'
import CellViewer from './components/CellViewer'

function App() {
  const [detectedGrid, setDetectedGrid] = useState(null)
  const [solvedGrid, setSolvedGrid] = useState(null)
  const [cellsData, setCellsData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [visualMode, setVisualMode] = useState(false)

  const handleUpload = async (file) => {
    setLoading(true)
    setError(null)
    setDetectedGrid(null)
    setSolvedGrid(null)
    setCellsData(null)

    const formData = new FormData()
    formData.append('file', file)

    try {
      const endpoint = visualMode ? '/api/v1/detect-visual' : '/api/v1/detect'
      const res = await fetch(endpoint, {
        method: 'POST',
        body: formData,
      })

      if (!res.ok) {
        throw new Error('failed to process image')
      }

      const data = await res.json()
      setDetectedGrid(data.grid)

      if (visualMode && data.cells) {
        setCellsData(data.cells)
      }

    } catch (err) {
      setError(err.message || 'error occured')
    } finally {
      setLoading(false)
    }
  }

  const handleSolve = async () => {
    if (!detectedGrid) return

    setLoading(true)
    setError(null)

    try {
      const res = await fetch('/api/v1/solve', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(detectedGrid),
      })

      if (!res.ok) {
        throw new Error('failed to solve')
      }

      const data = await res.json()
      setSolvedGrid(data.solution)

    } catch (err) {
      setError(err.message || 'solve failed')
    } finally {
      setLoading(false)
    }
  }

  const handleCellChange = (row, col, value) => {
    const newGrid = detectedGrid.map(r => [...r])
    newGrid[row][col] = value
    setDetectedGrid(newGrid)
    setSolvedGrid(null)
  }

  const handleReset = () => {
    setDetectedGrid(null)
    setSolvedGrid(null)
    setCellsData(null)
    setError(null)
  }

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1>🤖 sudokuAI</h1>
          <p>ai-powered sudoku solver using cv & neural networks</p>
        </header>

        <div style={{ textAlign: 'center', marginBottom: '1rem' }}>
          <label className="visual-toggle">
            <input
              type="checkbox"
              checked={visualMode}
              onChange={(e) => setVisualMode(e.target.checked)}
            />
            <span style={{ marginLeft: '0.5rem' }}>show processing (slower)</span>
          </label>
        </div>

        <Upload onUpload={handleUpload} loading={loading} />

        {error && (
          <div className="error">
            ⚠️ {error}
          </div>
        )}

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>analyzing puzzle...</p>
          </div>
        )}

        {visualMode && cellsData && (
          <CellViewer cells={cellsData} />
        )}

        {detectedGrid && (
          <>
            <div className="grids-container">
              <SudokuGrid
                grid={detectedGrid}
                title="detected"
                editable={true}
                onCellChange={handleCellChange}
              />

              {solvedGrid && (
                <SudokuGrid
                  grid={solvedGrid}
                  title="solution"
                />
              )}
            </div>

            <div style={{ textAlign: 'center', marginTop: '2rem' }}>
              {!solvedGrid ? (
                <button
                  className="btn btn-primary"
                  onClick={handleSolve}
                  disabled={loading}
                >
                  solve
                </button>
              ) : (
                <div className="success">
                  ✓ solved!
                </div>
              )}

              <button
                className="btn btn-secondary"
                onClick={handleReset}
                style={{ marginLeft: '1rem' }}
              >
                new puzzle
              </button>
            </div>
          </>
        )}
      </div>
    </div>
  )
}

export default App
