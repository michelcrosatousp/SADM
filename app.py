import streamlit as st
import os
from datetime import datetime

# Diretório onde o app.py está — garante que users.txt é encontrado
_HERE = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="SADM 1.1 - Sistema de Apoio para Desastres em Massa",
    page_icon="🦷",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════════════════════
#  CSS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;600;700&family=Source+Sans+3:ital,wght@0,300;0,400;0,600;1,300&display=swap');

:root {
    --navy:   #0a1628;
    --blue:   #0d3b6e;
    --cyan:   #00b4d8;
    --accent: #90e0ef;
    --white:  #ffffff;
    --gray:   #ffffff;
}

html, body, [class*="css"] {
    font-family: 'Source Sans 3', sans-serif;
    color: #ffffff;
}
.stApp { background: var(--navy) !important; }
#MainMenu, footer, header { visibility: hidden; }

/* Esconde a sidebar completamente sempre */
section[data-testid="stSidebar"] { display: none !important; }

/* ── LOGIN ── */
.lbox {
    background: linear-gradient(160deg, #0e2448 0%, #081320 100%);
    border: 1px solid #1e4070;
    border-radius: 20px;
    padding: 2.2rem 2.6rem 1.8rem;
    box-shadow: 0 32px 80px rgba(0,0,0,.6), 0 0 0 1px #00b4d815;
    margin: 0 auto;
}
.licon  { font-size:3rem; text-align:center; margin-bottom:.3rem; }
.ltitle {
    font-family:'Rajdhani',sans-serif; font-size:2.6rem; font-weight:700;
    letter-spacing:5px; color:var(--cyan); text-align:center;
    text-transform:uppercase; margin:0 0 .1rem;
}
.lsub1 { font-size:.95rem; color:var(--white); text-align:center; font-weight:600; margin:.1rem 0; }
.lsub2 { font-size:.8rem; color:var(--accent); text-align:center; font-style:italic; margin:.1rem 0 .4rem; }
.lsub3 { font-size:.78rem; color:#ffffff; text-align:center; margin:.1rem 0 1rem; letter-spacing:.3px; }
.lsep  { border:none; border-top:1px solid #1e4070; margin:.9rem 0; }
.lmeta { font-size:.76rem; color:var(--gray); text-align:center; line-height:2; }
.lmeta b { color:var(--white); }

/* ── NAV BAR (top) ── */
.navbar {
    display:flex; align-items:center; justify-content:space-between;
    background:#071020; border-bottom:1px solid #1a3a5c;
    padding:.55rem 1.8rem; margin-bottom:1.4rem;
    border-radius:0 0 12px 12px;
}
.nav-brand {
    font-family:'Rajdhani',sans-serif; font-size:1.15rem;
    font-weight:700; letter-spacing:3px; color:var(--cyan);
    text-transform:uppercase;
}
.nav-user { font-size:.78rem; color:var(--gray); }
.nav-imgs { font-size:.78rem; }

/* ── INPUTS ── */
.stTextInput label { color:#ffffff !important; font-size:.85rem; }

/* Forçar TODOS os textos cinza do Streamlit para branco */
p, span, label, div, small, caption,
.stCaption, .stMarkdown p,
[data-testid="stCaption"],
[data-testid="stMarkdownContainer"] p,
.stRadio label, .stCheckbox label,
.stSelectbox label, .stSlider label,
.stMetric label, .stMetric [data-testid="stMetricLabel"],
.stExpander summary p,
.element-container p { color: #ffffff !important; }

.stTextInput > div > div > input {
    background:#091b35 !important;
    border:1px solid #1e4070 !important;
    color:#ffffff !important;
    border-radius:8px !important;
    padding:.55rem .8rem !important;
}
/* Placeholder visível em cinza médio */
.stTextInput > div > div > input::placeholder {
    color:#8aa8c8 !important;
    opacity: 1 !important;
}
.stTextInput > div > div > input:focus {
    border-color:var(--cyan) !important;
    box-shadow:0 0 0 3px #00b4d825 !important;
}
/* Esconder o botão "Press Enter to submit" dentro do campo */
.stTextInput > div > div > div[data-testid="InputInstructions"],
[data-testid="InputInstructions"],
[data-testid="InputInstructions"] *,
.stTextInput [aria-label="Press Enter to submit"],
small[data-testid="InputInstructions"] { display: none !important; visibility: hidden !important; }
/* Esconder tooltip "Press Enter to submit form" no botão de submit */
.stFormSubmitButton > button::after,
.stFormSubmitButton > button::before,
.stFormSubmitButton [data-tooltip],
[data-testid="stFormSubmitButton"] + div,
button[kind="primaryFormSubmit"] ~ div { display: none !important; }
/* Forçar remoção do title/tooltip nativo */
.stFormSubmitButton > button { pointer-events: auto !important; }
.stFormSubmitButton > button:focus-visible::after { display: none !important; }
/* Garantir que o campo de senha não fique comprimido */
.stTextInput > div > div {
    position: relative !important;
}
/* Ícone do olho (mostrar senha) — reposicionar */
.stTextInput > div > div > button {
    background: transparent !important;
    border: none !important;
    color: #00b4d8 !important;
    position: absolute !important;
    right: 0.5rem !important;
}

/* ── SELECTBOX — fundo escuro + texto branco ── */
[data-baseweb="select"] > div {
    background:#0c1f3d !important;
    border:1px solid #1e4070 !important;
    border-radius:8px !important;
    color:#ffffff !important;
}
[data-baseweb="select"] * { color:#ffffff !important; }
[data-baseweb="select"] svg { fill:#00b4d8 !important; }
/* lista dropdown */
[data-baseweb="popover"],
[data-baseweb="popover"] ul,
[data-baseweb="menu"] {
    background:#0c1f3d !important;
    border:1px solid #1e4070 !important;
}
[data-baseweb="popover"] li,
[data-baseweb="menu"] li,
[role="option"] {
    background:#0c1f3d !important;
    color:#ffffff !important;
}
[data-baseweb="popover"] li:hover,
[data-baseweb="menu"] li:hover,
[role="option"]:hover {
    background:#0d3b6e !important;
}

/* ── SLIDER — trilho ciano ── */
[data-testid="stSlider"] * { color:#ffffff !important; }
[data-testid="stSlider"] [data-baseweb="slider"] div:nth-child(3) {
    background:#00b4d8 !important;
}
[role="slider"] {
    background:#00b4d8 !important;
    border-color:#00b4d8 !important;
}

/* ── RADIO ── */
.stRadio label span { color:#ffffff !important; }
[data-testid="stRadio"] span { color:#ffffff !important; }

/* ── CHECKBOX ── */
.stCheckbox label span { color:#ffffff !important; }

/* ── BUTTON — garantir texto branco ── */
.stButton > button,
.stButton > button:focus,
.stButton > button:active {
    background:linear-gradient(135deg,#0d3b6e 0%,#0096c7 100%) !important;
    color:#ffffff !important;
    border:none !important; border-radius:9px !important;
    font-family:'Rajdhani',sans-serif !important; font-size:1rem !important;
    font-weight:700 !important; letter-spacing:2px !important;
    text-transform:uppercase !important;
    padding:.65rem 1.5rem !important; width:100% !important;
    transition:all .2s !important; box-shadow:0 4px 18px #00b4d840 !important;
    margin-top:.3rem !important;
}
.stButton > button:hover {
    transform:translateY(-2px) !important;
    box-shadow:0 8px 28px #00b4d870 !important;
    background:linear-gradient(135deg,#1a4f8a 0%,#48cae4 100%) !important;
    color:#ffffff !important;
}
/* botão do formulário de login */
.stFormSubmitButton > button,
.stFormSubmitButton > button:focus,
.stFormSubmitButton > button:active {
    background:linear-gradient(135deg,#0d3b6e 0%,#0096c7 100%) !important;
    color:#ffffff !important;
    border:none !important; border-radius:9px !important;
    font-family:'Rajdhani',sans-serif !important; font-size:1rem !important;
    font-weight:700 !important; letter-spacing:2px !important;
    text-transform:uppercase !important;
    padding:.65rem 1.5rem !important; width:100% !important;
    box-shadow:0 4px 18px #00b4d840 !important;
}
.stFormSubmitButton > button:hover {
    background:linear-gradient(135deg,#1a4f8a 0%,#48cae4 100%) !important;
    color:#ffffff !important;
}
/* botão de download */
.stDownloadButton > button {
    background:linear-gradient(135deg,#0d3b6e 0%,#0096c7 100%) !important;
    color:#ffffff !important;
    border:none !important; border-radius:9px !important;
    font-weight:700 !important; width:100% !important;
}
.stDownloadButton > button:hover {
    background:linear-gradient(135deg,#1a4f8a 0%,#48cae4 100%) !important;
    color:#ffffff !important;
}

/* ── METRICS ── */
[data-testid="stMetricValue"] { color:#ffffff !important; }
[data-testid="stMetricLabel"] { color:#ffffff !important; }

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
    background:#071020; border-radius:10px; padding:4px;
    gap:4px; border:1px solid #1a3a5c;
}
.stTabs [data-baseweb="tab"] {
    font-family:'Rajdhani',sans-serif; font-weight:600;
    letter-spacing:1px; font-size:.9rem; color:var(--gray);
    border-radius:7px; padding:.4rem 1.2rem;
    background:transparent; border:none;
}
.stTabs [aria-selected="true"] {
    background:linear-gradient(135deg,#0d3b6e,#0096c7) !important;
    color:#fff !important;
}
.stTabs [data-baseweb="tab-panel"] { padding-top:1.2rem; }

/* ── PAGE HEADER ── */
.pg-header {
    font-family:'Rajdhani',sans-serif; font-size:1.5rem;
    font-weight:700; letter-spacing:2.5px; color:var(--cyan);
    text-transform:uppercase; border-bottom:1px solid #1a3a5c;
    padding-bottom:.4rem; margin-bottom:.4rem;
}
.pg-sub { font-size:.84rem; color:var(--gray); margin-bottom:1.2rem; }

/* ── PANEL ── */
.panel {
    background:#0c1f3d; border:1px solid #1a3a5c;
    border-radius:12px; padding:1.1rem 1.4rem; margin-bottom:1rem;
}
.panel-title {
    font-family:'Rajdhani',sans-serif; font-size:.88rem;
    font-weight:700; letter-spacing:1.5px; color:var(--accent);
    text-transform:uppercase; margin-bottom:.6rem;
}

/* ── CHIPS ── */
.tag-am { background:#0d3b6e; color:#90e0ef; border-radius:5px; padding:2px 9px; font-size:.73rem; font-weight:700; }
.tag-pm { background:#3d1c1c; color:#f4a261; border-radius:5px; padding:2px 9px; font-size:.73rem; font-weight:700; }

/* ── MATCH ── */
.match-high   { color:#2ec4b6; font-weight:800; }
.match-medium { color:#f4a261; font-weight:800; }
.match-low    { color:#e63946; font-weight:800; }

.stAlert { border-radius:10px !important; }

/* ── FILE UPLOADER ── */
[data-testid="stFileUploader"] {
    background: #0c1f3d !important;
    border: 2px dashed #00b4d8 !important;
    border-radius: 12px !important;
}
[data-testid="stFileUploader"] * {
    color: #ffffff !important;
}
[data-testid="stFileUploader"] svg {
    fill: #00b4d8 !important;
    stroke: #00b4d8 !important;
}
[data-testid="stFileUploaderDropzone"] {
    background: #0c1f3d !important;
    border: 2px dashed #00b4d8 !important;
    border-radius: 12px !important;
}
[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] p,
[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] div {
    color: #ffffff !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] span { color: #ffffff !important; }
[data-testid="stFileUploaderDropzoneInstructions"] small { color: #90e0ef !important; }
/* botão Browse files */
[data-testid="stFileUploaderDropzone"] button {
    background: linear-gradient(135deg,#0d3b6e,#0096c7) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 7px !important;
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  CARREGAR CREDENCIAIS DO ARQUIVO users.txt
# ══════════════════════════════════════════════════════════════════════════════
def load_users() -> dict:
    """Carrega usuários do arquivo users.txt (mesmo diretório do app.py)."""
    path = os.path.join(_HERE, "users.txt")
    users = {}
    if not os.path.exists(path):
        return users
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(":", 1)
            if len(parts) == 2:
                users[parts[0].strip()] = parts[1].strip()
    return users

USERS = load_users()

# ══════════════════════════════════════════════════════════════════════════════
#  SESSION STATE
# ══════════════════════════════════════════════════════════════════════════════
for k, v in [("logged_in", False), ("username", ""), ("imgs_am", []), ("imgs_pm", [])]:
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════════════════════════════════════════
#  LOGIN PAGE
# ══════════════════════════════════════════════════════════════════════════════
def show_login():
    st.markdown("<div style='height:2vh'></div>", unsafe_allow_html=True)

    # ── cabeçalho sempre visível ──────────────────────────────────────────────
    _, mid, _ = st.columns([1, 1.5, 1])
    with mid:
        st.markdown("""
        <div class="lbox">
          <div class="licon">🦷</div>
          <div class="ltitle">SADM 1.1</div>
          <div class="lsub1">Sistema de Apoio para Desastres em Massa</div>
          <div class="lsub2">Utilizando Radiografias Panorâmicas</div>
          <div class="lsub3">Baseado em estudos acadêmicos — consulte a aba <b>📚 Sobre</b></div>
          <hr class="lsep">
          <div class="lmeta">
            <b>Responsável</b><br>Prof. Dr. Edgard Michel Crosato
            <br><br>
            <b>Autores</b><br>Ortiz AG. &nbsp;·&nbsp; Biazevic MGH. &nbsp;·&nbsp; Michel Crosato E.
          </div>
          <hr class="lsep">
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:.6rem'></div>", unsafe_allow_html=True)

    # ── abas: Acesso | Sobre ──────────────────────────────────────────────────
    _, mid2, _ = st.columns([1, 1.5, 1])
    with mid2:
        tab_login, tab_sobre = st.tabs(["🔐  Acesso ao Sistema", "📚  Sobre"])

        # ── ABA LOGIN ─────────────────────────────────────────────────────────
        with tab_login:
            st.markdown("<div style='height:.4rem'></div>", unsafe_allow_html=True)
            with st.form("login_form"):
                user = st.text_input("Usuário", placeholder="Digite seu usuário")
                pw   = st.text_input("Senha",   placeholder="Digite sua senha", type="password")
                submitted = st.form_submit_button("Entrar no Sistema")
            st.caption("💡 Pressione Enter ou clique no botão para entrar")

            # Remove tooltip "Press Enter to submit form" via JS
            st.markdown("""
            <script>
            (function removeTitles() {
                const clean = () => {
                    document.querySelectorAll('button').forEach(b => {
                        if (b.title && b.title.toLowerCase().includes('enter')) {
                            b.removeAttribute('title');
                            b.removeAttribute('aria-label');
                        }
                    });
                };
                clean();
                new MutationObserver(clean).observe(document.body, {childList:true, subtree:true});
            })();
            </script>
            """, unsafe_allow_html=True)

            if submitted:
                if not USERS:
                    users_path = os.path.join(_HERE, "users.txt")
                    st.error(f"Arquivo users.txt não encontrado em: {users_path}")
                elif user.strip() == "":
                    st.warning("Digite o usuário.")
                elif USERS.get(user.strip()) == pw:
                    st.session_state.logged_in = True
                    st.session_state.username  = user.strip()
                    st.rerun()
                else:
                    st.error("Usuário ou senha incorretos.")

        # ── ABA SOBRE ─────────────────────────────────────────────────────────
        with tab_sobre:
            st.markdown("""
<style>
.ref-card {
    background: #0c1f3d;
    border-left: 3px solid #00b4d8;
    border-radius: 0 10px 10px 0;
    padding: .75rem 1rem;
    margin-bottom: .7rem;
    font-size: .82rem;
    line-height: 1.65;
    color: #ffffff;
}
.ref-year {
    font-family: 'Rajdhani', sans-serif;
    font-size: .75rem; font-weight: 700;
    letter-spacing: 1.5px;
    color: #00b4d8;
    text-transform: uppercase;
    margin-bottom: .25rem;
}
.ref-tipo {
    display: inline-block;
    background: #0d3b6e; color: #90e0ef;
    border-radius: 4px; padding: 1px 7px;
    font-size: .68rem; font-weight: 700;
    margin-right: .4rem; vertical-align: middle;
}
.sobre-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem; font-weight: 700;
    letter-spacing: 2px; color: #00b4d8;
    text-transform: uppercase;
    margin: 1rem 0 .6rem;
}
</style>

<div class="sobre-title">📖 Publicações</div>

<div class="ref-card">
  <div class="ref-year">2018</div>
  <span class="ref-tipo">Dissertação</span>
  <b>Ortiz AG.</b> Identificação humana e estimativa do sexo a partir de pontos anatômicos em radiografias panorâmicas utilizando técnicas de machine learning.
  São Paulo: Universidade de São Paulo; 2018.
</div>

<div class="ref-card">
  <div class="ref-year">2020</div>
  <span class="ref-tipo">Artigo</span>
  <b>Ortiz AG, Costa C, Silva RHA, Biazevic MGH, Michel-Crosato E.</b>
  Sex estimation: anatomical references on panoramic radiographs using machine learning.
  <i>Forensic Imaging.</i> 2020;20:200356.
</div>

<div class="ref-card">
  <div class="ref-year">2021</div>
  <span class="ref-tipo">Artigo</span>
  <b>Ortiz AG, Soares GH, Rosa GC da, Biazevic MGH, Michel-Crosato E.</b>
  A pilot study of an automated personal identification process: applying machine learning to panoramic radiographs.
  <i>Imaging Sci Dent.</i> 2021;51(2):187-193.
</div>

<div class="ref-card">
  <div class="ref-year">2022</div>
  <span class="ref-tipo">Tese</span>
  <b>Ortiz AG.</b> Automação da determinação do sexo a partir de pontos anatômicos em radiografias panorâmicas.
  São Paulo: Universidade de São Paulo; 2022.
</div>

<div class="ref-card">
  <div class="ref-year">2023</div>
  <span class="ref-tipo">Artigo</span>
  <b>Crosato EM, Ortiz AG, Biazevic MGH.</b>
  Reliability of measurements taken from panoramic radiographs for automated sex determination.
  <i>Rev Bras Odontol Leg RBOL.</i> 2023:57-64.
</div>

<div class="ref-card">
  <div class="ref-year">2024</div>
  <span class="ref-tipo">Artigo</span>
  <b>Crosato EM, Ortiz AG, Pereira CFS, Faria CA, Azevedo CL, Biazevic MGH.</b>
  Processo automatizado para auxiliar na identificação comparativa utilizando radiografias panorâmicas em odontologia.
  <i>Braz J Implant Health Sci.</i> 2024 Feb 15.
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  MAIN APP  —  navegação por abas (sem sidebar)
# ══════════════════════════════════════════════════════════════════════════════
def show_app():
    n_am = len(st.session_state.get("imgs_am", []))
    n_pm = len(st.session_state.get("imgs_pm", []))

    # ── Top nav bar ──────────────────────────────────────────────────────────
    c_brand, c_imgs, c_sair = st.columns([3, 3, 1])
    with c_brand:
        st.markdown(
            f'<div class="navbar">'
            f'<span class="nav-brand">🦷 SADM 1.1</span>'
            f'<span class="nav-user">Usuário: <b>{st.session_state.username}</b></span>'
            f'</div>',
            unsafe_allow_html=True,
        )
    with c_imgs:
        if n_am or n_pm:
            st.markdown(
                f'<div style="padding:.6rem 0;font-size:.82rem">'
                f'<span class="tag-am">AM {n_am}</span> &nbsp;'
                f'<span class="tag-pm">PM {n_pm}</span> &nbsp; imagens na memória'
                f'</div>',
                unsafe_allow_html=True,
            )
    with c_sair:
        if st.button("🚪 Sair"):
            for k in ["logged_in","username","imgs_am","imgs_pm"]:
                st.session_state[k] = False if k=="logged_in" else ([] if k in ["imgs_am","imgs_pm"] else "")
            st.rerun()

    # ── Tabs ─────────────────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4 = st.tabs([
        "📂  Carregar Radiografias",
        "🔍  Visualizar",
        "⚖️  Comparar",
        "🔗  Cluster",
    ])

    with tab1: _page_upload()
    with tab2: _page_viewer()
    with tab3: _page_comparar()
    with tab4: _page_cluster()


# ══════════════════════════════════════════════════════════════════════════════
#  TAB: CARREGAR
# ══════════════════════════════════════════════════════════════════════════════
def _page_upload():
    st.markdown('<div class="pg-header">📂 Carregar Radiografias</div>', unsafe_allow_html=True)
    st.markdown('<div class="pg-sub">Formatos suportados: JPG · PNG · BMP · TIFF · DICOM (.dcm)</div>', unsafe_allow_html=True)

    ALLOWED = ["jpg","jpeg","png","bmp","tiff","tif","dcm","dicom"]

    def load_files(files):
        from utils.image_io import load_any
        out = []
        for f in files:
            try:
                out.append({"name": f.name, "img": load_any(f)})
            except Exception as e:
                st.warning(f"Erro em {f.name}: {e}")
        return out

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🟦 Ante-Mortem (AM)")
        files_am = st.file_uploader("Upload AM", type=ALLOWED,
                                    accept_multiple_files=True, key="up_am",
                                    label_visibility="collapsed")
        if files_am:
            imgs = load_files(files_am)
            st.session_state["imgs_am"] = imgs
            st.success(f"✅ {len(imgs)} imagem(ns) AM carregada(s)")
            gcols = st.columns(min(3, len(imgs)))
            for i, item in enumerate(imgs[:6]):
                gcols[i%3].image(item["img"], caption=item["name"][:22], use_container_width=True)

    with col2:
        st.markdown("#### 🟧 Pós-Mortem (PM)")
        files_pm = st.file_uploader("Upload PM", type=ALLOWED,
                                    accept_multiple_files=True, key="up_pm",
                                    label_visibility="collapsed")
        if files_pm:
            imgs = load_files(files_pm)
            st.session_state["imgs_pm"] = imgs
            st.success(f"✅ {len(imgs)} imagem(ns) PM carregada(s)")
            gcols = st.columns(min(3, len(imgs)))
            for i, item in enumerate(imgs[:6]):
                gcols[i%3].image(item["img"], caption=item["name"][:22], use_container_width=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])
    if am or pm:
        st.markdown("---")
        c1, c2, c3 = st.columns(3)
        c1.metric("AM carregadas", len(am))
        c2.metric("PM carregadas", len(pm))
        c3.metric("Total",         len(am)+len(pm))
        if am and pm:
            st.info("✅ Imagens prontas — clique nas outras abas para Visualizar, Comparar ou Cluster.")


# ══════════════════════════════════════════════════════════════════════════════
#  TAB: VISUALIZAR
# ══════════════════════════════════════════════════════════════════════════════
def _page_viewer():
    st.markdown('<div class="pg-header">🔍 Visualizar Radiografias</div>', unsafe_allow_html=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])
    all_imgs = (
        [{"label": f"[AM] {i['name']}", "img": i["img"], "type": "AM"} for i in am] +
        [{"label": f"[PM] {i['name']}", "img": i["img"], "type": "PM"} for i in pm]
    )
    if not all_imgs:
        st.warning("Nenhuma radiografia carregada. Vá para a aba **📂 Carregar Radiografias** primeiro.")
        return

    import numpy as np
    import cv2
    from utils.segmentation import segment_teeth, enhance_contrast, detect_edges

    labels = [x["label"] for x in all_imgs]
    sel    = st.selectbox("Selecionar radiografia", labels)
    item   = all_imgs[labels.index(sel)]
    img    = item["img"]

    col_opt, col_view = st.columns([1, 3])
    with col_opt:
        st.markdown("**Processamento**")
        show_orig  = st.checkbox("Original",             value=True,  key="v_orig")
        show_gray  = st.checkbox("Escala de Cinza",      value=False, key="v_gray")
        show_seg   = st.checkbox("Segmentação Dental",   value=False, key="v_seg")
        show_enh   = st.checkbox("Realce de Contraste",  value=False, key="v_enh")
        show_edges = st.checkbox("Detecção de Bordas",   value=False, key="v_edg")
        st.markdown("---")
        arr = np.array(img)
        st.caption(f"**Tamanho:** {arr.shape[1]} × {arr.shape[0]} px")

    with col_view:
        views = []
        if show_orig:  views.append(("Original",           img))
        if show_gray:
            g = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2GRAY)
            views.append(("Escala de Cinza", g))
        if show_seg:   views.append(("Segmentação Dental",  segment_teeth(img)))
        if show_enh:   views.append(("Contraste Realçado",  enhance_contrast(img)))
        if show_edges: views.append(("Bordas Canny",        detect_edges(img)))
        if not views:  views.append(("Original", img))

        vcols = st.columns(len(views))
        for i, (title, dimg) in enumerate(views):
            vcols[i].caption(title)
            vcols[i].image(dimg, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
#  TAB: COMPARAR
# ══════════════════════════════════════════════════════════════════════════════
def _page_comparar():
    st.markdown('<div class="pg-header">⚖️ Comparar Radiografias</div>', unsafe_allow_html=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])
    if not am:
        st.warning("Carregue imagens **AM** na aba 📂 Carregar primeiro."); return
    if not pm:
        st.warning("Carregue imagens **PM** na aba 📂 Carregar primeiro."); return

    from utils.segmentation import segment_teeth, enhance_contrast, detect_edges
    from utils.similarity   import compute_all, difference_map

    c1, c2 = st.columns(2)
    with c1:
        am_names = [i["name"] for i in am]
        sel_am   = st.selectbox("Radiografia Ante-Mortem", am_names, key="cmp_am")
        img_am   = am[am_names.index(sel_am)]["img"]
    with c2:
        pm_names = [i["name"] for i in pm]
        sel_pm   = st.selectbox("Radiografia Pós-Mortem",  pm_names, key="cmp_pm")
        img_pm   = pm[pm_names.index(sel_pm)]["img"]

    mode = st.radio(
        "Modo de visualização",
        ["Original","Segmentação Dental","Realce de Contraste","Detecção de Bordas"],
        horizontal=True, key="cmp_mode",
    )

    def apply(img):
        if mode == "Segmentação Dental":  return segment_teeth(img)
        if mode == "Realce de Contraste": return enhance_contrast(img)
        if mode == "Detecção de Bordas":  return detect_edges(img)
        return img

    ca, cb = st.columns(2)
    ca.markdown('<span class="tag-am">AM</span>', unsafe_allow_html=True)
    ca.image(apply(img_am), caption=sel_am, use_container_width=True)
    cb.markdown('<span class="tag-pm">PM</span>', unsafe_allow_html=True)
    cb.image(apply(img_pm), caption=sel_pm, use_container_width=True)

    st.markdown("---")
    if st.button("🔬 Calcular Similaridade", key="btn_sim"):
        with st.spinner("Calculando métricas..."):
            m = compute_all(img_am, img_pm)

        c1,c2,c3,c4 = st.columns(4)
        c1.metric("SSIM",         f"{m['ssim']:.4f}",  help="Índice de similaridade estrutural (0–1)")
        c2.metric("Hist. Correl", f"{m['hist']:.4f}",  help="Correlação de histogramas")
        c3.metric("MSE",          f"{m['mse']:.5f}",   help="Erro quadrático médio")
        c4.metric("PSNR (dB)",    f"{m['psnr']:.2f}",  help="Relação sinal-ruído de pico")

        pct   = int(m["overall"]*100)
        badge = "match-high" if pct>=70 else ("match-medium" if pct>=40 else "match-low")
        lbl   = "Alta compatibilidade ✅" if pct>=70 else ("Moderada ⚠️" if pct>=40 else "Baixa ❌")
        st.markdown(f"""
        <div class="panel" style="text-align:center;margin-top:.8rem">
          <div class="panel-title">Índice Global de Compatibilidade</div>
          <div style="font-size:3.2rem;font-family:'Rajdhani',sans-serif" class="{badge}">{pct}%</div>
          <div style="color:#ffffff;font-size:.9rem">{lbl}</div>
        </div>""", unsafe_allow_html=True)

        with st.expander("🗺️ Mapa de Diferenças"):
            st.image(difference_map(img_am, img_pm), use_container_width=True,
                     caption="Vermelho = maior diferença  |  Azul = menor diferença")


# ══════════════════════════════════════════════════════════════════════════════
#  TAB: CLUSTER
# ══════════════════════════════════════════════════════════════════════════════
def _page_cluster():
    st.markdown('<div class="pg-header">🔗 Análise de Cluster</div>', unsafe_allow_html=True)

    am = st.session_state.get("imgs_am", [])
    pm = st.session_state.get("imgs_pm", [])
    if not am or not pm:
        st.warning("Carregue imagens **AM e PM** na aba 📂 Carregar primeiro."); return

    from utils.clustering import build_distance_matrix, run_clustering, top_matches
    import numpy as np

    total = len(am) + len(pm)

    st.markdown("#### ⚙️ Parâmetros")
    c1, c2, c3 = st.columns(3)
    method     = c1.selectbox("Método de Clustering", ["Hierárquico","K-Means","DBSCAN"], key="cl_met")
    slider_max = max(3, min(8, total))   # nunca menor que 3
    slider_val = min(3, slider_max)       # valor padrão sempre <= max
    n_clusters = c2.slider("Número de Clusters", 2, slider_max, slider_val, key="cl_nc")
    metric     = c3.selectbox("Métrica de Similaridade",
                               ["Combinada","SSIM","Correlação de Histograma"], key="cl_metr")

    st.markdown("")
    if st.button("▶  Executar Clustering", key="btn_cluster"):
        all_items = (
            [{"name": i["name"], "img": i["img"], "type": "AM"} for i in am] +
            [{"name": i["name"], "img": i["img"], "type": "PM"} for i in pm]
        )
        names = [x["name"] for x in all_items]
        types = [x["type"]  for x in all_items]

        prog = st.progress(0, text="Calculando matriz de similaridade...")
        dist_matrix = build_distance_matrix(all_items, metric)
        prog.progress(70, text="Aplicando algoritmo de cluster...")
        labels_pred = run_clustering(dist_matrix, method, n_clusters)
        prog.progress(100, text="Concluído!")
        prog.empty()

        st.success(f"✅ Clustering concluído — {len(set(labels_pred))} grupo(s) identificado(s)")
        st.markdown("---")

        # ── Grupos ────────────────────────────────────────────────────────
        unique = sorted(set(labels_pred))
        gcols  = st.columns(min(4, len(unique)))
        for gi, lbl in enumerate(unique):
            members = [(names[i], types[i]) for i in range(len(names)) if labels_pred[i]==lbl]
            am_n = sum(1 for _,t in members if t=="AM")
            pm_n = sum(1 for _,t in members if t=="PM")
            col  = gcols[gi % len(gcols)]
            with col:
                st.markdown(
                    f'<div class="panel"><div class="panel-title">Grupo {lbl+1}</div>'
                    f'<span class="tag-am">AM {am_n}</span> &nbsp;'
                    f'<span class="tag-pm">PM {pm_n}</span><br><br>',
                    unsafe_allow_html=True,
                )
                for name, tp in members:
                    tag = "tag-am" if tp=="AM" else "tag-pm"
                    st.markdown(
                        f'<span class="{tag}">{tp}</span> '
                        f'<small style="color:#ffffff">{name[:26]}</small><br>',
                        unsafe_allow_html=True,
                    )
                st.markdown("</div>", unsafe_allow_html=True)

        # ── Heatmap ───────────────────────────────────────────────────────
        with st.expander("🗺️ Mapa de Calor da Similaridade"):
            try:
                import plotly.graph_objects as go
                sim = 1 - dist_matrix
                fig = go.Figure(go.Heatmap(
                    z=np.round(sim, 3), x=names, y=names,
                    colorscale="Blues", zmin=0, zmax=1,
                    text=np.round(sim, 2), texttemplate="%{text}",
                    hovertemplate="%{y} × %{x}<br>Sim: %{z:.3f}<extra></extra>",
                ))
                fig.update_layout(
                    paper_bgcolor="#0a1628", plot_bgcolor="#0a1628",
                    font=dict(color="#ffffff", size=9),
                    margin=dict(l=10,r=10,t=20,b=10), height=460,
                )
                st.plotly_chart(fig, use_container_width=True)
            except ImportError:
                st.info("pip install plotly  para ver o heatmap")

        # ── Top matches ───────────────────────────────────────────────────
        with st.expander("🏆 Melhores Correspondências AM × PM"):
            matches = top_matches(all_items, dist_matrix, names, types)
            if not matches:
                st.info("Nenhum par AM × PM encontrado.")
            for rank, (am_n, pm_n, score) in enumerate(matches[:10], 1):
                pct   = int(score*100)
                badge = "match-high" if pct>=70 else ("match-medium" if pct>=40 else "match-low")
                st.markdown(
                    f"**{rank}.** "
                    f"<span class='tag-am'>AM</span> `{am_n}` &nbsp;↔&nbsp; "
                    f"<span class='tag-pm'>PM</span> `{pm_n}` &nbsp;"
                    f"<span class='{badge}'>{pct}%</span>",
                    unsafe_allow_html=True,
                )


# ══════════════════════════════════════════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════════════════════════════════════════
if not st.session_state.logged_in:
    show_login()
else:
    show_app()
