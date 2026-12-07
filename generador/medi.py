# Genera 3-primaria/medi.html: Coneixement del Medi, les plantes (HTML + CSS, sense JavaScript)
import os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from comu import q, E, T, shuffled, pagina
random.seed(5)
OUT = os.path.join(os.path.dirname(__file__), '..', '3-primaria', 'medi.html')

def num(x, y, t):
    return '<circle cx="%d" cy="%d" r="13" fill="#ff6b4a" stroke="#fff" stroke-width="2"/><text x="%d" y="%d" font-size="15" font-weight="bold" text-anchor="middle" fill="#fff">%s</text>' % (x, y, x, y + 5, t)

# Dibuix d'una planta amb les parts numerades
PLANTA = ('<svg class="fig" viewBox="0 0 320 300" width="320" height="300" xmlns="http://www.w3.org/2000/svg">'
  '<rect x="0" y="0" width="320" height="190" fill="#e6f2ff"/><rect x="0" y="190" width="320" height="110" fill="#c8a27a"/>'
  # arrels
  '<g stroke="#8a5a2b" stroke-width="4" fill="none" stroke-linecap="round"><path d="M160 190 Q150 225 128 255"/><path d="M160 190 Q172 230 196 262"/><path d="M160 192 L160 270"/><path d="M146 222 Q130 228 118 226"/><path d="M174 226 Q190 232 204 228"/></g>'
  # tija
  '<path d="M160 190 C158 150 164 110 160 62" stroke="#3f9b4b" stroke-width="8" fill="none"/>'
  '<path d="M161 120 Q190 110 214 116" stroke="#3f9b4b" stroke-width="5" fill="none"/>'
  # fulles
  '<path d="M160 150 Q118 128 96 146 Q120 168 160 150z" fill="#4caf50" stroke="#2e7d32" stroke-width="2"/>'
  '<path d="M161 100 Q200 78 226 92 Q200 116 161 100z" fill="#4caf50" stroke="#2e7d32" stroke-width="2"/>'
  # flor
  '<g transform="translate(160 50)"><circle cx="0" cy="-20" r="13" fill="#ff8fb1"/><circle cx="19" cy="-6" r="13" fill="#ff8fb1"/><circle cx="12" cy="16" r="13" fill="#ff8fb1"/><circle cx="-12" cy="16" r="13" fill="#ff8fb1"/><circle cx="-19" cy="-6" r="13" fill="#ff8fb1"/><circle r="10" fill="#ffc93c"/></g>'
  # fruit
  '<circle cx="218" cy="134" r="15" fill="#e8463a"/><path d="M216 119 q4 -6 10 -4" stroke="#3f9b4b" stroke-width="3" fill="none"/>'
  # llavors a terra
  '<ellipse cx="262" cy="200" rx="8" ry="5" fill="#6b4a2b"/><ellipse cx="280" cy="206" rx="8" ry="5" fill="#6b4a2b"/>'
  + num(132, 30, 'A') + num(80, 146, 'B') + num(186, 176, 'C') + num(100, 262, 'D') + num(246, 134, 'E') + num(296, 186, 'F') +
  '</svg>')
PARTS = {'A': 'flor', 'B': 'fulla', 'C': 'tija', 'D': 'arrel', 'E': 'fruit', 'F': 'llavor'}

# Dibuix de la fotosíntesi amb fletxes amb lletres
FOTO = ('<svg class="fig" viewBox="0 0 320 250" width="320" height="250" xmlns="http://www.w3.org/2000/svg">'
  '<rect x="0" y="0" width="320" height="200" fill="#e6f2ff"/><rect x="0" y="200" width="320" height="50" fill="#c8a27a"/>'
  '<circle cx="42" cy="40" r="24" fill="#ffc93c"/>'
  '<path d="M160 200 V120" stroke="#3f9b4b" stroke-width="7"/>'
  '<path d="M160 125 Q110 85 120 60 Q170 70 160 125z" fill="#4caf50" stroke="#2e7d32" stroke-width="2"/>'
  '<path d="M162 140 Q215 110 240 128 Q210 160 162 140z" fill="#4caf50" stroke="#2e7d32" stroke-width="2"/>'
  '<g stroke="#8a5a2b" stroke-width="4" fill="none"><path d="M160 200 Q150 220 136 238"/><path d="M160 200 Q172 222 186 240"/></g>'
  '<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#16325c"/></marker></defs>'
  '<g stroke="#16325c" stroke-width="3" fill="none" marker-end="url(#ar)">'
  '<path d="M66 54 L118 76"/>'          # A: llum
  '<path d="M290 70 L236 112"/>'        # B: diòxid de carboni entra
  '<path d="M120 112 L62 150"/>'        # C: oxigen ix
  '<path d="M176 232 Q190 190 172 152"/>'  # D: aigua i sals minerals pugen
  '</g>'
  + num(86, 44, 'A') + num(282, 104, 'B') + num(78, 118, 'C') + num(204, 200, 'D') +
  '</svg>')

