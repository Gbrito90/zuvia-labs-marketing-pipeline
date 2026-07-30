# -*- coding: utf-8 -*-
"""
Agente 4 - Designer. Renderiza os 18 slides (3 carrosseis x 6) definidos pelo
Agente 3 (copy) seguindo as regras do Agente 2 (direcao visual / paleta / tipografia).
Fiel ao sistema de marca ja travado -- nao inventa filosofia visual nova.
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1440  # proporcao 3:4 (guia de marca, secao 23)
MARGIN = 80

NAVY = (6, 11, 45)
DEEP_BLUE = (13, 27, 94)
ELECTRIC = (54, 184, 255)
VIOLET = (123, 92, 255)
MAGENTA = (192, 92, 255)
WHITE = (255, 255, 255)
GRAY_LIGHT = (217, 221, 242)
GRAY_SLATE = (140, 147, 184)

FONT_DIR = os.path.join(os.path.dirname(__file__), "fonts")
OUT_DIR = r"C:\Users\gbmr0\OneDrive\Documents\zuvia-labs\Marketing\assets"


def sora(size, weight=700):
    f = ImageFont.truetype(os.path.join(FONT_DIR, "Sora-Variable.ttf"), size)
    f.set_variation_by_axes([weight])
    return f


def inter(size, weight=400, opsz=None):
    f = ImageFont.truetype(os.path.join(FONT_DIR, "Inter-Variable.ttf"), size)
    opsz = opsz if opsz is not None else min(32, max(14, size // 2))
    f.set_variation_by_axes([opsz, weight])
    return f


def new_canvas():
    img = Image.new("RGB", (W, H), NAVY)
    # grain sutil (2-4% opacidade) sobre todo o fundo -- regra do Agente 2
    noise = Image.effect_noise((W, H), 34).convert("L")
    grain = Image.merge("RGB", (noise, noise, noise))
    img = Image.blend(img, grain, alpha=0.035)
    return img


def add_glow(img, color, center, radius=230, opacity=0.40):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(
        [center[0] - radius, center[1] - radius, center[0] + radius, center[1] + radius],
        fill=color + (int(255 * opacity),),
    )
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.35))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"), (0, 0))
    return img


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient_color_at(t, stops=(MAGENTA, VIOLET, ELECTRIC)):
    # 0->1 ao longo de MAGENTA -> VIOLET -> ELECTRIC (gradiente oficial da marca)
    if t <= 0.5:
        return lerp(stops[0], stops[1], t / 0.5)
    return lerp(stops[1], stops[2], (t - 0.5) / 0.5)


def draw_gradient_word(base, xy, text, font, stops=(MAGENTA, VIOLET, ELECTRIC)):
    bbox = font.getbbox(text)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad = 4
    mask = Image.new("L", (tw + pad * 2, th + pad * 2), 0)
    md = ImageDraw.Draw(mask)
    md.text((pad - bbox[0], pad - bbox[1]), text, font=font, fill=255)
    grad = Image.new("RGB", mask.size, WHITE)
    gd = ImageDraw.Draw(grad)
    for x in range(mask.size[0]):
        t = x / max(1, mask.size[0] - 1)
        gd.line([(x, 0), (x, mask.size[1])], fill=gradient_color_at(t, stops))
    base.paste(grad, (xy[0] - pad, xy[1] - pad), mask)
    return tw


def text_width(font, s):
    return font.getlength(s)


def draw_lines(draw_img, draw, xy, lines, font, fill, line_gap=1.45, gradient_words=None):
    """lines: lista de strings (quebras ja definidas pelo copywriter).
    gradient_words: dict {line_index: word_to_gradient} -- so a ultima ocorrencia da palavra na linha."""
    gradient_words = gradient_words or {}
    x, y = xy
    ascent, descent = font.getmetrics()
    line_h = int((ascent + descent) * line_gap)
    for i, line in enumerate(lines):
        word = gradient_words.get(i)
        if word and word in line:
            idx = line.rfind(word)
            before, after = line[:idx], line[idx + len(word):]
            draw.text((x, y), before, font=font, fill=fill)
            bw = text_width(font, before)
            draw_gradient_word(draw_img, (int(x + bw), y), word, font)
            aw_x = x + bw + text_width(font, word)
            draw.text((aw_x, y), after, font=font, fill=fill)
        else:
            draw.text((x, y), line, font=font, fill=fill)
        y += line_h
    return y


def pillar_tag(draw, text):
    f = inter(24, 600, opsz=14)
    draw.text((MARGIN, MARGIN), text.upper(), font=f, fill=ELECTRIC)
    tw = text_width(f, text.upper())
    draw.line([(MARGIN, MARGIN + 34), (MARGIN + 34, MARGIN + 34)], fill=ELECTRIC, width=2)


def page_counter(draw, text):
    f = inter(22, 500, opsz=14)
    tw = text_width(f, text)
    draw.text((W - MARGIN - tw, H - MARGIN - 10), text, font=f, fill=GRAY_SLATE)


# ---------------- icones lineares (stroke ~6px, escala 1080px) ----------------

def icon_chat(draw, cx, cy, s, color):
    r = s
    draw.rounded_rectangle([cx - r, cy - r * 0.75, cx + r, cy + r * 0.55], radius=14,
                            outline=color, width=6)
    draw.polygon([(cx - r * 0.35, cy + r * 0.55), (cx - r * 0.1, cy + r * 0.55),
                  (cx - r * 0.35, cy + r * 1.05)], outline=color, width=6)


def icon_network(draw, cx, cy, s, color):
    pts = [(cx - s, cy - s * 0.55), (cx + s, cy - s * 0.55), (cx, cy + s * 0.75)]
    for (x1, y1) in pts:
        for (x2, y2) in pts:
            draw.line([(x1, y1), (x2, y2)], fill=color, width=4)
    for (x, y) in pts:
        draw.ellipse([x - 10, y - 10, x + 10, y + 10], fill=color)


def icon_bars(draw, cx, cy, s, color):
    heights = [0.5, 1.0, 0.7]
    bw = s * 0.5
    x = cx - s * 1.1
    for i, hpct in enumerate(heights):
        h = s * 1.4 * hpct
        draw.rounded_rectangle([x, cy + s * 0.7 - h, x + bw, cy + s * 0.7], radius=6,
                                outline=color, width=6)
        x += bw + s * 0.35


def icon_check_box(draw, cx, cy, s, color, checked):
    draw.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=8, outline=color, width=5)
    if checked:
        draw.line([(cx - s * 0.5, cy), (cx - s * 0.1, cy + s * 0.5)], fill=color, width=6)
        draw.line([(cx - s * 0.1, cy + s * 0.5), (cx + s * 0.6, cy - s * 0.5)], fill=color, width=6)


def icon_browser(draw, cx, cy, s, color):
    draw.rounded_rectangle([cx - s, cy - s * 0.75, cx + s, cy + s * 0.75], radius=12,
                            outline=color, width=6)
    draw.line([(cx - s, cy - s * 0.35), (cx + s, cy - s * 0.35)], fill=color, width=4)
    for i, dx in enumerate([-0.8, -0.6, -0.4]):
        draw.ellipse([cx + s * dx - 6, cy - s * 0.55 - 6, cx + s * dx + 6, cy - s * 0.55 + 6],
                     fill=color)


def icon_clock_x(draw, cx, cy, s, color):
    draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=6)
    draw.line([(cx, cy), (cx, cy - s * 0.6)], fill=color, width=5)
    draw.line([(cx, cy), (cx + s * 0.45, cy + s * 0.15)], fill=color, width=5)
    xr = s * 0.42
    draw.line([(cx + s - xr, cy + s - xr), (cx + s + xr, cy + s + xr)], fill=MAGENTA, width=7)
    draw.line([(cx + s - xr, cy + s + xr), (cx + s + xr, cy + s - xr)], fill=MAGENTA, width=7)


def icon_login_windows(draw, cx, cy, s, color):
    random.seed(7)
    for i in range(4):
        w_, h_ = s * 0.9, s * 0.6
        ox = cx + (i - 1.5) * s * 0.55 + random.uniform(-10, 10)
        oy = cy + random.uniform(-24, 24)
        draw.rounded_rectangle([ox - w_ / 2, oy - h_ / 2, ox + w_ / 2, oy + h_ / 2],
                                radius=8, outline=color, width=4)
        draw.line([(ox - w_ / 2, oy - h_ / 2 + 14), (ox + w_ / 2, oy - h_ / 2 + 14)],
                   fill=color, width=3)


# ---------------- layouts de slide ----------------

def base_slide(pillar_label, counter_label, glow=None, glow_color=VIOLET, icon_fn=None):
    img = new_canvas()
    if glow:
        img = add_glow(img, glow_color, (W - 220, 260), radius=240, opacity=0.42)
    draw = ImageDraw.Draw(img)
    pillar_tag(draw, pillar_label)
    page_counter(draw, counter_label)
    if icon_fn:
        badge = 96
        bx, by = MARGIN, MARGIN + 90
        draw.rounded_rectangle([bx, by, bx + badge, by + badge], radius=16,
                                outline=(255, 255, 255, 40), width=2, fill=(255, 255, 255, 8))
        icon_fn(draw, bx + badge // 2, by + badge // 2, badge * 0.28, ELECTRIC)
    return img, draw


def slide_cover(path, pillar, counter, title_lines, gradient_word, glow_color, icon_fn):
    img, draw = base_slide(pillar, counter, glow=True, glow_color=glow_color, icon_fn=icon_fn)
    f = sora(84, 700)
    gw = {len(title_lines) - 1: gradient_word} if gradient_word else {}
    y0 = H - MARGIN - 150 - int(len(title_lines) * 84 * 1.12)
    draw_lines(img, draw, (MARGIN, y0), title_lines, f, WHITE, line_gap=1.12, gradient_words=gw)
    img.save(path)


def slide_body(path, pillar, counter, body_lines, icon_fn=None, note=None):
    img, draw = base_slide(pillar, counter, glow=False, icon_fn=icon_fn)
    f = inter(46, 400, opsz=28)
    y0 = int(H * 0.42)
    draw_lines(img, draw, (MARGIN, y0), body_lines, f, GRAY_LIGHT, line_gap=1.5)
    img.save(path)


def slide_list(path, pillar, counter, header_lines, items, checked=False):
    img, draw = base_slide(pillar, counter, glow=False)
    fh = sora(42, 600)
    y = MARGIN + 210
    draw_lines(img, draw, (MARGIN, y), header_lines, fh, WHITE, line_gap=1.25)
    y += int(len(header_lines) * 42 * 1.25) + 46
    fi = inter(38, 400, opsz=24)
    row_h = 82
    for item in items:
        icon_check_box(draw, MARGIN + 18, y + 18, 18, ELECTRIC, checked)
        draw.text((MARGIN + 56, y), item, font=fi, fill=GRAY_LIGHT)
        y += row_h
    img.save(path)


def slide_quote(path, pillar, counter, quote_lines):
    img, draw = base_slide(pillar, counter, glow=False)
    f = sora(52, 600)
    total_h = int(len(quote_lines) * 52 * 1.35)
    y0 = (H - total_h) // 2
    draw.line([(MARGIN, y0 - 40), (MARGIN, y0 + total_h - 10)], fill=VIOLET, width=6)
    draw_lines(img, draw, (MARGIN + 40, y0), quote_lines, f, WHITE, line_gap=1.35)
    img.save(path)


def slide_closing(path, pillar, counter, title_lines, gradient_word, cta, glow_color, icon_fn=None):
    img, draw = base_slide(pillar, counter, glow=True, glow_color=glow_color, icon_fn=icon_fn)
    f = sora(76, 700)
    gw = {len(title_lines) - 1: gradient_word} if gradient_word else {}
    y0 = int(H * 0.34)
    draw_lines(img, draw, (MARGIN, y0), title_lines, f, WHITE, line_gap=1.15, gradient_words=gw)
    fc = inter(36, 500, opsz=20)
    draw.text((MARGIN, H - MARGIN - 50), cta, font=fc, fill=ELECTRIC)
    img.save(path)


def slide_card_center(path, pillar, counter, card_lines):
    img, draw = base_slide(pillar, counter, glow=False)
    card_w, card_h = W - MARGIN * 2, 520
    cx0, cy0 = MARGIN, (H - card_h) // 2
    draw.rounded_rectangle([cx0, cy0, cx0 + card_w, cy0 + card_h], radius=24, fill=DEEP_BLUE,
                            outline=(255, 255, 255, 20), width=2)
    f = inter(42, 500, opsz=28)
    total_h = int(len(card_lines) * 42 * 1.5)
    y0 = cy0 + (card_h - total_h) // 2
    for line in card_lines:
        tw = text_width(f, line)
        draw.text((cx0 + (card_w - tw) // 2, y0), line, font=f, fill=WHITE)
        y0 += int(42 * 1.5)
    img.save(path)


def slide_motif(path, pillar, counter, body_lines, motif_fn):
    img, draw = base_slide(pillar, counter, glow=False)
    motif_fn(draw, W // 2, int(H * 0.3), 130, GRAY_SLATE)
    f = inter(44, 400, opsz=28)
    y0 = int(H * 0.55)
    draw_lines(img, draw, (MARGIN, y0), body_lines, f, GRAY_LIGHT, line_gap=1.5)
    img.save(path)


# =====================================================================
# CARROSSEL 1 -- Agente de IA nao e apenas um chatbot (Pilar 1, glow VIOLET)
# =====================================================================
c1 = os.path.join(OUT_DIR, "carrossel-01-agente-de-ia-nao-e-chatbot")
os.makedirs(c1, exist_ok=True)
P1 = "Pilar 01 · IA Aplicada"

slide_cover(
    os.path.join(c1, "slide-01-capa.png"), P1, "01 / 06",
    ["Agente de IA", "não é apenas", "um chatbot."], "chatbot.", VIOLET, icon_chat,
)
slide_body(
    os.path.join(c1, "slide-02-contexto.png"), P1, "02 / 06",
    ["Um chatbot responde.", "Um agente analisa informações, usa", "ferramentas e executa etapas", "de um processo."],
    icon_fn=icon_network,
)
slide_list(
    os.path.join(c1, "slide-03-lista-o-que-ele-pode-fazer.png"), P1, "03 / 06",
    ["O que ele pode fazer"],
    ["Consultar documentos", "Registrar informações", "Criar tarefas e notificações",
     "Produzir relatórios", "Encaminhar casos complexos"],
    checked=False,
)
slide_card_center(
    os.path.join(c1, "slide-04-card-pessoas-no-processo.png"), P1, "04 / 06",
    ["Isso não significa retirar", "pessoas do processo.", "", "Significa deixar o trabalho repetitivo",
     "com a tecnologia — e as decisões", "importantes com a equipe."],
)
slide_quote(
    os.path.join(c1, "slide-05-citacao.png"), P1, "05 / 06",
    ["O melhor agente não é", "o que faz mais coisas.", "É o que resolve uma tarefa", "específica com segurança", "e consistência."],
)
slide_closing(
    os.path.join(c1, "slide-06-fechamento-cta.png"), P1, "06 / 06",
    ["IA aplicada não", "começa pela ferramenta.", "Começa pelo", "problema certo."], "problema certo.",
    "Fale com a Zuvia →", VIOLET,
)

# =====================================================================
# CARROSSEL 2 -- Mais ferramentas x processos melhores (Pilar 2/4, glow ELECTRIC)
# =====================================================================
c2 = os.path.join(OUT_DIR, "carrossel-02-mais-ferramentas-vs-processos")
os.makedirs(c2, exist_ok=True)
P2 = "Pilar 02 · Automação de Processos"

slide_cover(
    os.path.join(c2, "slide-01-capa.png"), P2, "01 / 06",
    ["Sua empresa não", "precisa de mais ferramentas.", "Precisa de", "processos melhores."],
    "processos melhores.", ELECTRIC, icon_bars,
)
slide_motif(
    os.path.join(c2, "slide-02-motivo-logins.png"), P2, "02 / 06",
    ["Muitas empresas contratam novas", "plataformas antes de entender onde", "está o problema.", "",
     "Resultado: mais custos, mais logins,", "o mesmo trabalho manual."],
    icon_login_windows,
)
slide_list(
    os.path.join(c2, "slide-03-lista-mapeamento.png"), P2, "03 / 06",
    ["Antes de automatizar,", "mapeie:"],
    ["Onde o processo começa", "Quem participa", "Quais informações são usadas",
     "Onde acontecem os erros", "Quanto tempo é gasto"],
    checked=False,
)
slide_list(
    os.path.join(c2, "slide-04-lista-tecnologia-entra.png"), P2, "04 / 06",
    ["Só depois a tecnologia", "entra. Ela pode:"],
    ["Conectar sistemas", "Organizar informações", "Criar alertas",
     "Reduzir retrabalho", "Acelerar respostas"],
    checked=True,
)
slide_quote(
    os.path.join(c2, "slide-05-citacao.png"), P2, "05 / 06",
    ["Automação não é colocar", "uma ferramenta nova.", "É redesenhar o processo", "para que ele funcione melhor."],
)
slide_closing(
    os.path.join(c2, "slide-06-fechamento-cta.png"), P2, "06 / 06",
    ["Menos ferramentas soltas.", "Mais", "operações inteligentes."], "operações inteligentes.",
    "Fale com a Zuvia para mapear seu primeiro processo →", ELECTRIC,
)

# =====================================================================
# CARROSSEL 3 -- Seu site trabalha pela sua empresa? (Pilar 3, glow VIOLET)
# =====================================================================
c3 = os.path.join(OUT_DIR, "carrossel-03-site-trabalha-pela-empresa")
os.makedirs(c3, exist_ok=True)
P3 = "Pilar 03 · Sites e Conversão"

slide_cover(
    os.path.join(c3, "slide-01-capa.png"), P3, "01 / 06",
    ["Seu site está bonito.", "Mas ele", "trabalha pela", "sua empresa?"], "trabalha pela",
    VIOLET, icon_browser,
)
slide_list(
    os.path.join(c3, "slide-02-lista-o-que-o-site-pode-fazer.png"), P3, "02 / 06",
    ["Um site pode ir além de", "apresentar a marca."],
    ["Captar leads", "Qualificar oportunidades", "Agendar reuniões",
     "Responder dúvidas", "Registrar dados no CRM"],
    checked=False,
)
slide_body(
    os.path.join(c3, "slide-03-problema-espera.png"), P3, "03 / 06",
    ["Um visitante interessado não deveria", "preencher um formulário e esperar", "dias por resposta.", "",
     "O site pode iniciar o atendimento", "imediatamente."],
    icon_fn=icon_clock_x,
)
slide_list(
    os.path.join(c3, "slide-04-lista-automacao-pos-contato.png"), P3, "04 / 06",
    ["Depois do contato,", "uma automação pode:"],
    ["Organizar os dados", "Avisar o comercial", "Enviar uma mensagem",
     "Criar uma oportunidade", "Iniciar o follow-up"],
    checked=True,
)
slide_quote(
    os.path.join(c3, "slide-05-citacao.png"), P3, "05 / 06",
    ["O melhor site não é", "o mais bonito.", "É o que conecta experiência,", "conversão e operação."],
)
slide_closing(
    os.path.join(c3, "slide-06-fechamento-cta.png"), P3, "06 / 06",
    ["Sites que convertem.", "Automações que", "continuam o trabalho."], "continuam o trabalho.",
    "Solicite um diagnóstico →", VIOLET,
)

print("OK - 18 slides gerados em", OUT_DIR)
