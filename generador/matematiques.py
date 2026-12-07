# Genera 3-primaria/matematiques.html (HTML + CSS, sense JavaScript)
import random, os, sys
sys.path.insert(0, os.path.dirname(__file__))
random.seed(11)
OUT = os.path.join(os.path.dirname(__file__), '..', '3-primaria', 'matematiques.html')

from comu import q, E, T, shuffled, pagina

def eur(c):  # cèntims -> "3,45 €"
    return ('%d,%02d €' % (c // 100, c % 100)).replace(',00 €', ' €')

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
    apr.append(q(T('Arredoneix <b>%d</b> a la <b>desena</b>:' % x, 'Redondea <b>%d</b> a la <b>decena</b>:' % x) + recta(a, 1, x), [str(down), str(up)], str(r),
                 T('%d està més a prop de <b>%d</b>.%s' % (x, r, ' <i>Si acaba en 5, anem cap amunt.</i>' if x % 10 == 5 else ''), '%d está más cerca de <b>%d</b>.%s' % (x, r, ' <i>Si acaba en 5, vamos hacia arriba.</i>' if x % 10 == 5 else '')), True))
for x in random.sample([v for v in range(110, 990) if v % 100 and v % 10 == 0], 2) + random.sample([v for v in range(101, 999) if v % 100 and v % 10], 4):
    a = x // 100 * 100; down, up = a, a + 100; r = up if x % 100 >= 50 else down
    apr.append(q(T('Arredoneix <b>%d</b> a la <b>centena</b>:' % x, 'Redondea <b>%d</b> a la <b>centena</b>:' % x) + recta(a, 10, x), [str(down), str(up)], str(r),
                 T('Mirem les desenes: %d està més a prop de <b>%d</b>.' % (x, r), 'Miramos las decenas: %d está más cerca de <b>%d</b>.' % (x, r)), True))
for c in [340, 780, 1250, 960, 2510]:
    lo, hi = c // 100 * 100, c // 100 * 100 + 100; r = hi if c % 100 >= 50 else lo
    apr.append(q(T('Arredoneix <b>%s</b> a l\'<b>euro</b> (la unitat) més pròxim:' % eur(c), 'Redondea <b>%s</b> al <b>euro</b> (la unidad) más cercano:' % eur(c)), [eur(lo), eur(hi)], eur(r),
                 T('Si els cèntims són 50 o més, anem cap amunt: <b>%s</b>.' % eur(r), 'Si los céntimos son 50 o más, vamos hacia arriba: <b>%s</b>.' % eur(r)), True))
for (a, b) in [(38, 41), (196, 213), (52, 29)]:
    ra, rb = int(round(a / 10.0 + 1e-9)) * 10, int(round(b / 10.0 + 1e-9)) * 10
    apr.append(q(T('Fes un càlcul aproximat arredonint a la desena:', 'Haz un cálculo aproximado redondeando a la decena:') + '<span class="s">%d + %d ≈ ?</span>' % (a, b),
                 opts4(str(ra + rb), [str(ra + rb + 10), str(ra + rb - 10), str(a + b)]), str(ra + rb),
                 T('%d ≈ %d i %d ≈ %d, per tant %d + %d = <b>%d</b>.' % (a, ra, b, rb, ra, rb, ra + rb), '%d ≈ %d y %d ≈ %d, por tanto %d + %d = <b>%d</b>.' % (a, ra, b, rb, ra, rb, ra + rb))))
random.shuffle(apr)

# ---------- 2. Sumes i restes ----------
ops = []
for _ in range(6):
    a = random.randint(120, 690); b = random.randint(105, 299)
    s = a + b
    ops.append(q(T('Calcula la suma:', 'Calcula la suma:') + columna(a, b, '+'), opts4(str(s), [str(s - 10), str(s + 10), str(s - 100), str(s + 1)]), str(s),
                 T('%d + %d = <b>%d</b>. <i>Recorda portar-ne una quan passes de 9.</i>' % (a, b, s), '%d + %d = <b>%d</b>. <i>Recuerda llevarte una cuando pasas de 9.</i>' % (a, b, s))))
for _ in range(6):
    a = random.randint(400, 950); b = random.randint(108, a - 60)
    r = a - b
    ops.append(q(T('Calcula la resta:', 'Calcula la resta:') + columna(a, b, '−'), opts4(str(r), [str(r + 10), str(r - 10), str(r + 100), str(r - 1)]), str(r),
                 T('%d − %d = <b>%d</b>. <i>Comprova-ho: %d + %d = %d.</i>' % (a, b, r, r, b, a), '%d − %d = <b>%d</b>. <i>Compruébalo: %d + %d = %d.</i>' % (a, b, r, r, b, a))))
for c, d, u in [(2, 3, 5), (1, 4, 7), (3, 0, 6), (2, 6, 0)]:
    v = c * 100 + d * 10 + u
    ops.append(q(T('Quin número representen els blocs?', '¿Qué número representan los bloques?') + blocs(c, d, u) + '<span class="h">' + T('Quadrat = centena (100) · barra = desena (10) · quadradet = unitat (1)', 'Cuadrado = centena (100) · barra = decena (10) · cuadradito = unidad (1)') + '</span>',
                 opts4(str(v), [str(c * 100 + u * 10 + d), str(c + d * 10 + u * 100), str(v + 10)]), str(v),
                 T('%d centenes, %d desenes i %d unitats = <b>%d</b>.' % (c, d, u, v), '%d centenas, %d decenas y %d unidades = <b>%d</b>.' % (c, d, u, v))))
probs = [(('Maria té 245 cromos i la seua amiga li\'n regala 138. Quants en té ara?', 'María tiene 245 cromos y su amiga le regala 138. ¿Cuántos tiene ahora?'), 245 + 138, [245 + 128, 245 + 148, 245 - 138]),
         (('En un partit de futbol hi havia 520 persones i se\'n van anar 185. Quantes en queden?', 'En un partido de fútbol había 520 personas y se fueron 185. ¿Cuántas quedan?'), 520 - 185, [520 - 175, 520 - 195, 520 + 185]),
         (('El col·legi té 312 xiquets i 297 xiquetes. Quants alumnes hi ha en total?', 'El colegio tiene 312 niños y 297 niñas. ¿Cuántos alumnos hay en total?'), 312 + 297, [312 + 287, 312 + 307, 312 - 297]),
         (('Un llibre té 400 pàgines. Maria n\'ha llegit 156. Quantes li\'n falten?', 'Un libro tiene 400 páginas. María ha leído 156. ¿Cuántas le faltan?'), 400 - 156, [400 - 146, 400 - 166, 400 + 156])]
for (va, es), ans, wr in probs:
    ops.append(q(T('Problema:', 'Problema:') + '<span class="s">' + T(E(va), E(es)) + '</span>', opts4(str(ans), [str(w) for w in wr]), str(ans), T('La resposta és <b>%d</b>.' % ans, 'La respuesta es <b>%d</b>.' % ans)))
random.shuffle(ops)

# ---------- 3. Diners ----------
din = []
for items in [[200, 100, 50], [500, 200, 20, 10], [1000, 500, 100, 50, 20], [100, 50, 20, 5], [2000, 1000, 200], [500, 50, 50, 10, 2]]:
    t = sum(items); suma = ' + '.join(eur(v) for v in sorted(items, reverse=True))
    din.append(q(T('Quants diners hi ha?', '¿Cuánto dinero hay?') + diners(items), opts4(eur(t), [eur(t + 10), eur(t - 10), eur(t + 100)]), eur(t),
                 T('Sumem: %s = <b>%s</b>.' % (suma, eur(t)), 'Sumamos: %s = <b>%s</b>.' % (suma, eur(t)))))
def nom(v):
    if v in BILL: return BILL[v][0]
    if v >= 100: return eur(v)
    return ('%d cèntims' % v, '%d céntimos' % v)
def txt(o, i): return o[i] if isinstance(o, tuple) else o
for a, b in [(50, 100), (20, 10), (200, 50), (500, 200), (1000, 2000)]:
    hi = nom(max(a, b))
    din.append(q(T('Quina val més?', '¿Cuál vale más?') + '<span class="pair">' + diners([a]) + '<b class="vs">' + T('o', 'o') + '</b>' + diners([b]) + '</span>', shuffled([nom(a), nom(b)]), hi,
                 T('Val més <b>%s</b>.' % txt(hi, 0), 'Vale más <b>%s</b>.' % txt(hi, 1)), True))
for va, es, ans, wr in [('Quantes monedes de 50 cèntims fan 1 euro?', '¿Cuántas monedas de 50 céntimos hacen 1 euro?', '2', ['5', '10', '50']),
                        ('Quantes monedes de 10 cèntims fan 1 euro?', '¿Cuántas monedas de 10 céntimos hacen 1 euro?', '10', ['5', '100', '20']),
                        ('Quantes monedes de 1 euro fan un bitllet de 5 euros?', '¿Cuántas monedas de 1 euro hacen un billete de 5 euros?', '5', ['2', '10', '50']),
                        ('Quants cèntims té 1 euro?', '¿Cuántos céntimos tiene 1 euro?', '100', ['10', '50', '1000']),
                        ('Quants bitllets de 10 € necessites per a tindre 50 €?', '¿Cuántos billetes de 10 € necesitas para tener 50 €?', '5', ['10', '2', '4'])]:
    din.append(q(T(E(va), E(es)), shuffled([ans] + wr), ans, T('La resposta és <b>%s</b>.' % ans, 'La respuesta es <b>%s</b>.' % ans)))
for (va, es), preu, paga in [(('Maria compra uns llapis de colors', 'María compra unos lápices de colores'), 135, 200), (('Compres una pilota', 'Compras una pelota'), 760, 1000),
                             (('Compres un entrepà', 'Compras un bocadillo'), 240, 500), (('Compres un conte', 'Compras un cuento'), 1250, 2000)]:
    tor = paga - preu
    din.append(q(T('%s per <b>%s</b> i pagues amb <b>%s</b>. Quant et tornen?' % (E(va), eur(preu), eur(paga)), '%s por <b>%s</b> y pagas con <b>%s</b>. ¿Cuánto te devuelven?' % (E(es), eur(preu), eur(paga))),
                 opts4(eur(tor), [eur(tor + 10), eur(tor - 10), eur(tor + 100)]), eur(tor), '%s − %s = <b>%s</b>.' % (eur(paga), eur(preu), eur(tor))))
for va, es, a, b in [('Una samarreta costa 12 € i uns pantalons 9 €. Quant costa tot?', 'Una camiseta cuesta 12 € y unos pantalones 9 €. ¿Cuánto cuesta todo?', 1200, 900),
                     ('Un gelat costa 2,50 € i un suc 1,20 €. Quant pagues?', 'Un helado cuesta 2,50 € y un zumo 1,20 €. ¿Cuánto pagas?', 250, 120)]:
    din.append(q(T(E(va), E(es)), opts4(eur(a + b), [eur(a + b + 100), eur(a + b - 10), eur(a + b + 10)]), eur(a + b), '%s + %s = <b>%s</b>.' % (eur(a), eur(b), eur(a + b))))
random.shuffle(din)

SEC = [('aprox', ('Aproximar', 'Aproximar'),
        ('Per a arredonir mirem la xifra de la dreta: si és <b>0, 1, 2, 3 o 4</b> anem cap avall; si és <b>5, 6, 7, 8 o 9</b>, cap amunt. Exemple: <b>47 → 50</b>, <b>342 → 300</b>, <b>3,70 € → 4 €</b>.',
         'Para redondear miramos la cifra de la derecha: si es <b>0, 1, 2, 3 o 4</b> vamos hacia abajo; si es <b>5, 6, 7, 8 o 9</b>, hacia arriba. Ejemplo: <b>47 → 50</b>, <b>342 → 300</b>, <b>3,70 € → 4 €</b>.'), apr),
       ('ops', ('Sumes i restes', 'Sumas y restas'),
        ('Posa les xifres en columna: <b>unitats sota unitats</b>, desenes sota desenes. Comença sempre per la dreta (les unitats).',
         'Pon las cifras en columna: <b>unidades debajo de unidades</b>, decenas debajo de decenas. Empieza siempre por la derecha (las unidades).'), ops),
       ('diners', ('Diners', 'Dinero'),
        ('<b>1 euro = 100 cèntims</b>. Monedes: 1c, 2c, 5c, 10c, 20c, 50c, 1 € i 2 €. Bitllets: 5 €, 10 €, 20 €, 50 €...',
         '<b>1 euro = 100 céntimos</b>. Monedas: 1c, 2c, 5c, 10c, 20c, 50c, 1 € y 2 €. Billetes: 5 €, 10 €, 20 €, 50 €...'), din)]

import comu
comu.css += """.fig{display:block;max-width:100%;height:auto;margin:8px 0 2px}
.col{font-family:"Courier New",Courier,monospace;font-size:30px;font-weight:bold;border-collapse:collapse;margin:8px 0 4px 10px}
.col td{padding:0 4px;text-align:right;white-space:pre}
.col .ln{border-top:3px solid #16325c;height:2px;padding:0}
.col .r{color:#ff6b4a}
.pair{display:block;margin:6px 0}.pair .fig{display:inline-block;vertical-align:middle;margin:0}.vs{display:inline-block;margin:0 12px;color:#8a95a3;vertical-align:middle}
@media (max-width:520px){.col{font-size:26px}}
"""
print(pagina('Matemàtiques · 3r de Primària', T('Matemàtiques · <span>3r de Primària</span>', 'Matemáticas · <span>3º de Primaria</span>'), SEC, OUT))