VF = [('Vertader', 'Verdadero'), ('Fals', 'Falso')]
def vf(va, es, ok, sva, ses):
    return q(T(E(va), E(es)), VF, VF[0] if ok else VF[1], T(sva, ses), True)
def Q(va, es, opts, correct, sva, ses, big=False):
    return q(T(va, es), opts, correct, T(sva, ses), big)

# ---------- 1. Parts de la planta ----------
P = {'A': ('flor', 'flor'), 'B': ('fulla', 'hoja'), 'C': ('tija', 'tallo'), 'D': ('arrel', 'raíz'), 'E': ('fruit', 'fruto'), 'F': ('llavor', 'semilla')}
PV = list(P.values())
def popts(a):
    return shuffled([a] + random.sample([v for v in PV if v != a], 3))
parts = []
for k in shuffled(list(P)):
    a = P[k]
    parts.append(q(T('Mira el dibuix. Com es diu la part <b>%s</b>?' % k, 'Mira el dibujo. ¿Cómo se llama la parte <b>%s</b>?' % k) + PLANTA, popts(a), a,
                   T('La part %s és <b>%s</b>.' % (k, a[0]), 'La parte %s es <b>%s</b>.' % (k, a[1]))))
func = [('Quina part absorbeix l\'aigua i les sals minerals de la terra?', '¿Qué parte absorbe el agua y las sales minerales de la tierra?', 'D', 'L\'<b>arrel</b> absorbeix l\'aigua i subjecta la planta a la terra.', 'La <b>raíz</b> absorbe el agua y sujeta la planta a la tierra.'),
        ('Quina part subjecta la planta a la terra?', '¿Qué parte sujeta la planta a la tierra?', 'D', 'L\'<b>arrel</b>.', 'La <b>raíz</b>.'),
        ('Quina part porta l\'aigua de les arrels fins a les fulles?', '¿Qué parte lleva el agua de las raíces hasta las hojas?', 'C', 'La <b>tija</b> sosté la planta i porta la saba.', 'El <b>tallo</b> sostiene la planta y lleva la savia.'),
        ('On fa la planta el seu aliment (la fotosíntesi)?', '¿Dónde fabrica la planta su alimento (la fotosíntesis)?', 'B', 'A les <b>fulles</b>, que són verdes per la clorofil·la.', 'En las <b>hojas</b>, que son verdes por la clorofila.'),
        ('Quina part serveix perquè la planta es reproduïsca?', '¿Qué parte sirve para que la planta se reproduzca?', 'A', 'La <b>flor</b>.', 'La <b>flor</b>.'),
        ('Quina part protegeix les llavors?', '¿Qué parte protege las semillas?', 'E', 'El <b>fruit</b> guarda i protegeix les llavors.', 'El <b>fruto</b> guarda y protege las semillas.'),
        ('D\'on naix una planta nova?', '¿De dónde nace una planta nueva?', 'F', 'D\'una <b>llavor</b>.', 'De una <b>semilla</b>.')]
for va, es, k, sva, ses in func:
    parts.append(Q(E(va), E(es), popts(P[k]), P[k], sva, ses))
random.shuffle(parts)

