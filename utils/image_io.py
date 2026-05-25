"""
image_io.py — carrega JPG, PNG, BMP, TIFF e DICOM (.dcm)
Retorna sempre uma PIL Image RGB.
"""
from __future__ import annotations
import io
import numpy as np
from PIL import Image


def load_any(uploaded_file) -> Image.Image:
    name = uploaded_file.name.lower()
    data = uploaded_file.read()
    uploaded_file.seek(0)

    if name.endswith((".dcm", ".dicom")):
        return _load_dicom(data)

    return Image.open(io.BytesIO(data)).convert("RGB")


def _load_dicom(data: bytes) -> Image.Image:
    try:
        import pydicom
        from pydicom.filebase import DicomBytesIO
    except ImportError:
        raise ImportError("Instale pydicom:  pip install pydicom")

    ds  = pydicom.dcmread(DicomBytesIO(data))
    arr = ds.pixel_array.astype(np.float32)
    lo, hi = arr.min(), arr.max()
    if hi > lo:
        arr = (arr - lo) / (hi - lo) * 255.0
    arr = arr.astype(np.uint8)
    if arr.ndim == 3 and arr.shape[0] > 1 and arr.shape[2] not in (1, 3, 4):
        arr = arr[0]
    if arr.ndim == 2:
        return Image.fromarray(arr, mode="L").convert("RGB")
    return Image.fromarray(arr).convert("RGB")
