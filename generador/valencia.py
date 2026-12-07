# Genera 3-primaria/llengua.html: Valencià (HTML + CSS, sense JavaScript)
# El botó d'idioma tradueix instruccions i pistes, mai les paraules que s'han d'aprendre.
import os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from comu import q, E, T, shuffled, pagina
random.seed(7)
OUT = os.path.join(os.path.dirname(__file__), '..', '3-primaria', 'llengua.html')

BV=[('🐴','ca_all','v','cavall','Animal que galopa','En castellà «caballo», en valencià amb v!'),
('🐄','_aca','v','vaca','Ens dona llet',''),('🐂','_ou','b','bou','El mascle de la vaca',''),
('📚','lli_re','b','llibre','El llegim a l\'escola',''),('🚲','_icicleta','b','bicicleta','Té dues rodes i pedals',''),
('💃','_all','b','ball','Moure\'s amb la música',''),('','_ent','v','vent','Aire que bufa fort',''),
('🚢','_aixell','v','vaixell','Navega per la mar',''),('👴','a_i','v','avi','El pare del pare o de la mare',''),
('📱','mò_il','b','mòbil','Telèfon de butxaca','En castellà «móvil», en valencià amb b!'),
('💙','_lau','b','blau','Color del cel',''),('💚','_erd','v','verd','Color de l\'herba',''),
('❤️','_ermell','v','vermell','Color de la maduixa',''),
('','ad_ocat','v','advocat','Treballa als jutjats','En castellà «abogado», en valencià amb v!'),
('','a_orrit','v','avorrit','Quan no tens res a fer','En castellà «aburrido», en valencià amb v!'),
('📝','pro_a','v','prova','Un examen','En castellà «prueba», en valencià amb v!'),
('👄','lla_is','v','llavis','Els tenim a la boca','En castellà «labios», en valencià amb v!'),
('🌳','ar_re','b','arbre','Té tronc, branques i fulles',''),('👜','_ossa','b','bossa','Hi portem coses',''),
('🐝','a_ella','b','abella','Fa mel',''),('✈️','a_ió','v','avió','Vola pel cel',''),
('','go_ern','v','govern','Mana en un país','En castellà «gobierno», en valencià amb v!'),
('⛵','_ela','v','vela','La porten els barcs',''),('👢','_ota','b','bota','Sabata alta',''),
('🎻','_iolí','v','violí','Instrument amb arc',''),('','_eure','b','beure','Prendre aigua','')]
R1='A principi de paraula sempre una sola r.';R2='Entre vocals, so suau: una r.';R3='Entre vocals, so fort: rr.'
RR=[('🐀','_ata','r','rata','Animal amb cua llarga',R1),('🌹','_osa','r','rosa','Flor amb espines',R1),
('','_abosa','r','rabosa','Animal astut',R1),('📻','_àdio','r','ràdio','S\'hi escolta música',R1),
('','_iu','r','riu','Aigua que baixa de la muntanya',R1),
('🍐','pe_a','r','pera','Fruita',R2),('','ca_a','r','cara','Ulls, nas i boca',R2),('⏰','ho_a','r','hora','El rellotge ens la diu',R2),
('💺','cadi_a','r','cadira','Per a seure',R2),('🍊','ta_onja','r','taronja','Fruita valenciana',R2),('🐌','ca_agol','r','caragol','Porta la casa a l\'esquena',R2),
('🌍','te_a','rr','terra','El planeta on vivim',R3),('🗼','to_e','rr','torre','Edifici molt alt',R3),
('🏫','pissa_a','rr','pissarra','On escriu la mestra',R3),('','ca_er','rr','carrer','Per on passen els cotxes',R3),
('🍚','a_òs','rr','arròs','Per a fer paella',R3),('🎸','guita_a','rr','guitarra','Instrument de cordes',R3),
('🏃','có_er','rr','córrer','Anar molt de pressa',R3),('','se_a','rr','serra','Moltes muntanyes juntes',R3),('🔩','fe_o','rr','ferro','Metall molt dur',R3)]
FIND=[('El gos petit dorm.','petit'),('La meua casa és gran.','gran'),('Tinc una motxilla blava.','blava'),
('Les flors són boniques.','boniques'),('La sopa està calenta.','calenta'),('Un gat negre salta.','negre'),
('Aquest llibre és divertit.','divertit'),('La xiqueta està contenta.','contenta')]
FEM=[('La torre és molt ___.','alt','alta',['alt','altes']),('Porte una camisa ___.','blanc','blanca',['blanc','blanques']),
('La flor és ___.','groc','groga',['groca','grocs']),('Tinc una bicicleta ___.','nou','nova',['noua','nous']),
('La casa de l\'avi és molt ___.','vell','vella',['vell','velles']),('La mar està ___.','blau','blava',['blaua','blaus']),
('L\'aigua està molt ___.','fred','freda',['freta','freds']),('Tinc una pilota ___.','gros','grossa',['grosa','gros'])]
WHICH=[['alegre','taula','córrer'],['ràpid','cotxe','menjar'],['dolç','pastís','dormir'],['valent','cavaller','lluitar']]
SIN=[('content','alegre'),('petit','menut'),('xiquet','nen'),('ràpid','veloç'),('gran','enorme'),('parlar','xarrar'),
('treball','faena'),('cansat','esgotat'),('bonic','preciós'),('començar','iniciar'),('acabar','finalitzar'),('por','temor')]
ANT=[('alt','baix'),('gran','xicotet'),('fred','calent'),('obrir','tancar'),('dia','nit'),('content','trist'),('ràpid','lent'),
('ple','buit'),('net','brut'),('nou','vell'),('entrar','eixir'),('pujar','baixar'),('fort','feble'),('riure','plorar')]


