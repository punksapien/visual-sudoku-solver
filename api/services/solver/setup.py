from setuptools import setup, Extension
import sys

# Auto-detect Python include paths
sudoku_extension = Extension(
    'sudoku',
    sources=['sudoku.cpp'],
    language='c++',
    extra_compile_args=['-std=c++11']
)

setup(
    name='SudokuSolver',
    version='2.0',
    description='Fast sudoku solver using backtracking algorithm',
    ext_modules=[sudoku_extension],
    python_requires='>=3.9',
)
