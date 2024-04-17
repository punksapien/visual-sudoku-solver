# processing flow

## how digits are extracted and stored

### full pipeline:

```
1. UPLOAD IMAGE
   └─> sud.jpg

2. EXTRACT GRID (opencv)
   └─> 720x720 warped grid image

3. STAGE 1: EXTRACT ALL CELLS
   ├─> loop through 9x9 grid
   ├─> extract each cell (80x80 pixels)
   ├─> process to 28x28 pixels
   ├─> SAVE TO DISK ──┐
   └─> store in memory  │
                        │
   extracted_digits/    │
   ├── cell_0_0.png  <──┘
   ├── cell_0_1.png
   ├── cell_0_2.png
   ├── ...
   └── cell_8_8.png

   cells array (memory):
   [
     {'img': np.array(28x28), 'row': 0, 'col': 0, 'path': '...'},
     {'img': np.array(28x28), 'row': 0, 'col': 1, 'path': '...'},
     ...
   ]

4. STAGE 2: CNN RECOGNITION
   ├─> for each cell in cells[]
   ├─> pass img to cnn
   ├─> get probabilities
   └─> store digit + confidence

   digits array:
   [
     [5, 3, 0, ...],
     [6, 0, 0, ...],
     ...
   ]

5. SOLVE (c++ solver)
   └─> backtracking algorithm

6. RETURN SOLUTION
```

## two-stage approach

### stage 1: extraction
- extracts all 81 cells first
- saves each as PNG file on disk
- stores numpy arrays in memory
- NO cnn processing yet

### stage 2: recognition
- loops through stored cells
- passes to cnn one by one
- stores recognized digits
- builds final grid

## storage locations

1. **disk** (`extracted_digits/`):
   - png files (28x28 pixels)
   - named `cell_row_col.png`
   - cleared on each new image
   - good for debugging

2. **memory** (cells array):
   - numpy arrays
   - includes position info
   - passed to cnn
   - temporary

3. **final result** (digits array):
   - 9x9 python list
   - recognized digits
   - sent to frontend / solver

## example flow

```
input: sud.jpg

extract grid → 720x720 image

extract cells:
  cell[0,0] → process → save disk → store memory
  cell[0,1] → process → save disk → store memory
  ...
  cell[8,8] → process → save disk → store memory

recognize cells:
  cells[0] → cnn → digit=5, conf=98%
  cells[1] → cnn → digit=3, conf=95%
  ...

solve:
  [[5,3,0,...], [...]] → c++ solver → solution

output: solved grid
```

## files created

after processing one image:

```
extracted_digits/
├── cell_0_0.png
├── cell_0_1.png
├── cell_0_3.png
├── cell_0_4.png
├── cell_0_7.png
├── cell_1_0.png
...
└── cell_8_7.png
```

(only cells with digits, empty cells not saved)

each file is exactly what the cnn sees!
