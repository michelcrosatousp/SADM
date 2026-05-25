import streamlit as st
import numpy as np
from utils import similarity, segmentation

def show():
    st.markdown('<div class="page-header">⚖️ Comparar Radiografias</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Comparação direta entre radiografias Ante-Mortem e Pós-Mortem</div>', unsafe_allow_html=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])

    if not am or not pm:
        st.info("Carregue ao menos uma radiografia AM e uma PM para comparar.")
        return

    # ── selectors ─────────────────────────────────────────────────────────────
    col1, col2 = st.columns(2)
    with col1:
        am_names = [i["name"] for i in am]
        sel_am   = st.selectbox("Radiografia Ante-Mortem", am_names, key="cmp_am")
        img_am   = am[am_names.index(sel_am)]["img"]

    with col2:
        pm_names = [i["name"] for i in pm]
        sel_pm   = st.selectbox("Radiografia Pós-Mortem",  pm_names, key="cmp_pm")
        img_pm   = pm[pm_names.index(sel_pm)]["img"]

    # ── comparison mode ───────────────────────────────────────────────────────
    mode = st.radio(
        "Modo de visualização",
        ["Original", "Segmentação Dental", "Realce de Contraste", "Detecção de Bordas"],
        horizontal=True,
    )

    def apply_mode(img):
        if mode == "Segmentação Dental":    return segmentation.segment_teeth(img)
        if mode == "Realce de Contraste":  return segmentation.enhance_contrast(img)
        if mode == "Detecção de Bordas":   return segmentation.detect_edges(img)
        return img

    disp_am = apply_mode(img_am)
    disp_pm = apply_mode(img_pm)

    # ── side-by-side display ──────────────────────────────────────────────────
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<span class="tag-am">AM</span>', unsafe_allow_html=True)
        st.image(disp_am, caption=sel_am, use_container_width=True)
    with c2:
        st.markdown('<span class="tag-pm">PM</span>', unsafe_allow_html=True)
        st.image(disp_pm, caption=sel_pm, use_container_width=True)

    # ── similarity metrics ────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown('<div class="panel-title">📊 Métricas de Similaridade</div>', unsafe_allow_html=True)

    with st.spinner("Calculando similaridade..."):
        metrics = similarity.compute_all(img_am, img_pm)

    mcols = st.columns(4)
    labels = {
        "ssim":     ("SSIM",           "Índice de similaridade estrutural (0–1)"),
        "hist":     ("Correlação Hist","Correlação de histogramas (-1 a 1)"),
        "mse":      ("MSE",            "Erro quadrático médio (menor = melhor)"),
        "psnr":     ("PSNR (dB)",      "Relação sinal-ruído de pico"),
    }
    for i, (k, (name, tip)) in enumerate(labels.items()):
        v = metrics.get(k, 0)
        mcols[i].metric(name, f"{v:.4f}", help=tip)

    # ── overall score ─────────────────────────────────────────────────────────
    score = metrics.get("overall", 0)
    pct   = int(score * 100)
    badge = "match-high" if pct >= 70 else ("match-medium" if pct >= 40 else "match-low")
    label = "Alta compatibilidade" if pct >= 70 else ("Compatibilidade moderada" if pct >= 40 else "Baixa compatibilidade")

    st.markdown(f"""
    <div class="panel" style="text-align:center;margin-top:.5rem">
        <div class="panel-title">Índice Global de Compatibilidade</div>
        <div style="font-size:3rem;font-family:'Rajdhani',sans-serif" class="{badge}">{pct}%</div>
        <div style="color:#7a95a8;font-size:.9rem">{label}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── diff overlay ─────────────────────────────────────────────────────────
    with st.expander("🔬 Mapa de Diferenças"):
        diff_img = similarity.difference_map(img_am, img_pm)
        st.image(diff_img, caption="Regiões com maior diferença aparecem em vermelho", use_container_width=True)
