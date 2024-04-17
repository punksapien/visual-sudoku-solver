# main suduko processing stuff

import numpy as np
import cv2
import base64
import os
import shutil
from pathlib import Path
from typing import List, Tuple

from api.vision.processor import extract_grid, process_cell, remove_boundaries
from api.models.recognizer import DigitRecognizer


class SudokuEngine:

    def __init__(self):
        self.rec = DigitRecognizer()  # digit recognizer model
        self.digits_dir = Path("extracted_digits")

    def detect_grid(self, img_path, visual=False, save_cells=True):
        # get suduko grid from image
        gimg = extract_grid(img_path)

        if gimg is None:
            raise ValueError("couldnt find sudoku grid in image")

        digits = np.full((9, 9), 0, dtype=int)
        gsz = gimg.shape[0]
        csz = gsz // 9

        # clear old extracted digits and create fresh dir
        if save_cells:
            if self.digits_dir.exists():
                shutil.rmtree(self.digits_dir)
            self.digits_dir.mkdir(exist_ok=True)

        # STAGE 1: extract all cells first and store them
        cells = []

        # loop thru each cell and extract digit images
        for i in range(0, gsz - csz + 1, csz):
            for j in range(0, gsz - csz + 1, csz):
                ridx = i // csz
                cidx = j // csz

                cell = gimg[i:i+csz, j:j+csz].copy()
                cell_clean = remove_boundaries(cell)

                # check if cell has digit (white pixels)
                wpix = np.count_nonzero(cell_clean == 255)
                wpct = (wpix * 100.0) / cell_clean.size

                if wpct > 1:
                    pad = int(csz * 0.12)
                    droi = gimg[i+pad:i+csz-pad, j+pad:j+csz-pad]

                    # process cell and store it
                    pdig = process_cell(droi)

                    # save to disk as image file
                    cell_data = {
                        'img': pdig,
                        'row': ridx,
                        'col': cidx
                    }

                    if save_cells:
                        fname = f"cell_{ridx}_{cidx}.png"
                        fpath = self.digits_dir / fname
                        cv2.imwrite(str(fpath), pdig)
                        cell_data['path'] = str(fpath)

                    cells.append(cell_data)
                else:
                    # empty cell
                    digits[ridx][cidx] = 0

        # STAGE 2: now pass all cells to cnn one by one
        cells_data = [] if visual else None

        for cell in cells:
            # pass to cnn
            probs = self.rec.predict(cell['img'])
            val = int(np.argmax(probs))
            conf = float(probs[val]) * 100

            # store recognized digit
            digits[cell['row']][cell['col']] = val

            # save cell data for visualization
            if visual:
                # convert cell image to base64
                _, buf = cv2.imencode('.png', cell['img'])
                img_b64 = base64.b64encode(buf).decode('utf-8')

                cells_data.append({
                    'row': cell['row'],
                    'col': cell['col'],
                    'digit': val,
                    'confidence': round(conf, 1),
                    'img': img_b64
                })

        if visual:
            return digits.tolist(), cells_data
        return digits.tolist()

    def solve(self, grid):
        # solve suduko puzzle using c++ solver
        try:
            from api.services.solver import sudoku
        except ImportError:
            raise ImportError(
                "solver not built. run: cd api/services/solver && python setup.py build_ext --inplace"
            )

        gstr = ''
        for row in grid:
            for v in row:
                gstr += str(max(0, v))

        sol = sudoku.solve(gstr)
        return sol

    def process(self, img_path):
        # complete pipeline - detect and solve
        det = self.detect_grid(img_path)
        sol = self.solve(det)
        return det, sol
