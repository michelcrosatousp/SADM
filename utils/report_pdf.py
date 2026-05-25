"""
report_pdf.py
Gera relatório odonto-legal em PDF para comparação de radiografias AM × PM.
Retorna bytes do PDF prontos para st.download_button.
"""
from __future__ import annotations
import io
import base64
from datetime import datetime
import numpy as np
from PIL import Image

# ── Cores institucionais ───────────────────────────────────────────────────────
NAVY   = (10,  22,  40)
BLUE   = (13,  59, 110)
CYAN   = (0,  180, 216)
WHITE  = (255, 255, 255)
LGRAY  = (220, 230, 240)
DKGRAY = (80,  100, 120)
HIGH   = (46,  196, 182)
MED    = (244, 162,  97)
LOW    = (230,  57,  70)

def _rgb(t): return tuple(c/255 for c in t)

def _score_color(pct: int):
    if pct >= 70: return HIGH
    if pct >= 40: return MED
    return LOW

def _score_label(pct: int) -> str:
    if pct >= 70: return "ALTA COMPATIBILIDADE"
    if pct >= 40: return "COMPATIBILIDADE MODERADA"
    return "BAIXA COMPATIBILIDADE"

def _pil_to_bytes(img: Image.Image, size=(260, 130)) -> bytes:
    img2 = img.copy().convert("RGB")
    img2.thumbnail(size, Image.LANCZOS)
    buf = io.BytesIO()
    img2.save(buf, format="JPEG", quality=85)
    return buf.getvalue()

def _diff_img(img_a: Image.Image, img_b: Image.Image) -> bytes:
    import cv2
    size = (260, 130)
    ga = np.array(img_a.convert("L").resize(size)).astype(np.float32)
    gb = np.array(img_b.convert("L").resize(size)).astype(np.float32)
    diff = np.abs(ga - gb)
    if diff.max() > 0:
        diff_u8 = (diff / diff.max() * 255).astype(np.uint8)
    else:
        diff_u8 = diff.astype(np.uint8)
    heat = cv2.applyColorMap(diff_u8, cv2.COLORMAP_JET)
    rgb  = cv2.cvtColor(heat, cv2.COLOR_BGR2RGB)
    buf  = io.BytesIO()
    Image.fromarray(rgb).save(buf, format="JPEG", quality=85)
    return buf.getvalue()


