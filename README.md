# sudokuAI

ai powered suduko solver that uses computer vision and neural nets to solve puzzles from images

## what it does

- takes image of sudoku puzzle
- finds the grid using opencv contours
- recognizes digits with cnn (trained on mnist)
- solves using backtracking algoritm in c++
- shows you the solution

## features

- 🖼 detects suduko grid automaticaly
- 🧠 cnn digit recognition
- ⚡ fast c++ solver
- 🎨 react frontend
- 💻 works on m1 macs (apple silicon)
- 🔍 **NEW**: visualize cell extraction & recognition (slower but cool to watch)

## tech stack

**backend:**
- fastapi
- tensorflow + metal (for m1 gpu)
- keras
- opencv
- c++

**frontend:**
- react 18
- vite
- vanilla css (no libraries)

## setup

### requirments

- python 3.11+
- nodejs 18+
- xcode command line tools (for compiling c++)

```bash
xcode-select --install
```

### quick start

```bash
# backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# build c++ solver
cd api
chmod +x build.sh
./build.sh

# run api
python main.py
```

api runs at `http://localhost:8000`

```bash
# frontend
cd web
npm install
npm run dev
```

frontend at `http://localhost:5173`

## usage

1. open app in browser
2. upload suduko image (jpg/png)
3. toggle "show processing" to see cell extraction (optional)
4. edit any wrong digits if needed
5. click solve
6. done!

## how it works

1. **find grid**: uses opencv to find biggest contour (the suduko grid)
2. **perspective transform**: warps grid to square
3. **extract cells**: splits into 9x9 cells
4. **recognize digits**: cnn predicts each digit
5. **solve**: c++ backtracking solver
6. **display**: shows solution

## visualization mode

check the "show processing" box to see:
- extracted cell images (28x28 pixels)
- cnn confidence scores
- real-time digit recognition

**bonus**: extracted digits are saved as PNG files in `extracted_digits/` directory so you can see exactly what the cnn sees. each file named like `cell_0_0.png` (row_col)

## api endpoints

- `POST /api/v1/detect` - detect grid from image
- `POST /api/v1/detect-visual` - same but returns cell images
- `POST /api/v1/solve` - solve puzzle
- `GET /api/v1/health` - health check

## structure

```
api/
  routes/      # endpoints
  services/    # main logic
  models/      # cnn stuff
  vision/      # opencv processing

web/
  src/
    components/
    styles/
```

## notes

- works best with clear images
- grid should be biggest object in image
- probaly wont work if image is too blurry
- c++ solver is compiled for arm64 (m1/m2)

## troubleshooting

**build fails:**
```bash
cd api/services/solver
python setup.py build_ext --inplace
```

**tensorflow issues:**
```bash
pip install tensorflow-metal
```

**import errors:**
make sure youre in api/ directory when running

## todo

- [ ] support more image formats
- [ ] better error handling
- [ ] maybe add confidence threshold
- [ ] optimize cell extraction

## license

mit or something idk

---

built with opencv, tensorflow, react, and way too much coffee ☕
