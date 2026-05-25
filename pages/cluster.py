import streamlit as st
import numpy as np
from utils import similarity, clustering

def show():
    st.markdown('<div class="page-header">🔗 Análise de Cluster</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-sub">Agrupamento automático por similaridade entre radiografias AM e PM</div>', unsafe_allow_html=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])

    if not am or not pm:
        st.info("Carregue radiografias AM e PM para executar o cluster.")
        return

    # ── params ────────────────────────────────────────────────────────────────
    with st.expander("⚙️  Parâmetros do Algoritmo", expanded=True):
        col1, col2, col3 = st.columns(3)
        method     = col1.selectbox("Método", ["Hierárquico", "K-Means", "DBSCAN"])
        n_clusters = col2.slider("Nº de clusters", 2, min(10, len(am) + len(pm)), 3)
        metric     = col3.selectbox("Métrica", ["SSIM", "Correlação de Histograma", "Combinada"])
        run_btn    = st.button("▶  Executar Clustering")

    if not run_btn:
        st.caption("Configure os parâmetros e clique em **Executar Clustering**.")
        return

    # ── compute feature matrix ────────────────────────────────────────────────
    all_items = (
        [{"name": i["name"], "img": i["img"], "type": "AM"} for i in am] +
        [{"name": i["name"], "img": i["img"], "type": "PM"} for i in pm]
    )
    names = [x["name"] for x in all_items]
    types = [x["type"]  for x in all_items]

    with st.spinner("Computando matriz de similaridade..."):
        dist_matrix = clustering.build_distance_matrix(all_items, metric)
        labels_pred = clustering.run_clustering(dist_matrix, method, n_clusters)

    # ── results ───────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown('<div class="panel-title">📋 Grupos Identificados</div>', unsafe_allow_html=True)

    unique_labels = sorted(set(labels_pred))
    group_cols = st.columns(min(3, len(unique_labels)))

    for gi, lbl in enumerate(unique_labels):
        members = [names[i] for i in range(len(names)) if labels_pred[i] == lbl]
        mtypes  = [types[i] for i in range(len(names)) if labels_pred[i] == lbl]
        col     = group_cols[gi % len(group_cols)]
        with col:
            st.markdown(f"**Grupo {lbl + 1}** &nbsp; ({len(members)} radiografias)")
            for m, t in zip(members, mtypes):
                tag = "tag-am" if t == "AM" else "tag-pm"
                st.markdown(f'<span class="{tag}">{t}</span> <small>{m}</small>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

    # ── similarity heatmap ────────────────────────────────────────────────────
    with st.expander("🗺️  Mapa de Calor da Matriz de Similaridade"):
        import plotly.graph_objects as go
        sim_matrix = 1 - dist_matrix  # convert distance → similarity
        fig = go.Figure(data=go.Heatmap(
            z=sim_matrix,
            x=names, y=names,
            colorscale="Blues",
            zmin=0, zmax=1,
            text=np.round(sim_matrix, 2),
            texttemplate="%{text}",
            hovertemplate="AM/PM: %{y} × %{x}<br>Sim: %{z:.2f}<extra></extra>",
        ))
        fig.update_layout(
            paper_bgcolor="#0a1628",
            plot_bgcolor="#0a1628",
            font=dict(color="#e8f4f8", size=10),
            margin=dict(l=10, r=10, t=30, b=10),
            height=500,
        )
        st.plotly_chart(fig, use_container_width=True)

    # ── top matches table ─────────────────────────────────────────────────────
    with st.expander("🏆  Melhores Correspondências AM × PM"):
        matches = clustering.top_matches(all_items, dist_matrix, names, types)
        for rank, (am_n, pm_n, score) in enumerate(matches[:10], 1):
            pct    = int(score * 100)
            badge  = "match-high" if pct >= 70 else ("match-medium" if pct >= 40 else "match-low")
            st.markdown(
                f"**{rank}.** <span class='tag-am'>AM</span> `{am_n}` &nbsp;↔&nbsp; "
                f"<span class='tag-pm'>PM</span> `{pm_n}` &nbsp; "
                f"<span class='{badge}'>{pct}%</span>",
                unsafe_allow_html=True,
            )
