export default function CellViewer({ cells }) {
  if (!cells || cells.length === 0) return null

  return (
    <div className="cell-viewer">
      <h3 className="viewer-title">🔍 extracted cells</h3>
      <div className="cells-grid">
        {cells.map((cell, idx) => (
          <div key={idx} className="cell-item">
            <img
              src={`data:image/png;base64,${cell.img}`}
              alt={`Cell ${cell.row}-${cell.col}`}
              className="cell-img"
            />
            <div className="cell-info">
              <span className="cell-digit">{cell.digit}</span>
              <span className="cell-conf">{cell.confidence}%</span>
            </div>
            <div className="cell-pos">
              [{cell.row},{cell.col}]
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