# ---------- 2. Tipus de plantes ----------
AR, AB, HE = ('arbre', 'árbol'), ('arbust', 'arbusto'), ('herba', 'hierba')
TT = [AR, AB, HE]
tipus = [Q('Quin tipus de planta és?<span class="s">Té un <b>tronc</b> llarg, dur i gruixut, i les branques comencen a dalt.</span>', '¿Qué tipo de planta es?<span class="s">Tiene un <b>tronco</b> largo, duro y grueso, y las ramas empiezan arriba.</span>', TT, AR, 'És un <b>arbre</b>.', 'Es un <b>árbol</b>.'),
         Q('Quin tipus de planta és?<span class="s">Té <b>diverses tiges dures</b> que ixen des de baix i no és molt alta.</span>', '¿Qué tipo de planta es?<span class="s">Tiene <b>varios tallos duros</b> que salen desde abajo y no es muy alta.</span>', TT, AB, 'És un <b>arbust</b>.', 'Es un <b>arbusto</b>.'),
         Q('Quin tipus de planta és?<span class="s">Té la tija <b>tova, prima i verda</b>, i és baixeta.</span>', '¿Qué tipo de planta es?<span class="s">Tiene el tallo <b>blando, fino y verde</b>, y es bajita.</span>', TT, HE, 'És una <b>herba</b>.', 'Es una <b>hierba</b>.')]
for va, es, t in [('El pi', 'El pino', AR), ('El taronger', 'El naranjo', AR), ('L\'olivera', 'El olivo', AR), ('El romer', 'El romero', AB), ('El rosal', 'El rosal', AB),
                  ('La gespa', 'El césped', HE), ('El julivert', 'El perejil', HE), ('La margarida', 'La margarita', HE)]:
    tipus.append(Q('<b>%s</b> és un arbre, un arbust o una herba?' % E(va), '¿<b>%s</b> es un árbol, un arbusto o una hierba?' % E(es), TT, t,
                   '%s és %s <b>%s</b>.' % (E(va), 'una' if t == HE else 'un', t[0]), '%s es %s <b>%s</b>.' % (E(es), 'una' if t == HE else 'un', t[1])))
tipus += [Q('Quina d\'aquestes plantes <b>no</b> té flors?', '¿Cuál de estas plantas <b>no</b> tiene flores?', shuffled([('la falguera', 'el helecho'), ('el rosal', 'el rosal'), ('el taronger', 'el naranjo'), ('la margarida', 'la margarita')]), ('la falguera', 'el helecho'),
            'La <b>falguera</b> (i la molsa) no tenen flors.', 'El <b>helecho</b> (y el musgo) no tienen flores.'),
          vf('Les plantes de fulla caduca perden les fulles a la tardor.', 'Las plantas de hoja caduca pierden las hojas en otoño.', True,
             'Sí: les de <b>fulla caduca</b> les perden a la tardor; les de <b>fulla perenne</b> les tenen tot l\'any.', 'Sí: las de <b>hoja caduca</b> las pierden en otoño; las de <b>hoja perenne</b> las tienen todo el año.'),
          vf('El pi perd totes les fulles a l\'hivern.', 'El pino pierde todas las hojas en invierno.', False, 'El pi és de <b>fulla perenne</b>: té fulles tot l\'any.', 'El pino es de <b>hoja perenne</b>: tiene hojas todo el año.'),
          vf('Un arbust és més alt que un arbre.', 'Un arbusto es más alto que un árbol.', False, 'Normalment l\'<b>arbre</b> és més alt que l\'arbust.', 'Normalmente el <b>árbol</b> es más alto que el arbusto.')]
random.shuffle(tipus)

# ---------- 3. La fotosíntesi ----------
FL = {'A': ('la llum del sol', 'la luz del sol'), 'B': ('diòxid de carboni', 'dióxido de carbono'), 'C': ('oxigen', 'oxígeno'), 'D': ('aigua i sals minerals', 'agua y sales minerales')}
foto = []
for k, va, es in [('A', 'Què arriba a la fulla per la fletxa <b>A</b>?', '¿Qué llega a la hoja por la flecha <b>A</b>?'),
                  ('B', 'Què <b>entra</b> a la fulla des de l\'aire per la fletxa <b>B</b>?', '¿Qué <b>entra</b> en la hoja desde el aire por la flecha <b>B</b>?'),
                  ('C', 'Què <b>ix</b> de la fulla cap a l\'aire per la fletxa <b>C</b>?', '¿Qué <b>sale</b> de la hoja hacia el aire por la flecha <b>C</b>?'),
                  ('D', 'Què puja des de les arrels per la fletxa <b>D</b>?', '¿Qué sube desde las raíces por la flecha <b>D</b>?')]:
    foto.append(q(T(va, es) + FOTO, shuffled(list(FL.values())), FL[k], T('Per la fletxa %s: <b>%s</b>.' % (k, FL[k][0]), 'Por la flecha %s: <b>%s</b>.' % (k, FL[k][1]))))
