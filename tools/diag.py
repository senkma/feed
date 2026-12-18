import os,math
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img','k')
BG='#0f1a26';INK='#e9f1f6';MUT='#8fa3b3';W,H=800,560
def svg(name,body,title):
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter,Helvetica,Arial,sans-serif">
<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker>
<marker id="aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{INK}"/></marker></defs>
<rect width="{W}" height="{H}" rx="0" fill="{BG}"/>
<text x="32" y="46" fill="{INK}" font-size="26" font-weight="700">{title}</text>
{body}</svg>'''
    open(os.path.join(OUT,name+'.svg'),'w').write(s)
def t(x,y,s,c=INK,size=17,anchor='start',w='400'): return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" text-anchor="{anchor}" font-weight="{w}">{s}</text>'
def ln(x1,y1,x2,y2,c=INK,w=2,arrow=False,dash=None):
    m=' marker-end="url(#a)"' if arrow else ''
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{m}{d}/>'
def pth(d,c=INK,w=2,fill='none',arrow=False,dash=None,op=1):
    m=' marker-end="url(#a)"' if arrow else ''
    ds=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" opacity="{op}"{m}{ds}/>'
def rc(x,y,w,h,f,op=1,rx=0,st='none'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{op}" rx="{rx}" stroke="{st}"/>'
B='#5aa9ff';C='#5fd9ea';O='#f2a54a';R='#ff6f6f';G='#3fd3a2';V='#b18cff';Y='#ffd166';ICE='#cfe9f5';ROCK='#4b5563';SEA='#1d4e89'

# 1 vrstvy atmosféry
b=''
lay=[(90,'Troposféra','0–12 km · teplota klesá ~6,5 °C/km · počasí',B),(190,'Stratosféra','12–50 km · teplota roste (ozon pohlcuje UV)',G),(290,'Mezosféra','50–85 km · teplota klesá, až −90 °C',V),(390,'Termosféra','nad 85 km · teplota roste, polární záře',O)]
ys=[500,400,300,200,100]
for i,(yy,n,d,c) in enumerate(lay):
    y0=ys[i+1];y1=ys[i]
    b+=rc(32,y0,440,y1-y0,c,0.13)+t(48,y0+40,n,c,20,'start','700')+t(48,y0+66,d,MUT,15)
for y,l in [(400,'tropopauza'),(300,'stratopauza'),(200,'mezopauza')]: b+=ln(32,y,770,y,MUT,1,dash='5 5')+t(476,y-6,l,MUT,13)
b+=ln(560,520,560,80,MUT,1.5,True)+t(570,92,'výška',MUT,14)
b+=pth('M610 500 L690 400 L640 400 L740 300 L620 220 L600 200 L700 100',R,3.5)
b+=t(700,530,'teplota →',MUT,14,'end')
svg('atmosfera-vrstvy',b,'Vertikální členění atmosféry')

# 2 adiabaticky gradient
b=''
b+=pth('M120 510 L120 90',MUT,1.5)+pth('M120 510 L760 510',MUT,1.5)+t(130,100,'výška',MUT,14)+t(750,535,'teplota',MUT,14,'end')
b+=pth('M640 500 L240 140',O,4)+t(560,400,'suchoadiabatický',O,17,'start','700')+t(560,422,'−1 °C / 100 m',O,16)
b+=pth('M451 330 L360 110',B,4)+t(350,250,'nasyceně adiabatický',B,17,'end','700')+t(350,272,'−0,5 až −0,7 °C / 100 m',B,16,'end')
b+=ln(130,330,760,330,MUT,1,dash='6 6')+t(140,322,'kondenzační hladina (vznik oblaku)',INK,15)
b+='<ellipse cx="451" cy="318" rx="50" ry="20" fill="#cfd8e3" opacity=".85"/>'
b+=t(130,480,'Nenasycený vzduch stoupá a ochlazuje se o 1 °C na 100 m.',INK,15)+t(130,500,'Po nasycení uvolňuje kondenzace latentní teplo → chladne pomaleji.',INK,15)
svg('adiabaticky-gradient',b,'Adiabatický gradient')

# 3 inverze
b=''
b+=pth('M0 520 L140 300 L260 470 L540 470 L660 290 L800 520Z',ROCK,0,ROCK)
b+=rc(140,380,520,90,'#8fa3b3',0.35)+t(400,430,'studený vzduch a smog v kotlině',INK,16,'middle','700')
b+=rc(0,250,800,40,O,0.25)+t(400,276,'inverzní vrstva – teplota s výškou ROSTE',O,17,'middle','700')
b+=t(400,180,'teplejší vzduch nahoře',INK,16,'middle')
b+=pth('M700 240 L700 80',MUT,1.5)+pth('M730 380 L700 290 L760 250 L735 90',R,3.5)+t(690,90,'výška',MUT,13,'end')
b+=t(32,540,'Noční vyzařování ochladí povrch → nejstudenější vzduch stéká do údolí a drží se pod teplejší vrstvou.',MUT,14)
svg('inverze',b,'Teplotní inverze')

# 4 fohn
b=''
b+=pth('M60 500 L300 500 L420 150 L540 500 L760 500 Z',ROCK,0,ROCK)
b+=pth('M80 470 C200 460 260 300 330 230',B,4,arrow=True)+pth('M450 190 C520 300 600 440 760 460',O,4,arrow=True)
b+='<ellipse cx="330" cy="215" rx="90" ry="38" fill="#cfd8e3" opacity=".95"/><ellipse cx="380" cy="175" rx="70" ry="30" fill="#cfd8e3" opacity=".95"/>'
for x in range(270,360,18): b+=ln(x,255,x-8,300,B,2)
b+=t(40,300,'návětří: 10 °C',B,18,'start','700')+t(40,324,'stoupá, chladne, prší',B,15)
b+=t(560,300,'závětří: 18 °C',O,18,'start','700')+t(560,324,'klesá, otepluje se o 1 °C/100 m',O,15)
b+=t(420,130,'vrchol 2000 m',INK,15,'middle')
b+=t(32,540,'Vlhkost vypadne na návětří → na závětří přijde teplý, suchý a nárazovitý vítr.',MUT,14)
svg('fohn',b,'Föhn')

# 5 katabatic
b=''
b+=pth('M40 160 C250 170 450 300 760 470 L760 520 L40 520Z',ICE,0,ICE,op=.9)
b+=pth('M60 140 C260 150 460 280 740 440',C,4,arrow=True)+pth('M120 120 C300 130 470 240 700 380',C,3,arrow=True)
b+=pth('M780 470 L800 470 L800 520 L760 520Z',SEA,0,SEA)
b+=t(80,110,'vrchol ledového štítu: velmi studený, těžký vzduch',INK,16)
b+=t(420,500,'stéká po svahu, na pobřeží 20–30 m/s',ROCK,17,'middle','700')
b+=t(32,545,'Pohání ho gravitace: vzduch ochlazený od ledu je hustší než okolní a teče dolů jako voda.',MUT,14)
svg('katabaticky-vitr',b,'Katabatický vítr')

# 6 fronty
b=''
b+=t(32,90,'Studená fronta',B,20,'start','700')
b+=pth('M40 250 L300 250 C360 250 380 120 470 110 L470 250 Z','#2c4a6b',0,'#2c4a6b')
b+=t(120,230,'studený vzduch →',INK,16)+t(560,200,'teplý vzduch',O,16)
b+=pth('M360 200 C380 160 410 140 440 120',O,3,arrow=True)
b+='<ellipse cx="455" cy="95" rx="55" ry="34" fill="#cfd8e3"/>'+t(520,110,'kupovitá oblaka, bouřky',MUT,14)
b+=t(32,320,'Teplá fronta',R,20,'start','700')
b+=pth('M60 520 L740 520 L740 500 C560 480 300 440 60 520Z','#2c4a6b',0,'#2c4a6b')
b+=pth('M80 470 C300 440 520 400 720 370',O,3,arrow=True)
b+='<ellipse cx="640" cy="360" rx="120" ry="16" fill="#cfd8e3" opacity=".8"/><ellipse cx="420" cy="420" rx="140" ry="14" fill="#cfd8e3" opacity=".6"/>'
b+=t(100,390,'teplý vzduch klouže pozvolna nahoru',O,15)+t(500,545,'studený vzduch',INK,15)+t(560,335,'vrstevnatá oblaka, trvalý déšť',MUT,14)
svg('fronty',b,'Atmosférické fronty')

# 7 vseobecna cirkulace
b=''
cx,cy,r=300,300,220
b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#123a5c" stroke="{MUT}"/>'
for lat,l in [(0,'rovník'),(30,'30°'),(60,'60°')]:
    for sgn in ([1,-1] if lat else [1]):
        y=cy-sgn*r*math.sin(math.radians(lat));x=math.sqrt(r*r-(y-cy)**2)
        b+=ln(cx-x,y,cx+x,y,MUT,1,dash='4 4')+t(cx+x+8,y+5,l,MUT,13)
cells=[(0,30,'Hadleyova',O),(30,60,'Ferrelova',G),(60,90,'polární',C)]
for a0,a1,n,c in cells:
    y0=cy-r*math.sin(math.radians(a0));y1=cy-r*math.sin(math.radians(a1))
    b+=f'<ellipse cx="{560}" cy="{(y0+y1)/2}" rx="70" ry="{abs(y1-y0)/2-6}" fill="none" stroke="{c}" stroke-width="3"/>'+t(650,(y0+y1)/2+5,n,c,16,'start','700')
b+=t(560,cy+30,'↑ výstup, srážky',INK,13,'middle')
b+=t(40,560-20,'Pasáty (0–30°), západní větry (30–60°) a polární východní větry vznikají z těchto tří buněk.',MUT,14)
svg('vseobecna-cirkulace',b,'Všeobecná cirkulace atmosféry')

# 8 ENSO
b=''
for i,(lab,wy,cl) in enumerate([('Normální stav',0,None),('El Niño',280,None)]):
    y0=80+wy
    b+=t(32,y0+10,lab,O if i else B,20,'start','700')
    b+=rc(60,y0+120,680,80,SEA,0.9)
    b+=t(80,y0+230,'Austrálie / Indonésie',MUT,14)+t(720,y0+230,'Jižní Amerika',MUT,14,'end')
    if i==0:
        b+=rc(60,y0+120,200,80,R,0.55)+t(160,y0+165,'teplá voda',INK,15,'middle')
        b+=pth('M640 y1 L300 y1'.replace('y1',str(y0+95)),INK,3,arrow=True)+t(470,y0+85,'silné pasáty',INK,15,'middle')
        b+='<ellipse cx="160" cy="%d" rx="80" ry="28" fill="#cfd8e3"/>'%(y0+70)
        b+=t(600,y0+190,'studený upwelling',C,14,'middle')
    else:
        b+=rc(300,y0+120,440,80,R,0.55)+t(520,y0+165,'teplá voda se přesune na východ',INK,15,'middle')
        b+=pth('M500 y1 L380 y1'.replace('y1',str(y0+95)),MUT,2,arrow=True)+t(440,y0+85,'slabé pasáty',MUT,15,'middle')
        b+='<ellipse cx="660" cy="%d" rx="80" ry="26" fill="#cfd8e3"/>'%(y0+55)
svg('enso',b,'El Niño – jižní oscilace (ENSO)')

# 9 hmotova bilance + ELA
b=''
b+=pth('M40 180 C220 180 420 300 760 470 L760 520 L40 520Z',ROCK,0,ROCK)
b+=pth('M40 150 C220 150 420 260 700 440 L760 470 C420 300 220 180 40 180Z',ICE,0,ICE)
b+=ln(380,120,380,520,Y,3,dash='8 6')+t(388,140,'čára rovnováhy (ELA)',Y,16,'start','700')
b+=t(120,120,'AKUMULACE',G,20,'middle','700')+t(120,98,'sníh přibývá',G,14,'middle')
b+=t(600,320,'ABLACE',R,20,'middle','700')+t(600,342,'tání, výpar, telení',R,14,'middle')
b+=pth('M90 205 C200 215 330 270 450 330',B,3,arrow=True)+t(260,300,'tok ledu',B,15)
b+=t(32,550,'Bilance = akumulace − ablace (m w.e./rok). ELA výš → menší akumulační oblast → ledovec ubývá.',MUT,14)
svg('hmotova-bilance',b,'Hmotová bilance ledovce')

# 10 firn
b=''
st=[('čerstvý sníh','50–200 kg/m³','#ffffff'),('starý sníh','200–400 kg/m³','#e6f2f8'),('firn','400–830 kg/m³',ICE),('ledovcový led','830–917 kg/m³','#7fb8d6')]
for i,(n,dn,c) in enumerate(st):
    y=80+i*105;b+=rc(60,y,320,100,c)+t(400,y+45,n,INK,19,'start','700')+t(400,y+72,dn,MUT,16)
b+=pth('M40 90 L40 500',MUT,2,arrow=True)+t(48,70,'↓ hloubka a čas',MUT,13)
b+=t(32,540,'Sníh se slehává, přetaje a znovu zmrzne; při ~830 kg/m³ se uzavřou póry → vznikne led.',MUT,14)
svg('firn',b,'Od sněhu přes firn k ledu')

# 11 tok ledovce
b=''
b+=pth('M60 150 L740 150',MUT,1)+pth('M60 470 L740 470',ROCK,6)+t(400,500,'podloží',MUT,14,'middle')
for y,l in [(180,120),(250,110),(320,95),(390,70),(450,40)]: b+=ln(120,y,120+l*2.4,y,B,3,True)
b+=pth('M120 470 C300 460 380 300 410 180',C,3,dash='5 5')
b+=t(450,230,'deformace ledu (nejrychleji na povrchu)',INK,16)+t(450,440,'bazální klouzání (když je báze mokrá)',INK,16)
b+=t(32,545,'Rychlost = vnitřní deformace (Glenův zákon) + klouzání po bázi + deformace sedimentů pod ním.',MUT,14)
svg('tok-ledovce',b,'Jak ledovce tečou')

# 12 permafrost
b=''
b+=rc(40,110,720,30,'#3fd3a2',0.5)+t(50,100,'povrch',MUT,14)
b+=rc(40,140,720,110,'#a0714f')+t(400,200,'aktivní vrstva – v létě roztává (typicky 0,5–1 m)',INK,17,'middle','700')
b+=ln(40,250,760,250,Y,3,dash='8 6')+t(50,272,'strop permafrostu',Y,15)
b+=rc(40,280,720,200,'#3b5a74')+t(400,380,'PERMAFROST – teplota ≤ 0 °C nejméně 2 roky po sobě',INK,17,'middle','700')
b+=t(32,530,'Oteplení → aktivní vrstva se prohlubuje (na Ostrově J. Rosse sledováno na ploše CALM-S).',MUT,14)
svg('permafrost',b,'Permafrost a aktivní vrstva')

# 13 hydrologie ledovce
b=''
b+=pth('M40 170 C240 170 440 280 760 420 L760 520 L40 520Z',ROCK,0,ROCK)
b+=pth('M40 120 C240 120 440 230 720 380 L760 420 C440 280 240 170 40 170Z',ICE,0,ICE)
b+=pth('M300 175 L300 280',B,4,arrow=True)+t(310,160,'mlýn (moulin)',INK,15)
b+=pth('M180 150 C220 160 260 170 290 175',B,3,arrow=True)+t(40,100,'supraglaciální tok',B,15)
b+=pth('M300 300 C420 340 560 380 720 430',C,5,arrow=True)+t(450,395,'subglaciální kanál',C,15)
b+=pth('M720 440 C740 460 760 470 790 480',C,5)+t(640,480,'proglaciální tok',INK,14)
b+=t(32,545,'Na jaře voda teče pomalu rozptýleně; v létě se vyvine účinná síť kanálů a odtok rychle reaguje.',MUT,14)
svg('hydrologie-ledovce',b,'Odvodnění ledovce')

# 14 denni chod odtoku
b=''
b+=pth('M80 480 L760 480',MUT,1.5)+pth('M80 480 L80 90',MUT,1.5)
pts=[(80+i*6.8, 300-120*math.sin((i/100*3*2*math.pi)-1.2)) for i in range(101)]
b+=pth('M'+' L'.join(f'{x:.0f} {y+40:.0f}' for x,y in pts),O,3)+t(90,110,'teplota vzduchu',O,15)
pts2=[(80+i*6.8, 330-110*math.sin((i/100*3*2*math.pi)-2.3)) for i in range(101)]
b+=pth('M'+' L'.join(f'{x:.0f} {y+40:.0f}' for x,y in pts2),C,3)+t(90,135,'průtok',C,15)
for d in range(3): b+=t(80+d*227+113,505,f'den {d+1}',MUT,13,'middle')
b+=t(32,540,'Maximum průtoku přichází se zpožděním po maximu teploty (hodiny; u velkých ledovců i den).',MUT,14)
svg('denni-chod-odtoku',b,'Denní chod odtoku tavné vody')

# 15 self vs ledovec vs mořský led
b=''
b+=rc(0,300,800,260,SEA)+t(780,540,'oceán',MUT,14,'end')
b+=pth('M0 300 L0 160 L260 150 L300 300 Z',ICE,0,ICE)+pth('M0 300 L300 300 L330 560 L0 560Z',ROCK,0,ROCK)
b+=pth('M260 150 L560 260 L560 330 L300 330Z',ICE,0,ICE)
b+=ln(300,120,300,340,Y,2,dash='6 5')+t(305,115,'linie uzemnění',Y,14)
b+=t(120,200,'pevninský led',ROCK,16,'middle','700')+t(450,300,'šelf (plave)',ROCK,16,'middle','700')
b+=rc(600,292,180,12,'#ffffff')+t(690,280,'mořský led (1–3 m)',INK,15,'middle','700')
b+=pth('M560 470 C470 420 380 380 320 345',R,3,arrow=True)+t(420,500,'teplá hlubinná voda taje šelf zespodu',R,15)
svg('self-ledovec',b,'Šelf, ledovec a mořský led')

# 16 albedo
b=''
items=[('čerstvý sníh',0.85,'#ffffff'),('firn',0.55,ICE),('led',0.35,'#7fb8d6'),('špinavý led',0.15,'#6b7280'),('les',0.15,'#2f6b3a'),('oceán',0.06,SEA)]
for i,(n,a,c) in enumerate(items):
    x=60+i*120;b+=rc(x,440-int(a*330),90,int(a*330),c)+t(x+45,470,n,INK,14,'middle')+t(x+45,430-int(a*330),f'{a:.2f}'.replace('.',','),INK,16,'middle','700')
b+=t(32,530,'Albedo = odražené / dopadající záření. Tání odkryje tmavší povrch → pohltí víc → taje rychleji.',MUT,14)
svg('albedo',b,'Albedo povrchů')

# 17 stabilita
b=''
b+=pth('M100 500 L100 90',MUT,1.5)+pth('M100 500 L760 500',MUT,1.5)+t(110,100,'výška',MUT,14)
b+=pth('M560 490 L280 110',O,3,dash='8 6')+t(290,100,'suchá adiabata 1 °C/100 m',O,14)
b+=pth('M560 490 L430 110',G,4)+t(440,150,'stabilní: okolí chladne pomaleji',G,15)
b+=pth('M560 490 L180 200',R,4)+t(110,250,'instabilní: okolí chladne rychleji',R,15)
b+=t(32,540,'Je-li stoupající částice teplejší než okolí, stoupá dál → kupovitá oblaka a bouřky.',MUT,14)
svg('stabilita-atmosfery',b,'Stabilita atmosféry')

# 18 mereni prutoku
b=''
b+=pth('M60 150 L740 150',B,2)+pth('M60 150 C120 420 260 470 400 470 C540 470 680 420 740 150',ROCK,4)
for i,x in enumerate(range(130,700,95)):
    b+=ln(x,150,x,150+ (300*math.sin(math.pi*(x-60)/680)),MUT,1,dash='4 4')+f'<circle cx="{x}" cy="{150+180*math.sin(math.pi*(x-60)/680)}" r="7" fill="{C}"/>'
b+=t(400,120,'svislice: měřím hloubku d a rychlost v (v 0,6 hloubky)',INK,15,'middle')
b+=t(400,520,'Q = Σ vᵢ · dᵢ · bᵢ   [m³/s]',Y,22,'middle','700')
b+=t(32,550,'Malé toky: hydrometrická vrtule / ADV (Flowtracker) nebo ředicí metoda se solí (vodivost).',MUT,14)
svg('mereni-prutoku',b,'Měření průtoku (rychlostní plocha)')

# 19 radiacni bilance
b=''
b+=rc(0,430,800,130,'#3b5a2e')
b+=pth('M140 90 L240 420',Y,4,arrow=True)+t(120,80,'krátkovlnné ze Slunce (K↓)',Y,15)
b+=pth('M280 420 L360 160',Y,3,arrow=True,dash='6 5')+t(300,150,'odražené (K↑ = α·K↓)',Y,14)
b+=pth('M560 110 L560 410',O,4,arrow=True)+t(760,100,'dlouhovlnné z atmosféry (L↓)',O,15,'end')
b+=pth('M660 420 L660 130',R,4,arrow=True)+t(650,450,'vyzařování (L↑ = εσT⁴)',INK,14,'end')
b+=t(400,500,'Rn = K↓ − K↑ + L↓ − L↑',INK,24,'middle','700')
svg('radiacni-bilance',b,'Radiační bilance povrchu')

# 20 energeticka bilance
b=''
b+=rc(0,400,800,160,ICE)
b+=t(400,90,'Rn = H + LE + G + M',Y,26,'middle','700')
arr=[(140,'H','citelné teplo',O,-1),(300,'LE','latentní (výpar)',B,-1),(460,'G','do podloží',ROCK,1),(620,'M','energie na tání',SEA,1)]
for x,s,l,c,d in arr:
    b+=pth(f'M{x} {400-0 if d<0 else 330} L{x} {200 if d<0 else 470}',c,5,arrow=True) if d<0 else pth(f'M{x} 330 L{x} 470',c,5,arrow=True)
    b+=t(x,180 if d<0 else 505,s,c if d<0 else '#0f1a26',22,'middle','700')+t(x,150 if d<0 else 530,l,INK if d<0 else '#0f1a26',15,'middle','700')
svg('energeticka-bilance',b,'Energetická bilance povrchu')
print('ok',len(os.listdir(OUT)))
