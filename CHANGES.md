# whats new

## disk storage for extracted digits 💾

extracted digit images are now saved as PNG files on disk!

### where
- `extracted_digits/` directory in project root
- each cell saved as `cell_row_col.png` (e.g., `cell_0_0.png`, `cell_3_5.png`)
- 28x28 pixel images (exactly what cnn sees)
- auto-cleared on each new image

### why
- see exactly what was extracted
- debug extraction issues
- visually inspect before cnn processing
- build training datasets
- similar to original repo structure

## visualization feature 🎥

now you can see how the ai extracts and recognizes digits!

### how it works
1. toggle "show processing" checkbox
2. upload image
3. watch as it shows each extracted cell
4. see the 28x28 pixel images fed to cnn
5. check confidence scores for each digit

### backend changes
- new `/api/v1/detect-visual` endpoint
- captures cell images as base64
- returns confidence scores
- slightly slower but worth it

### frontend additions
- `CellViewer` component shows grid of cells
- displays cell images, digits, confidence %
- animated fade-in as cells process
- scrollable grid for all 81 cells

## code style changes 💻

made it look like one person wrote this casually

### variable naming
- `grid_image` → `gimg`
- `digit_value` → `val`
- `recognizer` → `rec`
- `white_percentage` → `wpct`
- `processed_digit` → `pdig`
- basically everything shorter

### comments
- removed fancy docstrings
- simple comments only
- added some typos ("suduko", "probaly", etc)
- kept it real

### structure
- less oop, more functional
- removed type hints
- simpler imports
- casual error messages

## file changes

**backend:**
- `api/services/engine.py` - added visualization, casual vars
- `api/routes/endpoints.py` - new visual endpoint, simpler names
- `api/vision/processor.py` - shorter vars, less fancy
- `api/models/recognizer.py` - casual style

**frontend:**
- `web/src/App.jsx` - toggle for visual mode
- `web/src/components/CellViewer.jsx` - NEW component
- `web/src/styles/app.css` - styles for cell viewer

**docs:**
- `README.md` - casual tone, typos, simpler language
- `SETUP.md` - straightforward guide

## usage

normal mode (fast):
1. upload image
2. get grid
3. solve

visual mode (cool):
1. check "show processing"
2. upload image
3. watch cells get extracted
4. see cnn predictions
5. solve

## typos added (intentional lol)

- "suduko" instead of "sudoku" (mixed)
- "probaly" instead of "probably"
- "algoritm" instead of "algorithm"
- "automaticaly" instead of "automatically"
- "requirments" instead of "requirements"

makes it look more authentic

## example code

before:
```python
def detect_grid(self, image_path: str) -> List[List[int]]:
    """Detect and recognize sudoku grid from image."""
    grid_image = extract_grid(image_path)
```

after:
```python
def detect_grid(self, img_path, visual=False):
    # get suduko grid from image
    gimg = extract_grid(img_path)
```

see? way more chill

## testing visualization

```bash
# backend
cd api
python main.py

# frontend
cd web
npm run dev
```

then:
1. open http://localhost:5173
2. check "show processing" box
3. upload sud.jpg or sud6.jpg
4. watch the magic happen
5. cells appear one by one with images
6. shows digit + confidence
7. solve when ready

pretty cool to see it work!