o1 = ('Com la planta fabrica el seu aliment', 'Cómo la planta fabrica su alimento')
foto += [Q('Què és la fotosíntesi?', '¿Qué es la fotosíntesis?', shuffled([o1, ('Com la planta beu aigua', 'Cómo la planta bebe agua'), ('Com naixen les flors', 'Cómo nacen las flores'), ('Com cauen les fulles', 'Cómo caen las hojas')]), o1,
           'Les plantes <b>fabriquen el seu propi aliment</b> amb la llum del sol.', 'Las plantas <b>fabrican su propio alimento</b> con la luz del sol.'),
         Q('En quina part de la planta es fa la fotosíntesi?', '¿En qué parte de la planta se hace la fotosíntesis?', shuffled([('a les fulles', 'en las hojas'), ('a les arrels', 'en las raíces'), ('al fruit', 'en el fruto'), ('a la llavor', 'en la semilla')]), ('a les fulles', 'en las hojas'),
           'A les <b>fulles</b>.', 'En las <b>hojas</b>.'),
         Q('Per què les fulles són verdes?', '¿Por qué las hojas son verdes?', shuffled([('per la clorofil·la', 'por la clorofila'), ('per l\'aigua', 'por el agua'), ('per l\'oxigen', 'por el oxígeno'), ('per la terra', 'por la tierra')]), ('per la clorofil·la', 'por la clorofila'),
           'Per la <b>clorofil·la</b>, que capta la llum del sol.', 'Por la <b>clorofila</b>, que capta la luz del sol.'),
         Q('Quin gas que respirem les persones ens donen les plantes?', '¿Qué gas que respiramos las personas nos dan las plantas?', shuffled([FL['C'], FL['B'], ('fum', 'humo'), ('vapor', 'vapor')]), FL['C'],
           'Les plantes alliberen <b>oxigen</b>.', 'Las plantas liberan <b>oxígeno</b>.'),
         vf('Les plantes necessiten la llum del sol per a fer la fotosíntesi.', 'Las plantas necesitan la luz del sol para hacer la fotosíntesis.', True, 'Sense <b>llum</b> no hi ha fotosíntesi.', 'Sin <b>luz</b> no hay fotosíntesis.'),
         vf('Les plantes mengen terra per a créixer.', 'Las plantas comen tierra para crecer.', False,
            'Les plantes <b>fabriquen el seu aliment</b> amb llum, aigua, sals minerals i diòxid de carboni.', 'Las plantas <b>fabrican su alimento</b> con luz, agua, sales minerales y dióxido de carbono.'),
         vf('Una planta tancada en un armari fosc estarà ben sana.', 'Una planta encerrada en un armario oscuro estará muy sana.', False,
            'Sense llum no pot fer la fotosíntesi i es pansirà.', 'Sin luz no puede hacer la fotosíntesis y se marchitará.')]
random.shuffle(foto)

# ---------- 4. El procés de cultiu ----------
PAS = [('preparar la terra', 'preparar la tierra'), ('sembrar les llavors', 'sembrar las semillas'), ('regar', 'regar'), ('cuidar les plantes', 'cuidar las plantas'), ('collir', 'cosechar')]
def steps(L):
    return '<span class="steps">' + ''.join('<span class="st"><b>%d</b> %s</span>' % (i + 1, T(E(a), E(b))) for i, (a, b) in enumerate(L)) + '</span>'
