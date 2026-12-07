# Peces comunes dels generadors (format de preguntes sense JavaScript)
import html, random
E = html.escape
n = [0]
def T(va, es):
    """Text bilingüe (HTML ja segur): es mostra el valencià o el castellà segons el botó d'idioma."""
    return '<span class="va">%s</span><span class="es">%s</span>' % (va, es)

def lab(o):
    return T(E(o[0]), E(o[1])) if isinstance(o, tuple) else E(o)

def q(prompt, opts, correct, sol, big=False):
    n[0] += 1; k = 'q%d' % n[0]
    ins = ''.join('<input type="radio" name="%s" id="%s%d" class="%s">' % (k, k, i, 'ok' if o == correct else 'ko') for i, o in enumerate(opts))
    lbs = ''.join('<label for="%s%d"%s>%s</label>' % (k, i, ' class="c"' if o == correct else '', lab(o)) for i, o in enumerate(opts))
    return '<div class="q%s">%s<div class="p">%s</div><div class="o">%s</div><div class="sol"><b class="y">%s</b><b class="n">%s</b> %s</div></div>' % (
        ' big' if big else '', ins, prompt, lbs, T('Molt bé!', '¡Muy bien!'), T('Quasi!', '¡Casi!'), sol)

def shuffled(a):
    a = list(a); random.shuffle(a); return a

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
.reset{-webkit-appearance:none;cursor:pointer;border:0;background:#ff6b4a;color:#fff;font-size:18px;font-weight:bold;padding:12px 20px;border-radius:14px;margin-top:10px;font-family:inherit}
.score{position:fixed;left:0;right:0;bottom:0;background:#16325c;color:#fff;text-align:center;padding:10px;font-size:18px;font-weight:bold}
.score:after{content:counter(total);color:#ffc93c;font-size:24px;margin-left:6px}
@media (max-width:520px){body{font-size:17px}h1{font-size:28px}.nav a{padding:8px 10px;margin:3px;font-size:15px}.q{padding:12px}.p{font-size:18px}.s{font-size:20px}.col{font-size:26px}.o label{font-size:19px;padding:8px 12px;min-width:50px}.big .o label{font-size:23px;min-width:90px;padding:10px 14px}}
'''
css += '''.es{display:none}
#lang:checked ~ * .es{display:inline}
#lang:checked ~ * .va{display:none}
#lang{position:absolute;left:-9999px}
.langbtn{display:inline-block;cursor:pointer;background:#fff;color:#16325c;font-weight:bold;font-size:15px;padding:7px 14px;border-radius:30px;margin:0 0 10px;border:2px solid #ffc93c}
.langbtn:before{content:"A/a ";color:#ff6b4a}
.head{padding-bottom:16px}
.bar{position:-webkit-sticky;position:sticky;top:0;z-index:20;background:#16325c;padding:8px 10px 6px;-webkit-box-shadow:0 3px 10px rgba(0,0,0,.25);box-shadow:0 3px 10px rgba(0,0,0,.25)}
.bar .top{overflow:hidden;max-width:820px;margin:0 auto}
.bar .back{float:left;display:inline-block;color:#fff;font-weight:bold;font-size:16px;padding:7px 4px;margin:0;text-decoration:none}
.bar .langbtn{float:right;margin:0}
.bar .nav{white-space:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch;text-align:center;margin-top:6px;padding-bottom:2px}
.bar .nav a{padding:7px 12px;margin:2px 3px;font-size:15px}
.anchor{display:block;position:relative;top:-120px;visibility:hidden}
@media (min-width:700px){.bar .nav{white-space:normal}}
button.reset{-webkit-appearance:none}
'''
for i in range(4):
    css += 'input.ko:nth-of-type(%d):checked ~ .o label:nth-of-type(%d){background:#d63b2a;border-color:#d63b2a;color:#fff}\n' % (i + 1, i + 1)


def pagina(title, h1, SEC, out, intro='', lang='va'):
    """SEC: llista de (id, (nom_va, nom_es), (regla_va, regla_es), preguntes). lang: idioma inicial de la pàgina."""
    tot = sum(len(x[3]) for x in SEC)
    nav = ''.join('<a href="#%s">%s</a>' % (x[0], T(*x[1])) for x in SEC)
    body = ''.join('<span class="anchor" id="%s"></span><form><h2>%s</h2><div class="rule">%s</div>%s<div class="res">%s</div><button type="reset" class="reset">%s</button></form>'
                   % (sid, T(*name), T(*rule), ''.join(qs), T('Encerts en «%s» (de %d):' % (name[0], len(qs)), 'Aciertos en «%s» (de %d):' % (name[1], len(qs))),
                      T('Esborra i torna a començar', 'Borrar y volver a empezar')) for sid, name, rule, qs in SEC)
    page = """<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta http-equiv="Cache-Control" content="no-cache">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>%s</style>
</head>
<body>
<input type="checkbox" id="lang"%s>
<div class="head"><h1>%s</h1></div>
<div class="bar"><div class="top"><a href="../?v=202612071301" class="back">%s</a><label for="lang" class="langbtn">%s</label></div><div class="nav">%s</div></div>
<div class="wrap">
<div class="rule" style="margin-top:14px">%s%s</div>
%s
</div>
<div class="score">%s</div>
</body>
</html>""" % (title, css, ' checked' if lang == 'es' else '', h1, T('&larr; Portada', '&larr; Portada'), T('Castellano', 'Valencià'), nav,
              T('Toca la resposta correcta. Si encertes es posa <b class="y">verd</b>; si no, et diu la bona. Baix de tot vas veient els teus encerts.',
                'Toca la respuesta correcta. Si aciertas se pone <b class="y">verde</b>; si no, te dice la buena. Abajo del todo vas viendo tus aciertos.'),
              intro, body, tot and T('Encerts totals (de %d):' % tot, 'Aciertos totales (de %d):' % tot))
    open(out, 'w').write(page)
    return tot
