import streamlit as st
import numpy as np
from utils import image_io

ALLOWED = ["jpg", "jpeg", "png", "bmp", "tiff", "tif", "dcm", "dicom"]

def show():
    st.markdown('<div class="page-header">📂 Carregar Radiografias</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Suporte: JPG, PNG, BMP, TIFF, DICOM (.dcm)</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    # ── Ante-mortem ──────────────────────────────────────────────────────────
    with col1:
        st.markdown('<div class="panel"><div class="panel-title">🟦 Radiografias Ante-Mortem (AM)</div>', unsafe_allow_html=True)
        files_am = st.file_uploader(
            "Carregar AM",
            type=ALLOWED,
            accept_multiple_files=True,
            key="upload_am",
            label_visibility="collapsed",
        )
        if files_am:
            st.success(f"{len(files_am)} arquivo(s) carregado(s)")
            imgs_am = []
            for f in files_am:
                try:
                    img = image_io.load_any(f)
                    imgs_am.append({"name": f.name, "img": img})
                except Exception as e:
                    st.warning(f"Erro em {f.name}: {e}")
            st.session_state["imgs_am"] = imgs_am

            # preview grid
            cols = st.columns(min(3, len(imgs_am)))
            for i, item in enumerate(imgs_am[:6]):
                cols[i % 3].image(item["img"], caption=item["name"], use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Pós-mortem ───────────────────────────────────────────────────────────
    with col2:
        st.markdown('<div class="panel"><div class="panel-title">🟧 Radiografias Pós-Mortem (PM)</div>', unsafe_allow_html=True)
        files_pm = st.file_uploader(
            "Carregar PM",
            type=ALLOWED,
            accept_multiple_files=True,
            key="upload_pm",
            label_visibility="collapsed",
        )
        if files_pm:
            st.success(f"{len(files_pm)} arquivo(s) carregado(s)")
            imgs_pm = []
            for f in files_pm:
                try:
                    img = image_io.load_any(f)
                    imgs_pm.append({"name": f.name, "img": img})
                except Exception as e:
                    st.warning(f"Erro em {f.name}: {e}")
            st.session_state["imgs_pm"] = imgs_pm

            cols = st.columns(min(3, len(imgs_pm)))
            for i, item in enumerate(imgs_pm[:6]):
                cols[i % 3].image(item["img"], caption=item["name"], use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Summary ──────────────────────────────────────────────────────────────
    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])
    if am or pm:
        st.markdown("---")
        c1, c2, c3 = st.columns(3)
        c1.metric("AM carregadas", len(am))
        c2.metric("PM carregadas", len(pm))
        c3.metric("Total", len(am) + len(pm))

        if st.button("▶  Prosseguir para Visualização"):
            st.info("Use o menu lateral para navegar.")