ES = {"Color de l'herba": 'Color de la hierba', "El llegim a l'escola": 'Lo leemos en el cole', "Moure's amb la música": 'Moverse con la música',
      "Porta la casa a l'esquena": 'Lleva la casa a cuestas', "S'hi escolta música": 'Se escucha música', 'Aigua que baixa de la muntanya': 'Agua que baja de la montaña',
      'Aire que bufa fort': 'Aire que sopla fuerte', 'Anar molt de pressa': 'Ir muy deprisa', 'Animal amb cua llarga': 'Animal con cola larga', 'Animal astut': 'Animal astuto',
      'Animal que galopa': 'Animal que galopa', 'Color de la maduixa': 'Color de la fresa', 'Color del cel': 'Color del cielo', 'Edifici molt alt': 'Edificio muy alto',
      'El mascle de la vaca': 'El macho de la vaca', 'El pare del pare o de la mare': 'El padre del padre o de la madre', 'El planeta on vivim': 'El planeta donde vivimos',
      'El rellotge ens la diu': 'El reloj nos la dice', 'Els tenim a la boca': 'Los tenemos en la boca', 'Ens dona llet': 'Nos da leche', 'Fa mel': 'Hace miel',
      'Flor amb espines': 'Flor con espinas', 'Fruita valenciana': 'Fruta valenciana', 'Fruita': 'Fruta', 'Hi portem coses': 'Llevamos cosas dentro',
      'Instrument amb arc': 'Instrumento con arco', 'Instrument de cordes': 'Instrumento de cuerdas', 'La porten els barcs': 'La llevan los barcos', 'Mana en un país': 'Manda en un país',
      'Metall molt dur': 'Metal muy duro', 'Moltes muntanyes juntes': 'Muchas montañas juntas', 'Navega per la mar': 'Navega por el mar', 'On escriu la mestra': 'Donde escribe la maestra',
      'Per a fer paella': 'Para hacer paella', 'Per a seure': 'Para sentarse', 'Per on passen els cotxes': 'Por donde pasan los coches', 'Prendre aigua': 'Tomar agua',
      'Quan no tens res a fer': 'Cuando no tienes nada que hacer', 'Sabata alta': 'Zapato alto', 'Telèfon de butxaca': 'Teléfono de bolsillo', 'Treballa als jutjats': 'Trabaja en los juzgados',
      'Té dues rodes i pedals': 'Tiene dos ruedas y pedales', 'Té tronc, branques i fulles': 'Tiene tronco, ramas y hojas', 'Ulls, nas i boca': 'Ojos, nariz y boca', 'Un examen': 'Un examen', 'Vola pel cel': 'Vuela por el cielo',
      'A principi de paraula sempre una sola r.': 'Al principio de palabra siempre una sola r.', 'Entre vocals, so suau: una r.': 'Entre vocales, sonido suave: una r.',
      'Entre vocals, so fort: rr.': 'Entre vocales, sonido fuerte: rr.'}
def es_note(n):
    if n.startswith('En castellà'):
        return n.replace('En castellà', 'En castellano').replace('en valencià amb', 'en valenciano con')
    return ES.get(n, n)

def letter(d, opts):
    emo, w, a, full, hint, note = d
    word = E(w).replace('_', '<u>?</u>')
    p = '<span class="w">%s%s</span><span class="h">%s</span>' % (('<span class="e">%s</span> ' % emo) if emo else '', word, T('Pista: ' + E(hint), 'Pista: ' + E(ES.get(hint, hint))))
    nt = (' <i>%s</i>' % T(E(note), E(es_note(note)))) if note else ''
    return q(p, opts, a, T('S\'escriu <b>%s</b>.' % E(full), 'Se escribe <b>%s</b>.' % E(full)) + nt, True)

