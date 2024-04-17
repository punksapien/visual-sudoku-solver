# api endpoints

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import List
import uuid
import os

from api.services.engine import SudokuEngine
from api.services.config import settings


router = APIRouter()
eng = SudokuEngine()


def check_file(fname):
    # check if file type is ok
    return '.' in fname and fname.rsplit('.', 1)[1].lower() in settings.ALLOWED_EXTENSIONS


@router.post("/detect")
async def detect_grid(file: UploadFile = File(...)):
    # upload image and detect suduko grid
    if not file.filename:
        raise HTTPException(status_code=400, detail="no file")

    if not check_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"invalid file. allowed: {settings.ALLOWED_EXTENSIONS}"
        )

    fext = file.filename.rsplit('.', 1)[1].lower()
    fname = f"{uuid.uuid4()}.{fext}"
    fpath = settings.UPLOAD_DIR / fname

    try:
        data = await file.read()

        if len(data) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=400, detail="file too big")

        with open(fpath, "wb") as f:
            f.write(data)

        grid = eng.detect_grid(str(fpath))
        os.remove(fpath)

        return JSONResponse(content={
            "success": True,
            "grid": grid
        })

    except ValueError as e:
        if fpath.exists():
            os.remove(fpath)
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        if fpath.exists():
            os.remove(fpath)
        raise HTTPException(status_code=500, detail=f"error: {str(e)}")


@router.post("/detect-visual")
async def detect_visual(file: UploadFile = File(...)):
    # same as detect but returns cell images for visualization
    if not file.filename:
        raise HTTPException(status_code=400, detail="no file")

    if not check_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"invalid file. allowed: {settings.ALLOWED_EXTENSIONS}"
        )

    fext = file.filename.rsplit('.', 1)[1].lower()
    fname = f"{uuid.uuid4()}.{fext}"
    fpath = settings.UPLOAD_DIR / fname

    try:
        data = await file.read()

        if len(data) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=400, detail="file too big")

        with open(fpath, "wb") as f:
            f.write(data)

        grid, cells = eng.detect_grid(str(fpath), visual=True)
        os.remove(fpath)

        return JSONResponse(content={
            "success": True,
            "grid": grid,
            "cells": cells  # array of {row, col, digit, confidence, img}
        })

    except Exception as e:
        if fpath.exists():
            os.remove(fpath)
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/solve")
async def solve_puzzle(grid: List[List[int]]):
    # solve suduko puzzle
    if len(grid) != 9 or any(len(row) != 9 for row in grid):
        raise HTTPException(status_code=400, detail="grid must be 9x9")

    try:
        sol = eng.solve(grid)

        return JSONResponse(content={
            "success": True,
            "solution": sol
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"solve error: {str(e)}")


@router.post("/process")
async def process_image(file: UploadFile = File(...)):
    # detect + solve in one go
    if not file.filename:
        raise HTTPException(status_code=400, detail="no file")

    if not check_file(file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"invalid file. allowed: {settings.ALLOWED_EXTENSIONS}"
        )

    fext = file.filename.rsplit('.', 1)[1].lower()
    fname = f"{uuid.uuid4()}.{fext}"
    fpath = settings.UPLOAD_DIR / fname

    try:
        data = await file.read()

        if len(data) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=400, detail="file too big")

        with open(fpath, "wb") as f:
            f.write(data)

        det, sol = eng.process(str(fpath))
        os.remove(fpath)

        return JSONResponse(content={
            "success": True,
            "detected": det,
            "solution": sol
        })

    except Exception as e:
        if fpath.exists():
            os.remove(fpath)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    # check if service is running
    return {
        "status": "ok",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION
    }