seq = steps(PAS)
ORD = ('terra → sembrar → regar → cuidar → collir', 'tierra → sembrar → regar → cuidar → cosechar')
cult = [Q('Quin és el <b>primer</b> pas per a cultivar?', '¿Cuál es el <b>primer</b> paso para cultivar?', shuffled(PAS[:4]), PAS[0], 'Primer cal <b>preparar la terra</b> (llaurar-la i adobar-la).', 'Primero hay que <b>preparar la tierra</b> (ararla y abonarla).'),
        Q('Quin és l\'<b>últim</b> pas?', '¿Cuál es el <b>último</b> paso?', shuffled(PAS[1:]), PAS[4], 'L\'últim pas és <b>collir</b> (fer la collita).', 'El último paso es <b>cosechar</b> (hacer la cosecha).'),
        Q('Què fem <b>després</b> de preparar la terra?', '¿Qué hacemos <b>después</b> de preparar la tierra?', shuffled(PAS[1:]), PAS[1], 'Després <b>sembrem les llavors</b>.', 'Después <b>sembramos las semillas</b>.'),
        Q('Què fem <b>just després</b> de sembrar?', '¿Qué hacemos <b>justo después</b> de sembrar?', shuffled([PAS[2], PAS[4], PAS[0], ('menjar els fruits', 'comer los frutos')]), PAS[2], 'Després de sembrar cal <b>regar</b>.', 'Después de sembrar hay que <b>regar</b>.'),
        Q('Què fem <b>abans</b> de collir?', '¿Qué hacemos <b>antes</b> de cosechar?', shuffled([PAS[3], PAS[1], PAS[0], ('comprar llavors', 'comprar semillas')]), PAS[3], 'Abans de collir, <b>cuidem les plantes</b> mentre creixen.', 'Antes de cosechar, <b>cuidamos las plantas</b> mientras crecen.'),
        Q('Quin és l\'ordre correcte?', '¿Cuál es el orden correcto?', shuffled([ORD, ('sembrar → terra → collir → regar → cuidar', 'sembrar → tierra → cosechar → regar → cuidar'), ('regar → collir → sembrar → terra → cuidar', 'regar → cosechar → sembrar → tierra → cuidar'), ('collir → cuidar → regar → sembrar → terra', 'cosechar → cuidar → regar → sembrar → tierra')]), ORD,
          'L\'ordre és:' + seq, 'El orden es:' + seq),
        Q('Què vol dir <b>sembrar</b>?', '¿Qué significa <b>sembrar</b>?', shuffled([('posar les llavors a la terra', 'poner las semillas en la tierra'), ('arreplegar els fruits', 'recoger los frutos'), ('tallar les branques', 'cortar las ramas'), ('llevar l\'aigua', 'quitar el agua')]), ('posar les llavors a la terra', 'poner las semillas en la tierra'),
          '<b>Sembrar</b> és posar les llavors a la terra.', '<b>Sembrar</b> es poner las semillas en la tierra.'),
        Q('Què vol dir <b>collir</b>?', '¿Qué significa <b>cosechar</b> (collir)?', shuffled([('arreplegar els fruits quan estan madurs', 'recoger los frutos cuando están maduros'), ('posar llavors', 'poner semillas'), ('llaurar la terra', 'arar la tierra'), ('regar molt', 'regar mucho')]), ('arreplegar els fruits quan estan madurs', 'recoger los frutos cuando están maduros'),
          '<b>Collir</b> és arreplegar els fruits o les verdures quan estan a punt.', '<b>Cosechar</b> es recoger los frutos o las verduras cuando están a punto.'),
        Q('Què fem quan <b>cuidem</b> les plantes?', '¿Qué hacemos cuando <b>cuidamos</b> las plantas?', shuffled([('llevar les males herbes i posar adob', 'quitar las malas hierbas y poner abono'), ('arrancar les plantes', 'arrancar las plantas'), ('tapar-les perquè no els done el sol', 'taparlas para que no les dé el sol'), ('no regar-les mai', 'no regarlas nunca')]), ('llevar les males herbes i posar adob', 'quitar las malas hierbas y poner abono'),
          'Cuidar és <b>llevar les males herbes, adobar</b> i protegir-les de les plagues.', 'Cuidar es <b>quitar las malas hierbas, abonar</b> y protegerlas de las plagas.'),
        vf('Primer collim i després sembrem.', 'Primero cosechamos y después sembramos.', False, 'Al revés: primer <b>sembrem</b> i, quan la planta ha crescut, <b>collim</b>.', 'Al revés: primero <b>sembramos</b> y, cuando la planta ha crecido, <b>cosechamos</b>.')]
