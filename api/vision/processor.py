# image processing for suduko grid detection

import cv2
import numpy as np


def flood_fill(img, si, sj, newcol, oldcol):
    # fill pixels using dfs
    stk = [(si, sj)]
    cnt = 0

    while stk:
        i, j = stk.pop()

        if (i < 0 or i >= img.shape[0] or j < 0 or j >= img.shape[1] or
            int(img[i][j]) == int(newcol) or int(img[i][j]) != oldcol):
            continue

        img[i, j] = newcol
        cnt += 1
        stk.extend([(i+1, j), (i-1, j), (i, j+1), (i, j-1)])

    return img, cnt


def shift_image(img, sy, sx):
    # shift image by offsets
    res = np.zeros(img.shape, np.uint8)

    for y in range(img.shape[0]):
        for x in range(img.shape[1]):
            ny = y + sy
            nx = x + sx

            if (img[y][x] != 0 and 0 < ny < img.shape[0] and
                0 < nx < img.shape[1]):
                res[ny][nx] = img[y][x]

    return res


def remove_boundaries(img):
    # remove white pixels on edges
    sz = img.shape[0]

    for i in range(sz):
        img, _ = flood_fill(img, i, 0, 0, 255)
        img, _ = flood_fill(img, 0, i, 0, 255)
        img, _ = flood_fill(img, sz-i-1, sz-1, 0, 255)
        img, _ = flood_fill(img, sz-1, sz-i-1, 0, 255)

    return img


def extract_grid(img_path):
    # extract and transform suduko grid from image
    img = cv2.imread(img_path)
    if img is None:
        return None

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (11, 11), 0)

    # adaptive threshold
    thresh = cv2.adaptiveThreshold(
        blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 5, 2
    )

    kern = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], np.uint8)
    erode = cv2.erode(thresh, kern, iterations=1)

    # find contours
    cnts, _ = cv2.findContours(erode, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)

    if not cnts:
        return None

    # find biggest contour (suduko grid)
    maxarea = cv2.contourArea(cnts[0], True)
    maxidx = 0

    for i in range(1, len(cnts)):
        area = cv2.contourArea(cnts[i], True)
        if area > maxarea:
            maxarea = area
            maxidx = i

    mask = np.zeros(gray.shape, np.uint8)
    cv2.drawContours(mask, cnts, maxidx, 255, -1)
    pts = np.nonzero(mask)

    X = pts[1]
    Y = pts[0]

    sums = X + Y
    diffs = X - Y

    # find 4 corners
    br = np.argmax(sums)
    tl = np.argmin(sums)
    tr = np.argmax(diffs)
    bl = np.argmin(diffs)

    # calc suduko size
    ssz = int((
        X[tr] - X[tl] + X[br] - X[bl] +
        Y[br] - Y[tr] + Y[bl] - Y[tl] - 40
    ) / 2)

    csz = int(ssz / 9)
    ssz = 9 * csz

    # source and dest points for perspective transform
    src = np.float32([
        [X[tl]+5, Y[tl]+5],
        [X[tr]-5, Y[tr]+5],
        [X[br]-5, Y[br]-5],
        [X[bl]+5, Y[bl]-5]
    ])

    dst = np.float32([
        [0, 0],
        [ssz, 0],
        [ssz, ssz],
        [0, ssz]
    ])

    # do perspective transform
    M = cv2.getPerspectiveTransform(src, dst)
    warp = cv2.warpPerspective(gray, M, (ssz, ssz))

    # equalize and threshold
    eq = cv2.equalizeHist(warp)
    tval = np.sum(eq) / (eq.size * 4)

    _, final = cv2.threshold(eq, tval, 255, cv2.THRESH_BINARY_INV)
    final = cv2.resize(final, (720, 720))

    return final


def process_cell(cimg, tsz=(28, 28)):
    # process single suduko cell to extract digit
    eq = cv2.equalizeHist(cimg)
    rsz = cv2.resize(eq, tsz)

    maxarea = 0
    cy = 0
    cx = 0

    # find largest white component (the digit)
    for y in range(rsz.shape[0]):
        for x in range(rsz.shape[1]):
            if rsz[y][x] == 255:
                rsz, pcnt = flood_fill(rsz, y, x, 17, 255)
                if pcnt > maxarea:
                    maxarea = pcnt
                    cy = y
                    cx = x

    # restore main component
    rsz, _ = flood_fill(rsz, cy, cx, 255, 17)

    # remove noise
    for y in range(rsz.shape[0]):
        for x in range(rsz.shape[1]):
            if rsz[y][x] == 17:
                rsz, _ = flood_fill(rsz, y, x, 0, 17)

    # threshold and center digit
    _, bin = cv2.threshold(rsz, 200, 255, cv2.THRESH_BINARY)
    nz = np.nonzero(bin)

    if len(nz[0]) == 0:
        return rsz

    Xc = nz[1]
    Yc = nz[0]

    # center of mass
    my = (np.min(Yc) + np.max(Yc)) / 2
    mx = (np.min(Xc) + np.max(Xc)) / 2

    # shift to center
    rows, cols = rsz.shape
    sy = int(rows/2 - my)
    sx = int(cols/2 - mx)

    return shift_image(rsz, sy, sx)
