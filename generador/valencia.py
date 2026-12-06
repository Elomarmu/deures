import random, html
random.seed(7)
E=html.escape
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

n=[0]
def q(prompt,opts,correct,sol,big=False):
    n[0]+=1;k='q%d'%n[0]
    ins=''.join('<input type="radio" name="%s" id="%s%d" class="%s">'%(k,k,i,'ok' if o==correct else 'ko') for i,o in enumerate(opts))
    lbs=''.join('<label for="%s%d"%s>%s</label>'%(k,i,' class="c"' if o==correct else '',E(o)) for i,o in enumerate(opts))
    return '<div class="q%s">%s<div class="p">%s</div><div class="o">%s</div><div class="sol">%s</div></div>'%(' big' if big else '',ins,prompt,lbs,sol)
def letter(d,opts):
    emo,w,a,full,hint,note=d
    word=E(w).replace('_','<u>?</u>')
    p='<span class="w">%s%s</span><span class="h">Pista: %s</span>'%(('<span class="e">%s</span> '%emo) if emo else '',word,E(hint))
    return q(p,opts,a,'<b class="y">Molt bé!</b><b class="n">Quasi!</b> S\'escriu <b>%s</b>.%s'%(E(full),(' <i>%s</i>'%E(note)) if note else ''),True)
def pair(L,label):
    out=[]
    for p in L:
        r=random.random()<.5;w,a=(p[1],p[0]) if r else p
        pool=[x for pp in L if pp!=p for x in pp];random.shuffle(pool)
        o=[a]+pool[:3];random.shuffle(o)
        out.append(q('Quin és el %s de <span class="w">%s</span>?'%(label,E(w)),o,a,'<b class="y">Molt bé!</b><b class="n">Quasi!</b> %s → <b>%s</b>'%(E(w),E(a))))
    random.shuffle(out);return out
SEC=[]
bv=[letter(d,['b','v']) for d in BV];random.shuffle(bv)
SEC.append(('bv','B o V','En valencià, algunes paraules no s\'escriuen com en castellà: <b>cavall, advocat, prova, avorrit</b> van amb <b>v</b>, i <b>mòbil</b> va amb <b>b</b>.',bv))
rr=[letter(d,['r','rr']) for d in RR];random.shuffle(rr)
SEC.append(('rr','R o RR','A principi de paraula, sempre <b>r</b> (rata). Entre vocals: so suau → <b>r</b> (pera); so fort → <b>rr</b> (terra).',rr))
adj=[]
for s,a in FIND:
    adj.append(q('Quin és l\'adjectiu? <span class="s">%s</span>'%E(s),s.rstrip('.').split(' '),a,'<b class="y">Molt bé!</b><b class="n">Quasi!</b> L\'adjectiu és <b>%s</b>: diu com és el nom.'%E(a)))
for s,b,a,o in FEM:
    oo=[a]+o;random.shuffle(oo)
    adj.append(q('Posa «%s» en femení: <span class="s">%s</span>'%(E(b),E(s)),oo,a,'<b class="y">Molt bé!</b><b class="n">Quasi!</b> %s'%E(s.replace('___',a))))
for w in WHICH:
    oo=w[:];random.shuffle(oo)
    adj.append(q('Quina paraula és un adjectiu?',oo,w[0],'<b class="y">Molt bé!</b><b class="n">Quasi!</b> <b>%s</b> és l\'adjectiu: diu com és una cosa.'%E(w[0])))
random.shuffle(adj)
SEC.append(('adj','Adjectius','L\'adjectiu diu <b>com és</b> una cosa (gran, blau, content). Canvia si el nom és femení o plural: <b>gat negre → gata negra</b>.',adj))
SEC.append(('sin','Sinònims','Paraules que volen dir <b>el mateix</b>: petit = menut.',pair(SIN,'sinònim')))
SEC.append(('ant','Antònims','Paraules que volen dir <b>el contrari</b>: alt ↔ baix.',pair(ANT,'antònim')))