# ══════════════════════════════════════════════════════════════════════════════
def generate(
    img_am:   Image.Image,
    img_pm:   Image.Image,
    name_am:  str,
    name_pm:  str,
    metrics:  dict,
    perito:   str = "",
) -> bytes:
    """
    Gera o PDF do relatório e retorna bytes.
    """
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units     import cm
    from reportlab.pdfgen        import canvas
    from reportlab.lib.utils     import ImageReader

    W, H = A4
    buf  = io.BytesIO()
    c    = canvas.Canvas(buf, pagesize=A4)
    c.setTitle("SADM – Relatório de Comparação de Radiografias")

    # ── helpers ───────────────────────────────────────────────────────────────
    def set_fill(rgb):   c.setFillColorRGB(*_rgb(rgb))
    def set_stroke(rgb): c.setStrokeColorRGB(*_rgb(rgb))

    def rect_fill(x, y, w, h, color):
        set_fill(color)
        c.rect(x, y, w, h, fill=1, stroke=0)

    def text(x, y, txt, size=10, color=WHITE, bold=False, align="left"):
        set_fill(color)
        font = "Helvetica-Bold" if bold else "Helvetica"
        c.setFont(font, size)
        if align == "center":
            c.drawCentredString(x, y, txt)
        elif align == "right":
            c.drawRightString(x, y, txt)
        else:
            c.drawString(x, y, txt)

    def hline(y, color=BLUE, lw=0.5):
        set_stroke(color)
        c.setLineWidth(lw)
        c.line(1.5*cm, y, W - 1.5*cm, y)

    now = datetime.now()

    # ══════════════════════════════════════════════════════════════════════════
    #  PÁGINA 1
    # ══════════════════════════════════════════════════════════════════════════

    # ── Cabeçalho ──────────────────────────────────────────────────────────
    rect_fill(0, H - 3.2*cm, W, 3.2*cm, NAVY)
    # Barra ciano
    rect_fill(0, H - 3.3*cm, W, 0.18*cm, CYAN)

    text(W/2, H - 1.2*cm, "SADM", size=22, bold=True, color=CYAN, align="center")
    text(W/2, H - 1.85*cm, "Sistema de Apoio para Desastres em Massa", size=9, color=WHITE, align="center")
    text(W/2, H - 2.35*cm, "Utilizando Radiografias Panoramicas", size=8, color=LGRAY, align="center")
    text(W/2, H - 2.85*cm, "Responsavel: Prof. Dr. Edgard Michel Crosato  |  Autores: Michel Crosato E. · Ortiz AG. · Biazevic MGH.",
         size=7, color=LGRAY, align="center")

    # ── Título do relatório ────────────────────────────────────────────────────
    y = H - 4.0*cm
    rect_fill(1.5*cm, y - 0.7*cm, W - 3*cm, 0.85*cm, BLUE)
    text(W/2, y - 0.45*cm, "RELATORIO ODONTO-LEGAL DE RADIOGRAFIAS PANORAMICAS", size=11, bold=True, color=WHITE, align="center")

    # ── Dados do relatório ─────────────────────────────────────────────────────
    y -= 1.6*cm
    text(1.8*cm, y, "DADOS DO RELATORIO", size=8, bold=True, color=CYAN)
    hline(y - 0.25*cm, CYAN, 0.8)

    col1x, col2x = 1.8*cm, W/2
    y -= 0.7*cm
    for label, val in [
        ("Numero do Relatório:",  f"SADM-{now.strftime('%Y%m%d%H%M%S')}"),
        ("Data / Hora:",      now.strftime("%d/%m/%Y   %H:%M:%S")),
        ("Perito Responsavel:", perito or st.session_state.get("username","—") if _has_st() else perito or "—"),
        ("Sistema:",          "SADM v1.0  —  Radiografia Panoramica"),
    ]:
        text(col1x,   y, label, size=8, bold=True,  color=LGRAY)
        text(col1x + 3.8*cm, y, val,   size=8, color=WHITE)
        y -= 0.45*cm

    # ── Identificação dos arquivos ─────────────────────────────────────────
    y -= 0.5*cm
    text(1.8*cm, y, "IDENTIFICACAO DOS ARQUIVOS", size=8, bold=True, color=CYAN)
    hline(y - 0.25*cm, CYAN, 0.8)
    y -= 0.7*cm

    for label, fname in [("Ante-Mortem (AM):", name_am), ("Pos-Mortem  (PM):",  name_pm)]:
        text(col1x,           y, label, size=8, bold=True, color=LGRAY)
        text(col1x + 3.8*cm,  y, fname, size=8, color=WHITE)
        y -= 0.45*cm

    # ── Imagens lado a lado ────────────────────────────────────────────────
    y -= 0.6*cm
    text(1.8*cm, y, "RADIOGRAFIAS COMPARADAS", size=8, bold=True, color=CYAN)
    hline(y - 0.25*cm, CYAN, 0.8)
    y -= 0.4*cm

    img_h = 4.8*cm
    img_w = 8.5*cm
    margin = 1.5*cm
    gap    = (W - 2*margin - 2*img_w) / 3

    for i, (img_pil, label, tag_color) in enumerate([
        (img_am, f"AM: {name_am[:32]}", BLUE),
        (img_pm, f"PM: {name_pm[:32]}", (80, 30, 30)),
    ]):
        ix = margin + gap + i * (img_w + gap)
        iy = y - img_h - 1.0*cm

        # tag de tipo
        rect_fill(ix, iy + img_h + 0.05*cm, img_w, 0.55*cm, tag_color)
        text(ix + img_w/2, iy + img_h + 0.2*cm, label, size=7, color=WHITE, align="center")

        # borda + imagem
        set_stroke(CYAN)
        c.setLineWidth(0.8)
        c.rect(ix, iy, img_w, img_h, fill=0, stroke=1)

        img_bytes = _pil_to_bytes(img_pil, (int(img_w*37.8), int(img_h*37.8)))
        c.drawImage(ImageReader(io.BytesIO(img_bytes)), ix, iy, img_w, img_h, preserveAspectRatio=True)

    y = iy - 0.5*cm

    # ── Métricas ───────────────────────────────────────────────────────────
    y -= 0.3*cm
    text(1.8*cm, y, "METRICAS DE SIMILARIDADE", size=8, bold=True, color=CYAN)
    hline(y - 0.25*cm, CYAN, 0.8)
    y -= 0.5*cm

    met_items = [
        ("SSIM",                     f"{metrics['ssim']:.4f}",  "Indice de similaridade estrutural (0-1). Quanto mais proximo de 1, maior a semelhanca estrutural."),
        ("Correlacao de Histograma", f"{metrics['hist']:.4f}",  "Correlacao de distribuicao tonal (-1 a 1). Valores proximos de 1 indicam distribuicao similar."),
        ("MSE",                      f"{metrics['mse']:.5f}",   "Erro Quadratico Medio. Valores menores indicam maior semelhanca pixel a pixel."),
        ("PSNR (dB)",                f"{metrics['psnr']:.2f}",  "Relacao sinal-ruido de pico. Valores maiores indicam maior fidelidade."),
    ]

    for label, val, desc in met_items:
        rect_fill(1.8*cm, y - 0.25*cm, W - 3.6*cm, 0.65*cm, (15, 35, 65))
        text(1.8*cm + 0.2*cm, y,          label, size=8, bold=True, color=LGRAY)
        text(1.8*cm + 5.5*cm, y,          val,   size=9, bold=True, color=CYAN)
        text(1.8*cm + 7.5*cm, y + 0.02*cm, desc,  size=6.5, color=(180, 200, 220))
        y -= 0.8*cm

    # ── Índice global ──────────────────────────────────────────────────────
    pct    = int(metrics["overall"] * 100)
    scol   = _score_color(pct)
    slabel = _score_label(pct)

    y -= 0.3*cm
    bx, bw, bh = 1.8*cm, W - 3.6*cm, 2.2*cm
    rect_fill(bx, y - bh + 0.3*cm, bw, bh, (10, 25, 55))
    set_stroke(CYAN)
    c.setLineWidth(1)
    c.rect(bx, y - bh + 0.3*cm, bw, bh, fill=0, stroke=1)

    text(W/2, y - 0.1*cm,  "INDICE GLOBAL DE COMPATIBILIDADE", size=9, bold=True, color=WHITE, align="center")
    text(W/2, y - 0.75*cm, f"{pct}%", size=28, bold=True, color=scol, align="center")
    text(W/2, y - 1.4*cm,  slabel,    size=9,  bold=True, color=scol, align="center")

    # ══════════════════════════════════════════════════════════════════════════
    #  PÁGINA 2 — Mapa de diferenças + conclusão
    # ══════════════════════════════════════════════════════════════════════════
    c.showPage()
    rect_fill(0, H - 1.4*cm, W, 1.4*cm, NAVY)
    rect_fill(0, H - 1.45*cm, W, 0.1*cm, CYAN)
    text(W/2, H - 0.95*cm, "SADM  —  Relatório de Comparacao de Radiografias Panoramicas", size=9, color=LGRAY, align="center")

    y2 = H - 2.2*cm
    text(1.8*cm, y2, "MAPA DE DIFERENCAS", size=8, bold=True, color=CYAN)
    hline(y2 - 0.25*cm, CYAN, 0.8)
    y2 -= 0.4*cm

    # imagem diff
    diff_bytes = _diff_img(img_am, img_pm)
    dw, dh = W - 3.6*cm, 6*cm
    c.drawImage(ImageReader(io.BytesIO(diff_bytes)), 1.8*cm, y2 - dh, dw, dh, preserveAspectRatio=True)
    y2 -= dh + 0.35*cm
    text(W/2, y2, "Vermelho = maior diferenca  |  Azul / Verde = menor diferenca", size=7, color=LGRAY, align="center")

    # ── Conclusão ──────────────────────────────────────────────────────────
    y2 -= 1.0*cm
    text(1.8*cm, y2, "CONCLUSAO", size=8, bold=True, color=CYAN)
    hline(y2 - 0.25*cm, CYAN, 0.8)
    y2 -= 0.7*cm

    interp = {
        "ALTA COMPATIBILIDADE":         "Os padroes radiograficos apresentam alto grau de semelhanca. Os resultados sugerem forte compatibilidade entre os individuos comparados, sendo recomendada avaliacao complementar por perito.",
        "COMPATIBILIDADE MODERADA":     "Os padroes radiograficos apresentam semelhanca moderada. Existem caracteristicas compativeis, porem tambem divergencias que requerem analise pericial detalhada para conclusao definitiva.",
        "BAIXA COMPATIBILIDADE":        "Os padroes radiograficos apresentam baixa semelhanca. Os resultados sugerem incompatibilidade entre os individuos comparados. Recomenda-se avaliacao pericial para confirmacao.",
    }[slabel]

    rect_fill(1.8*cm, y2 - 1.6*cm, W - 3.6*cm, 1.9*cm, (10, 25, 55))
    set_stroke(scol)
    c.setLineWidth(1.2)
    c.rect(1.8*cm, y2 - 1.6*cm, W - 3.6*cm, 1.9*cm, fill=0, stroke=1)

    # quebra de linha manual
    words = interp.split()
    lines, line = [], []
    for w in words:
        line.append(w)
        if len(" ".join(line)) > 95:
            lines.append(" ".join(line[:-1]))
            line = [w]
    if line: lines.append(" ".join(line))

    ly = y2 + 0.1*cm
    for ln in lines:
        text(W/2, ly, ln, size=8, color=WHITE, align="center")
        ly -= 0.38*cm

    # ── Aviso legal ────────────────────────────────────────────────────────
    y2 -= 2.4*cm
    rect_fill(1.8*cm, y2 - 1.0*cm, W - 3.6*cm, 1.2*cm, (20, 15, 10))
    text(W/2, y2 - 0.2*cm,
         "AVISO: Este relatório e gerado por sistema computacional auxiliar e NAO substitui",
         size=7, color=(244, 162, 97), align="center")
    text(W/2, y2 - 0.55*cm,
         "a avaliacao pericial humana qualificada. Deve ser interpretado por profissional habilitado.",
         size=7, color=(244, 162, 97), align="center")

    # ── Assinatura ─────────────────────────────────────────────────────────
    y2 -= 2.0*cm
    hline(y2, LGRAY, 0.3)
    text(W/2, y2 - 0.4*cm, perito or "Perito Responsavel", size=9, color=WHITE, align="center")
    text(W/2, y2 - 0.75*cm, "Assinatura / Carimbo", size=7, color=LGRAY, align="center")

    # ── Rodapé ─────────────────────────────────────────────────────────────
    rect_fill(0, 0, W, 1.0*cm, NAVY)
    rect_fill(0, 0.95*cm, W, 0.06*cm, CYAN)
    text(1.8*cm,  0.35*cm, f"Gerado em: {now.strftime('%d/%m/%Y %H:%M:%S')}", size=7, color=LGRAY)
    text(W/2,     0.35*cm, "SADM — Sistema de Apoio para Desastres em Massa", size=7, color=LGRAY, align="center")
    text(W - 1.8*cm, 0.35*cm, "Pagina 2 / 2", size=7, color=LGRAY, align="right")

    # ── Rodapé pág 1 (retroativo via canvas não funciona, então adicionamos aqui) ──
    # (reportlab não permite editar pág anterior, mas ambas as páginas têm rodapé)

    c.save()
    return buf.getvalue()


def _has_st() -> bool:
    try:
        import streamlit as st
        return True
    except Exception:
        return False
