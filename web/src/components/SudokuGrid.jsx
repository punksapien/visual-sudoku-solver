export default function SudokuGrid({ grid, title, editable = false, onCellChange }) {
  if (!grid) return null

  const handleCellClick = (row, col) => {
    if (!editable || !onCellChange) return

    const newValue = prompt('Enter digit (0-9, 0 for empty):')
    if (newValue !== null) {
      const digit = parseInt(newValue)
      if (!isNaN(digit) && digit >= 0 && digit <= 9) {
        onCellChange(row, col, digit)
      }
    }
  }

  return (
    <div className="grid-section">
      <h2 className="grid-title">{title}</h2>

      <div className="sudoku-grid">
        {grid.map((row, i) =>
          row.map((cell, j) => (
            <div
              key={`${i}-${j}`}
              className={`sudoku-cell ${
                editable ? 'editable' : ''
              } ${
                cell === 0 || cell === -1 ? 'empty' : ''
              } ${
                title.includes('Solution') && cell !== 0 ? 'solved' : ''
              }`}
              onClick={() => handleCellClick(i, j)}
            >
              {cell === 0 || cell === -1 ? '' : cell}
            </div>
          ))
        )}
      </div>
    </div>
  )
}