css='''
body{margin:0;background:#fff8e6;color:#1d2b2a;font-family:"Trebuchet MS",Helvetica,Arial,sans-serif;font-size:18px;line-height:1.45;-webkit-text-size-adjust:100%;counter-reset:total}
.head{background:#0f5c5a;color:#fff;padding:18px 16px 14px;text-align:center}
.back{color:#fff;display:block;margin-bottom:8px;font-size:17px}
h1{margin:0 0 10px;font-size:34px;line-height:1.1}
h1 span{color:#ffc93c}
.nav a{display:inline-block;background:#ffc93c;color:#1d2b2a;text-decoration:none;font-weight:bold;padding:10px 14px;margin:4px;border-radius:12px}
.wrap{max-width:820px;margin:0 auto;padding:10px 14px 90px}
form{counter-reset:sec;margin:0}
h2{font-size:28px;margin:28px 0 8px;color:#0f5c5a}
.rule{background:#f1ead6;border-radius:14px;padding:10px 14px;margin:0 0 14px;font-size:17px}
.q{background:#fff;border-radius:18px;padding:14px 16px 12px;margin:0 0 14px;border:2px solid #efe6cf}
.q input{position:absolute;left:-9999px}
.p{font-size:20px;margin-bottom:10px}
.w{font-size:34px;font-weight:bold;letter-spacing:1px;display:inline-block;margin-right:8px}
.e{font-size:38px}
.h{display:block;font-size:16px;color:#5b6b69}
.s{display:block;font-size:24px;margin-top:4px}
u{text-decoration:none;color:#ff6b4a;border-bottom:4px solid #ff6b4a;padding:0 4px}
.o label{display:inline-block;cursor:pointer;background:#fff;border:3px solid #e2d8bd;border-radius:14px;padding:10px 16px;margin:0 8px 8px 0;font-size:22px;font-weight:bold;min-width:60px;text-align:center}
.big .o label{font-size:34px;min-width:110px;padding:14px 20px}
.sol{display:none;font-size:18px;margin-top:4px}
.sol i{color:#5b6b69}
.sol .y,.sol .n{display:none;margin-right:6px}
.y{color:#1f9d55}.n{color:#d63b2a}
input:checked ~ .sol{display:block}
input.ok:checked ~ .sol .y{display:inline}
input.ko:checked ~ .sol .n{display:inline}
input:checked ~ .o label.c{background:#1f9d55;border-color:#1f9d55;color:#fff}
input.ok:checked{counter-increment:sec total}
.res{background:#0f5c5a;color:#fff;border-radius:16px;padding:14px 16px;font-size:20px;text-align:center}
.res:after{content:counter(sec);font-size:30px;font-weight:bold;color:#ffc93c;margin:0 6px}
.res .tot{display:block}
.reset{-webkit-appearance:none;border:0;background:#ff6b4a;color:#fff;font-size:18px;font-weight:bold;padding:12px 20px;border-radius:14px;margin-top:10px;font-family:inherit}
.score{position:fixed;left:0;right:0;bottom:0;background:#0f5c5a;color:#fff;text-align:center;padding:10px;font-size:18px;font-weight:bold}
@media (max-width:520px){body{font-size:17px}h1{font-size:28px}.nav a{padding:8px 10px;margin:3px;font-size:15px}.q{padding:12px}.p{font-size:18px}.w{font-size:28px}.e{font-size:30px}.s{font-size:20px}.o label{font-size:19px;padding:8px 12px;min-width:50px}.big .o label{font-size:28px;min-width:90px;padding:12px 16px}}
.score:after{content:counter(total);color:#ffc93c;font-size:24px;margin-left:6px}
'''
# red mark for chosen wrong option, by position
for i in range(4):
    css+='input.ko:nth-of-type(%d):checked ~ .o label:nth-of-type(%d){background:#d63b2a;border-color:#d63b2a;color:#fff}\n'%(i+1,i+1)
tot=sum(len(s[3]) for s in SEC)
nav=''.join('<a href="#%s">%s</a>'%(s[0],s[1]) for s in SEC)
body=''
for sid,name,rule,qs in SEC:
    body+='<form id="%s"><h2>%s</h2><div class="rule">%s</div>%s<div class="res">Encerts en «%s» (de %d):</div><input type="reset" class="reset" value="Esborra i torna a començar"></form>'%(sid,name,rule,''.join(qs),name,len(qs))
page='''<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Repassem el valencià</title>
<style>%s</style>
</head>
<body>
<div class="head"><a href="../index.html" class="back">&larr; Tornar a la portada</a><h1>Llengua · <span>3r de Primària</span></h1><div class="nav">%s</div></div>
<div class="wrap">
<div class="rule" style="margin-top:14px">Toca la resposta correcta. Si encertes es posa <b class="y">verd</b>; si no, et diu la bona. Baix de tot vas veient els teus encerts.</div>
%s
</div>
<div class="score">Encerts totals (de %d):</div>
</body>
</html>'''%(css,nav,body,tot)
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','3-primaria','llengua.html'),'w').write(page)
print(tot)
