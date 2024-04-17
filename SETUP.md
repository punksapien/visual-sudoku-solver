# setup guide

quick setup guide for sudokuAI

## whats new

completely rewritten from scratch:
- cleaner code structure
- casual naming (img instead of image, etc)
- visualization mode to see whats happening
- works on m1 macs

## directory structure

```
api/              # backend stuff
  routes/         # api endpoints
  services/       # main processing code
  models/         # cnn model
  vision/         # opencv image processing

web/              # frontend
  src/
    components/   # react components
    styles/       # css
```

## backend setup

```bash
# install deps
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# build c++ solver (important!)
cd api
chmod +x build.sh
./build.sh

# run server
python main.py
```

server runs on port 8000

## frontend setup

```bash
cd web
npm install
npm run dev
```

runs on port 5173

## new features

### visualization mode
- toggle "show processing" in ui
- see extracted cell images
- cnn confidence scores
- shows how it recognizes digits

uses `/api/v1/detect-visual` endpoint which returns base64 images of each cell

## api changes

endpoints:
- `/api/v1/detect` - normal detection
- `/api/v1/detect-visual` - with cell images
- `/api/v1/solve` - solve puzzle
- `/api/v1/health` - health check

## code style

kept it simple:
- short variable names (img, gimg, csz, etc)
- minimal comments
- no fancy docstrings
- functional > oop where possible

## testing

1. run backend: `cd api && python main.py`
2. run frontend: `cd web && npm run dev`
3. open browser: `http://localhost:5173`
4. upload test image (sud.jpg or sud6.jpg)
5. toggle visualization to see processing
6. click solve

## common issues

**c++ build fails:**
make sure xcode cli tools installed
```bash
xcode-select --install
```

**import errors:**
run from api/ directory
```bash
cd api
python main.py
```

**port in use:**
change port in api/main.py or web/vite.config.js

## m1 optimization

- c++ extension compiles for arm64
- tensorflow metal for gpu
- all deps work natively

## notes

- visualization is slower (saves images)
- regular mode is faster
- works best with clear suduko images
- grid should be biggest thing in image

## extracted digits directory

when processing images, all extracted cells saved as PNG files in `extracted_digits/`:

```
extracted_digits/
├── cell_0_0.png    (28x28 pixels)
├── cell_0_1.png
├── cell_0_2.png
├── ...
└── cell_8_8.png
```

these are the exact images fed to the cnn. good for debugging!

directory auto-clears on each new image.

thats it! pretty straightforward
