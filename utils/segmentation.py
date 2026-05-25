"""
segmentation.py — segmentação dental e processamento de imagem
"""
from __future__ import annotations
import numpy as np
from PIL import Image


def _gray(img: Image.Image) -> np.ndarray:
    import cv2
    return cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2GRAY)


def segment_teeth(img: Image.Image) -> Image.Image:
    import cv2
    gray = _gray(img)
    h, w = gray.shape
    clahe   = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(16,16))
    enhanced = clahe.apply(gray)
    blurred  = cv2.GaussianBlur(enhanced, (5,5), 0)
    thresh   = cv2.adaptiveThreshold(blurred, 255,
                   cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 8)
    kernel   = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
    cleaned  = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)
    roi      = np.zeros_like(cleaned)
    roi[int(h*.25):int(h*.90), int(w*.05):int(w*.95)] = 255
    cleaned  = cv2.bitwise_and(cleaned, roi)
    kernel2  = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3))
    final    = cv2.dilate(cleaned, kernel2, iterations=1)
    orig     = np.array(img.convert("RGB"))
    overlay  = orig.copy()
    mask     = final == 255
    overlay[mask]  = (orig[mask]  * .5 + np.array([0,180,210]) * .5).astype(np.uint8)
    overlay[~mask] = (orig[~mask] * .35).astype(np.uint8)
    return Image.fromarray(overlay)


def enhance_contrast(img: Image.Image) -> Image.Image:
    import cv2
    gray   = _gray(img)
    clahe  = cv2.createCLAHE(clipLimit=4.0, tileGridSize=(8,8))
    result = clahe.apply(gray)
    return Image.fromarray(cv2.cvtColor(result, cv2.COLOR_GRAY2RGB))


def detect_edges(img: Image.Image) -> Image.Image:
    import cv2
    gray    = _gray(img)
    clahe   = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    enh     = clahe.apply(gray)
    blurred = cv2.GaussianBlur(enh, (3,3), 0)
    edges   = cv2.Canny(blurred, 30, 90)
    return Image.fromarray(cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB))
