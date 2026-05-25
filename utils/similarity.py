"""
similarity.py — métricas de similaridade entre radiografias
"""
from __future__ import annotations
import numpy as np
from PIL import Image


def _prepare(img: Image.Image, size=(256, 128)) -> np.ndarray:
    return np.array(img.convert("L").resize(size)).astype(np.float32) / 255.0


def compute_ssim(a: np.ndarray, b: np.ndarray) -> float:
    from skimage.metrics import structural_similarity as ssim
    score, _ = ssim(a, b, full=True, data_range=1.0)
    return float(score)


def compute_hist_corr(img_a: Image.Image, img_b: Image.Image) -> float:
    import cv2
    ga = np.array(img_a.convert("L"))
    gb = np.array(img_b.convert("L"))
    ha = cv2.calcHist([ga],[0],None,[256],[0,256])
    hb = cv2.calcHist([gb],[0],None,[256],[0,256])
    cv2.normalize(ha, ha)
    cv2.normalize(hb, hb)
    return float(cv2.compareHist(ha, hb, cv2.HISTCMP_CORREL))


def compute_mse(a, b) -> float:
    return float(np.mean((a-b)**2))


def compute_psnr(a, b) -> float:
    mse = compute_mse(a,b)
    return 100.0 if mse == 0 else float(20*np.log10(1.0/np.sqrt(mse)))


def compute_all(img_a: Image.Image, img_b: Image.Image) -> dict:
    pa, pb   = _prepare(img_a), _prepare(img_b)
    ssim_v   = compute_ssim(pa, pb)
    hist_v   = compute_hist_corr(img_a, img_b)
    mse_v    = compute_mse(pa, pb)
    psnr_v   = compute_psnr(pa, pb)
    hist_n   = (hist_v + 1) / 2.0
    psnr_n   = min(psnr_v / 40.0, 1.0)
    mse_pen  = max(0.0, 1.0 - mse_v * 10)
    overall  = ssim_v*.40 + hist_n*.30 + psnr_n*.20 + mse_pen*.10
    return {"ssim": ssim_v, "hist": hist_v, "mse": mse_v, "psnr": psnr_v,
            "overall": float(np.clip(overall,0,1))}


def difference_map(img_a: Image.Image, img_b: Image.Image) -> Image.Image:
    import cv2
    size = (512, 256)
    ga   = np.array(img_a.convert("L").resize(size)).astype(np.float32)
    gb   = np.array(img_b.convert("L").resize(size)).astype(np.float32)
    diff = np.abs(ga - gb)
    if diff.max() > 0:
        diff = (diff / diff.max() * 255).astype(np.uint8)
    else:
        diff = diff.astype(np.uint8)
    heat = cv2.applyColorMap(diff, cv2.COLORMAP_JET)
    return Image.fromarray(cv2.cvtColor(heat, cv2.COLOR_BGR2RGB))