def pair(L, va, es):
    out = []
    for p in L:
        r = random.random() < .5; w, a = (p[1], p[0]) if r else p
        pool = [x for pp in L if pp != p for x in pp]; random.shuffle(pool)
        o = [a] + pool[:3]; random.shuffle(o)
        out.append(q(T('Quin és el %s de <span class="w">%s</span>?' % (va, E(w)), '¿Cuál es el %s de <span class="w">%s</span>?' % (es, E(w))), o, a, '%s → <b>%s</b>' % (E(w), E(a))))
    random.shuffle(out); return out

bv = [letter(d, ['b', 'v']) for d in BV]; random.shuffle(bv)
rr = [letter(d, ['r', 'rr']) for d in RR]; random.shuffle(rr)
adj = []
for s, a in FIND:
    adj.append(q(T('Quin és l\'adjectiu?', '¿Cuál es el adjetivo?') + ' <span class="s">%s</span>' % E(s), s.rstrip('.').split(' '), a,
                 T('L\'adjectiu és <b>%s</b>: diu com és el nom.' % E(a), 'El adjetivo es <b>%s</b>: dice cómo es el nombre.' % E(a))))
for s, b, a, o in FEM:
    oo = [a] + o; random.shuffle(oo)
    adj.append(q(T('Posa «%s» en femení:' % E(b), 'Pon «%s» en femenino:' % E(b)) + ' <span class="s">%s</span>' % E(s), oo, a, E(s.replace('___', a))))
for w in WHICH:
    oo = w[:]; random.shuffle(oo)
    adj.append(q(T('Quina paraula és un adjectiu?', '¿Qué palabra es un adjetivo?'), oo, w[0],
                 T('<b>%s</b> és l\'adjectiu: diu com és una cosa.' % E(w[0]), '<b>%s</b> es el adjetivo: dice cómo es una cosa.' % E(w[0]))))
random.shuffle(adj)

SEC = [('bv', ('B o V', 'B o V'),
        ('En valencià, algunes paraules no s\'escriuen com en castellà: <b>cavall, advocat, prova, avorrit</b> van amb <b>v</b>, i <b>mòbil</b> va amb <b>b</b>.',
         'En valenciano, algunas palabras no se escriben como en castellano: <b>cavall, advocat, prova, avorrit</b> van con <b>v</b>, y <b>mòbil</b> va con <b>b</b>.'), bv),
       ('rr', ('R o RR', 'R o RR'),
        ('A principi de paraula, sempre <b>r</b> (rata). Entre vocals: so suau → <b>r</b> (pera); so fort → <b>rr</b> (terra).',
         'Al principio de palabra, siempre <b>r</b> (rata). Entre vocales: sonido suave → <b>r</b> (pera); sonido fuerte → <b>rr</b> (terra).'), rr),
       ('adj', ('Adjectius', 'Adjetivos'),
        ('L\'adjectiu diu <b>com és</b> una cosa (gran, blau, content). Canvia si el nom és femení o plural: <b>gat negre → gata negra</b>.',
         'El adjetivo dice <b>cómo es</b> una cosa (gran, blau, content). Cambia si el nombre es femenino o plural: <b>gat negre → gata negra</b>.'), adj),
       ('sin', ('Sinònims', 'Sinónimos'), ('Paraules que volen dir <b>el mateix</b>: petit = menut.', 'Palabras que significan <b>lo mismo</b>: petit = menut.'), pair(SIN, 'sinònim', 'sinónimo')),
       ('ant', ('Antònims', 'Antónimos'), ('Paraules que volen dir <b>el contrari</b>: alt ↔ baix.', 'Palabras que significan <b>lo contrario</b>: alt ↔ baix.'), pair(ANT, 'antònim', 'antónimo'))]

import comu
comu.css += '''.w{font-size:34px;font-weight:bold;letter-spacing:1px;display:inline-block;margin-right:8px}
.e{font-size:38px}
u{text-decoration:none;color:#ff6b4a;border-bottom:4px solid #ff6b4a;padding:0 4px}
.big .o label{font-size:34px;min-width:110px;padding:14px 20px}
@media (max-width:520px){.w{font-size:28px}.e{font-size:30px}.big .o label{font-size:28px;min-width:90px;padding:12px 16px}}
'''
print(pagina('Llengua · 3r de Primària', T('Llengua · <span>3r de Primària</span>', 'Lengua (valenciano) · <span>3º de Primaria</span>'), SEC, OUT))
