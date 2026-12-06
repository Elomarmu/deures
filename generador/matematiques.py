# Genera 3-primaria/matematiques.html (HTML + CSS, sense JavaScript)
import random, html, os
random.seed(11)
E = html.escape
OUT = os.path.join(os.path.dirname(__file__), '..', '3-primaria', 'matematiques.html')

n = [0]
def q(prompt, opts, correct, sol, big=False):
    n[0] += 1; k = 'q%d' % n[0]
    ins = ''.join('<input type="radio" name="%s" id="%s%d" class="%s">' % (k, k, i, 'ok' if o == correct else 'ko') for i, o in enumerate(opts))
    lbs = ''.join('<label for="%s%d"%s>%s</label>' % (k, i, ' class="c"' if o == correct else '', E(o)) for i, o in enumerate(opts))
    return '<div class="q%s">%s<div class="p">%s</div><div class="o">%s</div><div class="sol"><b class="y">Molt bé!</b><b class="n">Quasi!</b> %s</div></div>' % (' big' if big else '', ins, prompt, lbs, sol)

def eur(c):  # cèntims -> "3,45 €"
    return ('%d,%02d €' % (c // 100, c % 100)).replace(',00 €', ' €')

def shuffled(a):
    a = list(a); random.shuffle(a); return a

def opts4(correct, wrongs):
    w = []
    for x in wrongs:
        if x != correct and x not in w and (not isinstance(x, int) or x >= 0): w.append(x)
    return shuffled([correct] + w[:3])

# ---------- Representacions (SVG simple, compatible amb navegadors antics) ----------
def recta(a, step, x):
    """Recta numèrica de a a a+10*step amb el número x marcat."""
    W, L, R = 320, 20, 300
    sx = lambda v: L + (v - a) * (R - L) / (10.0 * step)
    s = ['<svg class="fig" viewBox="0 0 %d 78" width="%d" height="78" xmlns="http://www.w3.org/2000/svg">' % (W, W)]
    s.append('<line x1="%d" y1="40" x2="%d" y2="40" stroke="#16325c" stroke-width="3"/>' % (L, R))
    for i in range(11):
        v = a + i * step; X = sx(v); big = i in (0, 5, 10)
        s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#16325c" stroke-width="%d"/>' % (X, 32 if big else 35, X, 48 if big else 45, 3 if big else 2))
        if i in (0, 10):
            s.append('<text x="%.1f" y="68" font-size="15" font-weight="bold" text-anchor="middle" fill="#16325c">%d</text>' % (X, v))
        elif i == 5:
            s.append('<text x="%.1f" y="68" font-size="12" text-anchor="middle" fill="#8a95a3">%d</text>' % (X, v))
    X = sx(x)
    s.append('<circle cx="%.1f" cy="40" r="8" fill="#ff6b4a"/><text x="%.1f" y="20" font-size="16" font-weight="bold" text-anchor="middle" fill="#ff6b4a">%d</text>' % (X, X, x))
    s.append('</svg>')
    return ''.join(s)

def columna(a, b, op):
    w = max(len(str(a)), len(str(b))) + 1
    return ('<table class="col"><tr><td></td><td>%s</td></tr><tr><td>%s</td><td>%s</td></tr>'
            '<tr><td class="ln" colspan="2"></td></tr><tr><td></td><td class="r">?</td></tr></table>') % (str(a).rjust(w), op, str(b).rjust(w))

def blocs(c, d, u):
    s = []
    x = 6
    W = 6 + c * 62 + d * 14 + (16 if d else 0) + ((u + 2) // 3) * 16 + 10
    s.append('<svg class="fig" viewBox="0 0 %d 70" width="%d" height="70" xmlns="http://www.w3.org/2000/svg">' % (W, W))
    for i in range(c):  # centena: quadrat 10x10
        s.append('<rect x="%d" y="6" width="56" height="56" fill="#ffd24d" stroke="#16325c" stroke-width="2"/>' % x)
        for k in range(1, 10):
            s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#16325c" stroke-width=".6"/><line x1="%.1f" y1="6" x2="%.1f" y2="62" stroke="#16325c" stroke-width=".6"/>' % (x, 6 + k * 5.6, x + 56, 6 + k * 5.6, x + k * 5.6, x + k * 5.6))
        x += 62
    if c: x += 6
    for i in range(d):  # desena: barra
        s.append('<rect x="%d" y="6" width="8" height="56" fill="#4f86c6" stroke="#16325c" stroke-width="1.5"/>' % x)
        x += 14
    if d: x += 8
    for i in range(u):  # unitat: quadradet
        s.append('<rect x="%d" y="%d" width="10" height="10" fill="#ff6b4a" stroke="#16325c" stroke-width="1.2"/>' % (x + (i // 3) * 16, 10 + (i % 3) * 16))
    s.append('</svg>')
    return ''.join(s)

COIN = {1: ('1c', '#c77b3f'), 2: ('2c', '#c77b3f'), 5: ('5c', '#c77b3f'), 10: ('10c', '#e0b23a'), 20: ('20c', '#e0b23a'),
        50: ('50c', '#e0b23a'), 100: ('1€', 'bi1'), 200: ('2€', 'bi2')}
BILL = {500: ('5 €', '#6f7a86'), 1000: ('10 €', '#e0605a'), 2000: ('20 €', '#4f86c6'), 5000: ('50 €', '#f08a3c')}
def diners(items):
    """Dibuixa monedes i bitllets (dissenys genèrics) d'una llista de valors en cèntims."""
    items = sorted(items, reverse=True)
    W = sum(84 if v in BILL else 50 for v in items) + 8
    s = ['<svg class="fig" viewBox="0 0 %d 56" width="%d" height="56" xmlns="http://www.w3.org/2000/svg">' % (W, W)]
    x = 4
    for v in items:
        if v in BILL:
            t, col = BILL[v]
            s.append('<rect x="%d" y="6" width="78" height="44" rx="5" fill="%s" stroke="#16325c" stroke-width="1.5"/><rect x="%d" y="12" width="66" height="32" rx="3" fill="none" stroke="#fff" stroke-width="1.2" opacity=".7"/><text x="%d" y="35" font-size="17" font-weight="bold" text-anchor="middle" fill="#fff">%s</text>' % (x, col, x + 6, x + 39, E(t)))
            x += 84
        else:
            t, col = COIN[v]; cx = x + 22; r = 15 + (v in (10, 20, 50)) * 3 + (v >= 100) * 5
            if col == 'bi1':
                s.append('<circle cx="%d" cy="28" r="%d" fill="#e0b23a" stroke="#16325c" stroke-width="1.5"/><circle cx="%d" cy="28" r="%d" fill="#c9ccd1"/>' % (cx, r, cx, r - 6))
            elif col == 'bi2':
                s.append('<circle cx="%d" cy="28" r="%d" fill="#c9ccd1" stroke="#16325c" stroke-width="1.5"/><circle cx="%d" cy="28" r="%d" fill="#e0b23a"/>' % (cx, r, cx, r - 6))
            else:
                s.append('<circle cx="%d" cy="28" r="%d" fill="%s" stroke="#16325c" stroke-width="1.5"/>' % (cx, r, col))
            s.append('<text x="%d" y="33" font-size="%d" font-weight="bold" text-anchor="middle" fill="#16325c">%s</text>' % (cx, 13 if len(t) > 2 else 14, E(t)))
            x += 50
    s.append('</svg>')
    return ''.join(s)

# ---------- 1. Aproximar ----------
apr = []
for x in random.sample([v for v in range(12, 99) if v % 10], 4) + random.sample([v for v in range(105, 995) if v % 10], 3):
    a = x // 10 * 10; down, up = a, a + 10; r = up if x % 10 >= 5 else down
    apr.append(q('Arredoneix <b>%d</b> a la <b>desena</b>:%s' % (x, recta(a, 1, x)), [str(down), str(up)], str(r),
                 '%d està més a prop de <b>%d</b>.%s' % (x, r, ' <i>Si acaba en 5, anem cap amunt.</i>' if x % 10 == 5 else ''), True))
for x in random.sample([v for v in range(110, 990) if v % 100 and v % 10 == 0], 2) + random.sample([v for v in range(101, 999) if v % 100 and v % 10], 4):
    a = x // 100 * 100; down, up = a, a + 100; r = up if x % 100 >= 50 else down
    apr.append(q('Arredoneix <b>%d</b> a la <b>centena</b>:%s' % (x, recta(a, 10, x)), [str(down), str(up)], str(r),
                 'Mirem les desenes: %d està més a prop de <b>%d</b>.' % (x, r), True))
for c in [340, 780, 1250, 960, 2510]:
    lo, hi = c // 100 * 100, c // 100 * 100 + 100; r = hi if c % 100 >= 50 else lo
    apr.append(q('Arredoneix <b>%s</b> a l\'<b>euro</b> (la unitat) més pròxim:' % eur(c), [eur(lo), eur(hi)], eur(r),
                 'Si els cèntims són 50 o més, anem cap amunt: <b>%s</b>.' % eur(r), True))
for (a, b) in [(38, 41), (196, 213), (52, 29)]:
    ra, rb = int(round(a / 10.0 + 1e-9)) * 10, int(round(b / 10.0 + 1e-9)) * 10
    apr.append(q('Fes un càlcul aproximat arredonint a la desena: <span class="s">%d + %d ≈ ?</span>' % (a, b),
                 opts4(str(ra + rb), [str(ra + rb + 10), str(ra + rb - 10), str(a + b)]), str(ra + rb),
                 '%d ≈ %d i %d ≈ %d, per tant %d + %d = <b>%d</b>.' % (a, ra, b, rb, ra, rb, ra + rb)))
random.shuffle(apr)

# ---------- 2. Sumes i restes ----------
ops = []
for _ in range(6):
    a = random.randint(120, 690); b = random.randint(105, 299)
    s = a + b
    ops.append(q('Calcula la suma:' + columna(a, b, '+'), opts4(str(s), [str(s - 10), str(s + 10), str(s - 100), str(s + 1)]), str(s),
                 '%d + %d = <b>%d</b>. <i>Recorda portar-ne una quan passes de 9.</i>' % (a, b, s)))
for _ in range(6):
    a = random.randint(400, 950); b = random.randint(108, a - 60)
    r = a - b
    ops.append(q('Calcula la resta:' + columna(a, b, '−'), opts4(str(r), [str(r + 10), str(r - 10), str(r + 100), str(r - 1)]), str(r),
                 '%d − %d = <b>%d</b>. <i>Comprova-ho: %d + %d = %d.</i>' % (a, b, r, r, b, a)))
for c, d, u in [(2, 3, 5), (1, 4, 7), (3, 0, 6), (2, 6, 0)]:
    v = c * 100 + d * 10 + u
    ops.append(q('Quin número representen els blocs?' + blocs(c, d, u) + '<span class="h">Quadrat = centena (100) · barra = desena (10) · quadradet = unitat (1)</span>',
                 opts4(str(v), [str(c * 100 + u * 10 + d), str(c + d * 10 + u * 100), str(v + 10)]), str(v),
                 '%d centenes, %d desenes i %d unitats = <b>%d</b>.' % (c, d, u, v)))
probs = [('Maria té 245 cromos i la seua amiga li'"'"'n regala 138. Quants en té ara?', 245 + 138, [245 + 128, 245 + 148, 245 - 138]),
         ('En un partit de futbol hi havia 520 persones i se'"'"'n van anar 185. Quantes en queden?', 520 - 185, [520 - 175, 520 - 195, 520 + 185]),
         ('El col·legi té 312 xiquets i 297 xiquetes. Quants alumnes hi ha en total?', 312 + 297, [312 + 287, 312 + 307, 312 - 297]),
         ('Un llibre té 400 pàgines. Maria n'"'"'ha llegit 156. Quantes li'"'"'n falten?', 400 - 156, [400 - 146, 400 - 166, 400 + 156])]
for t, ans, wr in probs:
    ops.append(q('Problema: <span class="s">%s</span>' % E(t), opts4(str(ans), [str(w) for w in wr]), str(ans), 'La resposta és <b>%d</b>.' % ans))
random.shuffle(ops)

# ---------- 3. Diners ----------
din = []
for items in [[200, 100, 50], [500, 200, 20, 10], [1000, 500, 100, 50, 20], [100, 50, 20, 5], [2000, 1000, 200], [500, 50, 50, 10, 2]]:
    t = sum(items)
    din.append(q('Quants diners hi ha?' + diners(items), opts4(eur(t), [eur(t + 10), eur(t - 10), eur(t + 100)]), eur(t),
                 'Sumem: %s = <b>%s</b>.' % (' + '.join(eur(v) for v in sorted(items, reverse=True)), eur(t))))
for a, b in [(50, 100), (20, 10), (200, 50), (500, 200), (1000, 2000)]:
    hi = max(a, b)
    lab = lambda v: (BILL[v][0] if v in BILL else eur(v)) if v >= 100 else '%d cèntims' % v
    din.append(q('Quina val més?<span class="pair">' + diners([a]) + '<b class="vs">o</b>' + diners([b]) + '</span>', shuffled([lab(a), lab(b)]), lab(hi), 'Val més <b>%s</b>.' % lab(hi), True))
for t, ans, wr in [('Quantes monedes de 50 cèntims fan 1 euro?', '2', ['5', '10', '50']),
                   ('Quantes monedes de 10 cèntims fan 1 euro?', '10', ['5', '100', '20']),
                   ('Quantes monedes de 1 euro fan un bitllet de 5 euros?', '5', ['2', '10', '50']),
                   ('Quants cèntims té 1 euro?', '100', ['10', '50', '1000']),
                   ('Quants bitllets de 10 € necessites per a tindre 50 €?', '5', ['10', '2', '4'])]:
    din.append(q(E(t), shuffled([ans] + wr), ans, 'La resposta és <b>%s</b>.' % ans))
for t, preu, paga in [('Maria compra un llapis de colors', 135, 200), ('Compres una pilota', 760, 1000),
                      ('Compres un entrepà', 240, 500), ('Compres un conte', 1250, 2000)]:
    tor = paga - preu
    din.append(q('%s per <b>%s</b> i pagues amb <b>%s</b>. Quant et tornen?' % (E(t), eur(preu), eur(paga)), opts4(eur(tor), [eur(tor + 10), eur(tor - 10), eur(tor + 100)]), eur(tor),
                 '%s − %s = <b>%s</b>.' % (eur(paga), eur(preu), eur(tor))))
for t, a, b in [('Una samarreta costa 12 € i uns pantalons 9 €. Quant costa tot?', 1200, 900), ('Un gelat costa 2,50 € i un suc 1,20 €. Quant pagues?', 250, 120)]:
    din.append(q(E(t), opts4(eur(a + b), [eur(a + b + 100), eur(a + b - 10), eur(a + b + 10)]), eur(a + b), '%s + %s = <b>%s</b>.' % (eur(a), eur(b), eur(a + b))))
random.shuffle(din)

SEC = [('aprox', 'Aproximar', 'Per a arredonir mirem la xifra de la dreta: si és <b>0, 1, 2, 3 o 4</b> anem cap avall; si és <b>5, 6, 7, 8 o 9</b>, cap amunt. Exemple: <b>47 → 50</b>, <b>342 → 300</b>, <b>3,70 € → 4 €</b>.', apr),
       ('ops', 'Sumes i restes', 'Posa les xifres en columna: <b>unitats sota unitats</b>, desenes sota desenes. Comença sempre per la dreta (les unitats).', ops),
       ('diners', 'Diners', '<b>1 euro = 100 cèntims</b>. Monedes: 1c, 2c, 5c, 10c, 20c, 50c, 1 € i 2 €. Bitllets: 5 €, 10 €, 20 €, 50 €...', din)]

css = '''
body{margin:0;background:#fff8ec;color:#1c2a3a;font-family:"Avenir Next","Trebuchet MS",Helvetica,Arial,sans-serif;font-size:18px;line-height:1.45;-webkit-text-size-adjust:100%;counter-reset:total}
.head{background:#16325c;background:-webkit-linear-gradient(top,#0e2245,#2a5a9a);background:linear-gradient(to bottom,#0e2245,#2a5a9a);color:#fff;padding:18px 16px 14px;text-align:center}
.back{color:#fff;display:block;margin-bottom:8px;font-size:17px}
h1{margin:0 0 10px;font-size:34px;line-height:1.1}
h1 span{color:#ffc93c}
.nav a{display:inline-block;background:#ffc93c;color:#16325c;text-decoration:none;font-weight:bold;padding:10px 14px;margin:4px;border-radius:12px}
.wrap{max-width:820px;margin:0 auto;padding:10px 14px 90px}
form{counter-reset:sec;margin:0}
h2{font-size:28px;margin:28px 0 8px;color:#16325c}
.rule{background:#e6eefb;border-radius:14px;padding:10px 14px;margin:0 0 14px;font-size:17px}
.q{background:#fff;border-radius:18px;padding:14px 16px 12px;margin:0 0 14px;border:2px solid #e3e9f3}
.q input{position:absolute;left:-9999px}
.p{font-size:20px;margin-bottom:10px}
.h{display:block;font-size:15px;color:#5a6878;margin-top:4px}
.s{display:block;font-size:23px;margin-top:4px}
.fig{display:block;max-width:100%;height:auto;margin:8px 0 2px}
.pair{display:block;margin:6px 0}.pair .fig{display:inline-block;vertical-align:middle;margin:0}.vs{display:inline-block;margin:0 12px;color:#8a95a3;vertical-align:middle}
.col{font-family:"Courier New",Courier,monospace;font-size:30px;font-weight:bold;border-collapse:collapse;margin:8px 0 4px 10px}
.col td{padding:0 4px;text-align:right;white-space:pre}
.col .ln{border-top:3px solid #16325c;height:2px;padding:0}
.col .r{color:#ff6b4a}
.o label{display:inline-block;cursor:pointer;background:#fff;border:3px solid #d8e0ec;border-radius:14px;padding:10px 16px;margin:0 8px 8px 0;font-size:22px;font-weight:bold;min-width:60px;text-align:center}
.big .o label{font-size:28px;min-width:110px;padding:12px 20px}
.sol{display:none;font-size:18px;margin-top:4px}
.sol i{color:#5a6878}
.sol .y,.sol .n{display:none;margin-right:6px}
.y{color:#1f9d55}.n{color:#d63b2a}
input:checked ~ .sol{display:block}
input.ok:checked ~ .sol .y{display:inline}
input.ko:checked ~ .sol .n{display:inline}
input:checked ~ .o label.c{background:#1f9d55;border-color:#1f9d55;color:#fff}
input.ok:checked{counter-increment:sec total}
.res{background:#16325c;color:#fff;border-radius:16px;padding:14px 16px;font-size:20px;text-align:center}
.res:after{content:counter(sec);font-size:30px;font-weight:bold;color:#ffc93c;margin:0 6px}
.reset{-webkit-appearance:none;border:0;background:#ff6b4a;color:#fff;font-size:18px;font-weight:bold;padding:12px 20px;border-radius:14px;margin-top:10px;font-family:inherit}
.score{position:fixed;left:0;right:0;bottom:0;background:#16325c;color:#fff;text-align:center;padding:10px;font-size:18px;font-weight:bold}
.score:after{content:counter(total);color:#ffc93c;font-size:24px;margin-left:6px}
@media (max-width:520px){body{font-size:17px}h1{font-size:28px}.nav a{padding:8px 10px;margin:3px;font-size:15px}.q{padding:12px}.p{font-size:18px}.s{font-size:20px}.col{font-size:26px}.o label{font-size:19px;padding:8px 12px;min-width:50px}.big .o label{font-size:23px;min-width:90px;padding:10px 14px}}
'''
for i in range(4):
    css += 'input.ko:nth-of-type(%d):checked ~ .o label:nth-of-type(%d){background:#d63b2a;border-color:#d63b2a;color:#fff}\n' % (i + 1, i + 1)

tot = sum(len(s[3]) for s in SEC)
nav = ''.join('<a href="#%s">%s</a>' % (s[0], s[1]) for s in SEC)
body = ''.join('<form id="%s"><h2>%s</h2><div class="rule">%s</div>%s<div class="res">Encerts en «%s» (de %d):</div><input type="reset" class="reset" value="Esborra i torna a començar"></form>'
               % (sid, name, rule, ''.join(qs), name, len(qs)) for sid, name, rule, qs in SEC)
page = '''<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Matemàtiques · 3r de Primària</title>
<style>%s</style>
</head>
<body>
<div class="head"><a href="../index.html" class="back">&larr; Tornar a la portada</a><h1>Matemàtiques · <span>3r de Primària</span></h1><div class="nav">%s</div></div>
<div class="wrap">
<div class="rule" style="margin-top:14px">Toca la resposta correcta. Si encertes es posa <b class="y">verd</b>; si no, et diu la bona. Baix de tot vas veient els teus encerts.</div>
%s
</div>
<div class="score">Encerts totals (de %d):</div>
</body>
</html>''' % (css, nav, body, tot)
open(OUT, 'w').write(page)
print(tot)