random.shuffle(cult)

# ---------- 5. La reproducció ----------
REP = [('flor', 'flor'), ('pol·linització', 'polinización'), ('fruit amb llavors', 'fruto con semillas'), ('dispersió de les llavors', 'dispersión de las semillas'), ('germinació', 'germinación')]
repseq = steps(REP)
RO = ('flor → pol·linització → fruit → dispersió → germinació', 'flor → polinización → fruto → dispersión → germinación')
rep = [Q('Quina part de la planta serveix per a reproduir-se?', '¿Qué parte de la planta sirve para reproducirse?', shuffled([('la flor', 'la flor'), ('l\'arrel', 'la raíz'), ('la tija', 'el tallo'), ('la fulla', 'la hoja')]), ('la flor', 'la flor'), 'La <b>flor</b>.', 'La <b>flor</b>.'),
       Q('Qui porta el pol·len d\'una flor a una altra?', '¿Quién lleva el polen de una flor a otra?', shuffled([('els insectes i el vent', 'los insectos y el viento'), ('les arrels', 'las raíces'), ('la pluja de la nit', 'la lluvia de la noche'), ('els peixos', 'los peces')]), ('els insectes i el vent', 'los insectos y el viento'),
         'Els <b>insectes</b> (com les abelles) i el <b>vent</b>: és la <b>pol·linització</b>.', 'Los <b>insectos</b> (como las abejas) y el <b>viento</b>: es la <b>polinización</b>.'),
       Q('Després de la pol·linització, la flor es transforma en…', 'Después de la polinización, la flor se transforma en…', shuffled([('fruit', 'fruto'), ('arrel', 'raíz'), ('tija', 'tallo'), ('terra', 'tierra')]), ('fruit', 'fruto'),
         'La flor es transforma en <b>fruit</b>, que porta les llavors dins.', 'La flor se transforma en <b>fruto</b>, que lleva las semillas dentro.'),
       Q('Com es diu quan una llavor comença a créixer i ix una planteta?', '¿Cómo se llama cuando una semilla empieza a crecer y sale una plantita?', shuffled([REP[4], ('collita', 'cosecha'), ('fotosíntesi', 'fotosíntesis'), REP[1]]), REP[4], 'És la <b>germinació</b>.', 'Es la <b>germinación</b>.'),
       Q('Què necessita una llavor per a germinar?', '¿Qué necesita una semilla para germinar?', shuffled([('aigua i calor', 'agua y calor'), ('neu i gel', 'nieve y hielo'), ('foscor i sequera', 'oscuridad y sequía'), ('sal i vent', 'sal y viento')]), ('aigua i calor', 'agua y calor'),
         'Necessita <b>aigua</b>, <b>calor</b> i aire.', 'Necesita <b>agua</b>, <b>calor</b> y aire.'),
       Q('Com viatgen les llavors lluny de la planta?', '¿Cómo viajan las semillas lejos de la planta?', shuffled([('amb el vent, els animals o l\'aigua', 'con el viento, los animales o el agua'), ('caminant', 'caminando'), ('amb les arrels', 'con las raíces'), ('no es mouen mai', 'no se mueven nunca')]), ('amb el vent, els animals o l\'aigua', 'con el viento, los animales o el agua'),
         'Amb el <b>vent</b>, els <b>animals</b> o l\'<b>aigua</b>: és la <b>dispersió</b>.', 'Con el <b>viento</b>, los <b>animales</b> o el <b>agua</b>: es la <b>dispersión</b>.'),
       Q('Quin és l\'ordre correcte?', '¿Cuál es el orden correcto?', shuffled([RO, ('germinació → fruit → flor → pol·linització → dispersió', 'germinación → fruto → flor → polinización → dispersión'), ('fruit → flor → germinació → dispersió → pol·linització', 'fruto → flor → germinación → dispersión → polinización'), ('dispersió → germinació → pol·linització → fruit → flor', 'dispersión → germinación → polinización → fruto → flor')]), RO,
         'L\'ordre és:' + repseq, 'El orden es:' + repseq),
       Q('Quin insecte ajuda molt a la pol·linització?', '¿Qué insecto ayuda mucho a la polinización?', shuffled([('l\'abella', 'la abeja'), ('la formiga', 'la hormiga'), ('el mosquit', 'el mosquito'), ('la panerola', 'la cucaracha')]), ('l\'abella', 'la abeja'),
         'L\'<b>abella</b> porta el pol·len quan va de flor en flor.', 'La <b>abeja</b> lleva el polen cuando va de flor en flor.'),
       vf('Algunes plantes poden nàixer d\'un tros de tija o d\'un bulb, sense llavors.', 'Algunas plantas pueden nacer de un trozo de tallo o de un bulbo, sin semillas.', True,
          'Sí: per exemple la <b>creïlla</b>, la <b>ceba</b> o un <b>esqueix</b> de tija.', 'Sí: por ejemplo la <b>patata</b>, la <b>cebolla</b> o un <b>esqueje</b> de tallo.'),
       vf('Les llavors estan dins de l\'arrel.', 'Las semillas están dentro de la raíz.', False, 'Les llavors estan dins del <b>fruit</b>.', 'Las semillas están dentro del <b>fruto</b>.')]
