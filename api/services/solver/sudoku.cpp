#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include <vector>
#include <set>
#include <algorithm>
#include <cstdio>
#include <cstdlib>

using namespace std;

// Global storage for the solved sudoku grid
vector<int> temp_row(9);
vector<vector<int>> solved_sudoku(9, temp_row);

/**
 * Calculate possible values for each empty cell in the sudoku grid
 */
void calculate_possibilities(vector<vector<int>> grid, set<int> possibilities[9][9]) {
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) {
            if (grid[i][j] == 0) {
                set<int> possible_values;
                // Initially all values 1-9 are possible
                for (int z = 1; z < 10; z++) {
                    possible_values.insert(z);
                }

                // Remove values that already exist in row, column, or 3x3 box
                for (int x = 0; x < 9; x++) {
                    possible_values.erase(grid[x][j]);  // Column
                    possible_values.erase(grid[i][x]);  // Row
                    possible_values.erase(grid[3*(i/3) + x%3][3*(j/3) + x/3]);  // 3x3 box
                }

                possibilities[i][j].clear();
                possibilities[i][j].insert(possible_values.begin(), possible_values.end());
            }
        }
    }
}

/**
 * Check if the current sudoku grid is valid (no duplicates in rows, columns, or boxes)
 */
bool is_valid_grid(vector<vector<int>> grid) {
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) {
            for (int x = 0; x < 9; x++) {
                // Check row
                if (grid[i][j] == grid[x][j] && i != x)
                    return false;
                // Check column
                if (grid[i][j] == grid[i][x] && j != x)
                    return false;
                // Check 3x3 box
                if (grid[i][j] == grid[3*(i/3) + x%3][3*(j/3) + x/3] &&
                    i != 3*(i/3) + x%3 && j != 3*(j/3) + x/3)
                    return false;
            }
        }
    }
    return true;
}

/**
 * Recursive backtracking algorithm to solve sudoku
 */
bool solve_sudoku_recursive(vector<vector<int>> grid, set<int> possibilities[9][9]) {
    bool is_complete = true;

    // Check if grid is complete
    for (int i = 0; i < 9 && is_complete; i++) {
        for (int j = 0; j < 9 && is_complete; j++) {
            if (grid[i][j] == 0)
                is_complete = false;
        }
    }

    // If complete and valid, save the solution
    if (is_complete && is_valid_grid(grid)) {
        for (int i = 0; i < 9; i++) {
            for (int j = 0; j < 9; j++) {
                solved_sudoku[i][j] = grid[i][j];
            }
        }
        return true;
    }

    calculate_possibilities(grid, possibilities);

    // Check for invalid state (cell with no possibilities)
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) {
            if (possibilities[i][j].size() == 0 && grid[i][j] == 0)
                return false;
        }
    }

    // Fill cells that have only one possibility
    bool filled_any = false;
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) {
            if (possibilities[i][j].size() == 1 && grid[i][j] == 0) {
                grid[i][j] = *possibilities[i][j].begin();
                filled_any = true;
            }
        }
    }

    if (filled_any)
        return solve_sudoku_recursive(grid, possibilities);

    // Try backtracking with cells having fewest possibilities
    int num_possibilities = 2;
    bool found = false;

    while (num_possibilities < 10 && !found) {
        for (int i = 0; i < 9 && !found; i++) {
            for (int j = 0; j < 9 && !found; j++) {
                if (int(possibilities[i][j].size()) == num_possibilities && grid[i][j] == 0) {
                    for (set<int>::iterator it = possibilities[i][j].begin();
                         it != possibilities[i][j].end() && !found; it++) {
                        grid[i][j] = *it;
                        if (solve_sudoku_recursive(grid, possibilities))
                            found = true;
                    }
                }
            }
        }
        num_possibilities++;
    }

    return false;
}

/**
 * Python C API wrapper for sudoku solver
 */
static PyObject* sudoku_solve(PyObject *self, PyObject *args) {
    vector<vector<int>> sudoku(9, temp_row);
    const char *grid_string;

    if (!PyArg_ParseTuple(args, "s", &grid_string))
        return NULL;

    // Parse input string into 9x9 grid
    for (int i = 0; i < 9; ++i) {
        for (int j = 0; j < 9; j++) {
            sudoku[i][j] = int(grid_string[i*9 + j] - '0');
        }
    }

    // Solve the sudoku
    set<int> possibilities[9][9];
    solve_sudoku_recursive(sudoku, possibilities);

    // Convert solution to Python list
    PyObject* result = PyList_New(Py_ssize_t(9));
    PyObject* rows[9];

    for (int i = 0; i < 9; ++i) {
        rows[i] = PyList_New(Py_ssize_t(9));
        for (int j = 0; j < 9; ++j) {
            PyList_SetItem(rows[i], j, PyLong_FromLong(solved_sudoku[i][j]));
        }
        PyList_SetItem(result, i, rows[i]);
    }

    return result;
}

static PyMethodDef sudoku_methods[] = {
    {"solve", sudoku_solve, METH_VARARGS, "Solve a sudoku puzzle"},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef sudoku_module = {
    PyModuleDef_HEAD_INIT,
    "sudoku",
    "Sudoku solver module using backtracking algorithm",
    -1,
    sudoku_methods
};

PyMODINIT_FUNC PyInit_sudoku(void) {
    return PyModule_Create(&sudoku_module);
}
