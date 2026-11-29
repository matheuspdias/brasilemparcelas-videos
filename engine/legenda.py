"""Legenda estilo TikTok: frase de até 2 linhas, palavra falada destacada em amarelo."""
from engine.base import font, YELLOW

F = None
MAXW = 860
LINE_H = 84


def _font():
    global F
    if F is None:
        F = font(64, 'DBlack')
    return F


def estimate(said, D):
    """Sem tempos reais: reparte o tempo pelas letras."""
    ws = said.split()
    tot = sum(len(w) + 2 for w in ws)
    talk = max(D - 0.3, 0.1)
    out, acc = [], 0.0
    for w in ws:
        dur = talk * (len(w) + 2) / tot
        out.append([w, acc, acc + dur])
        acc += dur
    return out


def phrases(words):
    """Agrupa as palavras em frases de até 2 linhas; quebra também em pontuação forte."""
    f = _font()
    groups, cur, lines, line = [], [], 1, ''
    for k, (w, a, b) in enumerate(words):
        test = (line + ' ' + w.upper()).strip()
        if f.getlength(test) > MAXW:
            if lines == 2:
                groups.append(cur); cur, lines, line = [], 1, ''
                test = w.upper()
            else:
                lines, test = 2, w.upper()
        cur.append(k)
        line = test
        if w[-1] in '.?!:' and len(cur) >= 3:
            groups.append(cur); cur, lines, line = [], 1, ''
    if cur:
        groups.append(cur)
    return groups


def draw(d, words, t, cx, cy):
    if not words:
        return
    groups = phrases(words)
    gi = 0
    for n, g in enumerate(groups):
        if t >= words[g[0]][1] - 0.05:
            gi = n
    g = groups[gi]
    cur = None
    for k in g:
        if words[k][1] - 0.02 <= t:
            cur = k
    f = _font()
    # monta as linhas da frase
    lines, line = [], []
    for k in g:
        test = ' '.join(words[j][0].upper() for j in line + [k])
        if line and f.getlength(test) > MAXW:
            lines.append(line); line = [k]
        else:
            line.append(k)
    if line:
        lines.append(line)
    y0 = cy - (len(lines) - 1) * LINE_H / 2
    sp = f.getlength(' ')
    for li, ln in enumerate(lines):
        ws = [words[k][0].upper() for k in ln]
        total = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
        x = cx - total / 2
        for k, w in zip(ln, ws):
            col = YELLOW if k == cur else (255, 255, 255)
            d.text((x, y0 + li * LINE_H), w, font=f, fill=col, anchor='lm', stroke_width=9, stroke_fill=(0, 0, 0))
            x += f.getlength(w) + sp
