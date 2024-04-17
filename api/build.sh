#!/bin/bash
# Build the C++ solver extension

set -e

echo "Building sudoku solver extension..."

cd services/solver
python setup.py build_ext --inplace

echo "✓ Extension built successfully!"
echo "Output: sudoku.*.so"
