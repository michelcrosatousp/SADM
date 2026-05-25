import streamlit as st
import numpy as np
from utils import image_io, segmentation

def show():
    st.markdown('<div class="page-header">🔍 Visualizar Radiografias</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Visualização individual com segmentação da região dentária</div>', unsafe_allow_html=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])
    all_imgs = (
        [{"label": f"AM – {i['name']}", "img": i["img"], "type": "AM"} for i in am] +
        [{"label": f"PM – {i['name']}", "img": i["img"], "type": "PM"} for i in pm]
    )

    if not all_imgs:
        st.info("Nenhuma radiografia carregada. Vá para **Carregar Radiografias** primeiro.")
        return

    # ── selector ─────────────────────────────────────────────────────────────
    labels = [x["label"] for x in all_imgs]
    sel    = st.selectbox("Selecionar radiografia", labels)
    item   = all_imgs[labels.index(sel)]
    img    = item["img"]

    tag_class = "tag-am" if item["type"] == "AM" else "tag-pm"
    st.markdown(f'<span class="{tag_class}">{item["type"]}</span> &nbsp; <small style="color:#7a95a8">{sel}</small>',
                unsafe_allow_html=True)

    # ── display options ───────────────────────────────────────────────────────
    col1, col2 = st.columns([3, 1])

    with col2:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="panel-title">Opções</div>', unsafe_allow_html=True)
        show_orig   = st.checkbox("Original",        value=True)
        show_gray   = st.checkbox("Escala de Cinza",  value=False)
        show_seg    = st.checkbox("Segmentação Dental", value=False)
        show_enh    = st.checkbox("Realce de Contraste", value=False)
        show_edges  = st.checkbox("Detecção de Bordas",  value=False)
        st.markdown("---")
        zoom = st.slider("Zoom (%)", 50, 200, 100, step=10)
        st.markdown('</div>', unsafe_allow_html=True)

    with col1:
        import cv2
        display_imgs = []

        if show_orig:
            display_imgs.append(("Original", img))
        if show_gray:
            gray = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2GRAY) if len(np.array(img).shape) == 3 else np.array(img)
            display_imgs.append(("Escala de Cinza", gray))
        if show_seg:
            seg_img = segmentation.segment_teeth(img)
            display_imgs.append(("Segmentação Dental", seg_img))
        if show_enh:
            enh = segmentation.enhance_contrast(img)
            display_imgs.append(("Contraste Realçado", enh))
        if show_edges:
            edges = segmentation.detect_edges(img)
            display_imgs.append(("Bordas Detectadas", edges))

        if not display_imgs:
            display_imgs.append(("Original", img))

        view_cols = st.columns(len(display_imgs))
        for i, (title, dimg) in enumerate(display_imgs):
            view_cols[i].markdown(f"**{title}**")
            view_cols[i].image(dimg, use_container_width=True)

    # ── image info ────────────────────────────────────────────────────────────
    arr = np.array(img)
    with st.expander("ℹ️  Informações da imagem"):
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Largura (px)",  arr.shape[1])
        c2.metric("Altura (px)",   arr.shape[0])
        c3.metric("Canais",        arr.shape[2] if arr.ndim == 3 else 1)
        c4.metric("Tipo",          str(arr.dtype))