random.shuffle(rep)

SEC = [('parts', ('Parts de la planta', 'Partes de la planta'),
        ('Les parts de la planta són: <b>arrel</b> (absorbeix aigua i subjecta), <b>tija</b> (sosté i porta la saba), <b>fulles</b> (fan l\'aliment), <b>flor</b> (reproducció), <b>fruit</b> (protegeix les llavors) i <b>llavor</b> (naix una planta nova).',
         'Las partes de la planta son: <b>raíz</b> (absorbe agua y sujeta), <b>tallo</b> (sostiene y lleva la savia), <b>hojas</b> (fabrican el alimento), <b>flor</b> (reproducción), <b>fruto</b> (protege las semillas) y <b>semilla</b> (nace una planta nueva).'), parts),
       ('tipus', ('Tipus de plantes', 'Tipos de plantas'),
        ('<b>Arbre</b>: un tronc dur i alt. <b>Arbust</b>: diverses tiges dures des de baix, mida mitjana. <b>Herba</b>: tija tova i verda, baixeta. Hi ha plantes <b>amb flor</b> i <b>sense flor</b> (falgueres i molses), i de <b>fulla caduca</b> o <b>perenne</b>.',
         '<b>Árbol</b>: un tronco duro y alto. <b>Arbusto</b>: varios tallos duros desde abajo, tamaño mediano. <b>Hierba</b>: tallo blando y verde, bajita. Hay plantas <b>con flor</b> y <b>sin flor</b> (helechos y musgos), y de <b>hoja caduca</b> o <b>perenne</b>.'), tipus),
       ('foto', ('La fotosíntesi', 'La fotosíntesis'),
        ('A les <b>fulles</b>, amb la <b>llum del sol</b>, l\'<b>aigua i sals minerals</b> que pugen de les arrels i el <b>diòxid de carboni</b> de l\'aire, la planta fabrica el seu <b>aliment</b> i deixa anar <b>oxigen</b>.',
         'En las <b>hojas</b>, con la <b>luz del sol</b>, el <b>agua y sales minerales</b> que suben de las raíces y el <b>dióxido de carbono</b> del aire, la planta fabrica su <b>alimento</b> y suelta <b>oxígeno</b>.'), foto),
       ('cultiu', ('El cultiu', 'El cultivo'), ('Els passos per a cultivar:' + seq, 'Los pasos para cultivar:' + seq), cult),
       ('repro', ('La reproducció', 'La reproducción'), ('Com es reprodueixen les plantes amb flor:' + repseq, 'Cómo se reproducen las plantas con flor:' + repseq), rep)]

import comu
comu.css += '.steps{display:block;margin-top:6px}.st{display:inline-block;background:#fff;border:2px solid #b9d3f0;border-radius:12px;padding:5px 10px;margin:3px 4px 3px 0;font-size:16px}.st b{color:#ff6b4a;margin-right:4px}\n.big .o label{font-size:24px}\n'
print(pagina('Coneixement del Medi · Les plantes', T('Medi · <span>Les plantes</span>', 'Medio · <span>Las plantas</span>'), SEC, OUT,
             T(' <b>Prova de medi: dilluns 14 de desembre.</b>', ' <b>Prueba de medi: lunes 14 de diciembre.</b>')))
