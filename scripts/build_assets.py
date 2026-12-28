import re,random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from PIL import Image,ImageDraw,ImageFont
O='assets/crt/'
F=TTFont('scripts/VT323.ttf');GS=F.getGlyphSet();CM=F.getBestCmap();U=F['head'].unitsPerEm
def path(c):
    p=SVGPathPen(GS);GS[CM[ord(c)]].draw(p);return p.getCommands()
class S:
    def __init__(s,w,h):s.w,s.h,s.b,s.g=w,h,[],{}
    def t(s,x,y,txt,size=24,fill='#E5E5E5',anchor='l',extra=''):
        k=size/U;adv=GS[CM[ord('M')]].width*k
        if anchor=='m':x-=adv*len(txt)/2
        out=[]
        for i,c in enumerate(txt):
            if c==' ':continue
            if ord(c) not in CM:c='?'
            gid='g%x'%ord(c);s.g[gid]=path(c)
            out.append(f'<use href="#{gid}" transform="translate({x+i*adv:.1f} {y}) scale({k:.5f} {-k:.5f})"/>')
        s.b.append(f'<g fill="{fill}" {extra}>{"".join(out)}</g>')
    def r(s,x,y,w,h,fill,extra=''):s.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>')
    def save(s,name,label):
        d=''.join(f'<path id="{i}" d="{p}"/>' for i,p in s.g.items())
        open(O+name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" aria-label="{label}"><defs>{d}<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".055"/></pattern></defs><rect width="100%" height="100%" fill="#000"/>{"".join(s.b)}<rect width="100%" height="100%" fill="url(#sl)"/></svg>')
def reveal(i):return f'><animate attributeName="opacity" values="0;0;1" keyTimes="0;{(i+1)/(i+2):.3f};1" dur="{(i+2)*.4}s" fill="freeze"/></g'
# header
L={'K':['10001','10010','10100','11000','10100','10010','10001'],'A':['01110','10001','10001','11111','10001','10001','10001'],
'U':['10001']*6+['01110'],'M':['10001','11011','10101','10101','10001','10001','10001'],'S':['01111','10000','10000','01110','00001','00001','11110']}
s=S(1000,430)
s.r(10,10,980,410,'none','stroke="#777" stroke-width="2"');s.r(16,16,968,398,'none','stroke="#333"')
s.t(36,50,'WORKSTATION KMS-01  /  PHOSPHOR: WHITE',22,'#777');s.t(824,50,'tty1: dev-kauams',22,'#777')
c=26
for n,ch in enumerate('KAUAMS'):
    for y,row in enumerate(L[ch]):
        for x,b in enumerate(row):
            if b=='1':
                X=44+n*155+x*c;Y=78+y*c
                s.r(X+7,Y+7,c-3,c-3,'#333');s.r(X,Y,c-3,c-3,'#E5E5E5')
s.t(44,292,'KAUÃ MARIANO SANTINHO // front-end & software engineering',28,'#FFF')
for i,l in enumerate(['> mount /dev/senai ........... desenvolvimento de sistemas [OK]','> load html css js ts react node ................... [OK]','> starting session. role: desenvolvedor .............. [OK]']):
    s.t(44,330+i*28,l,23,'#BDBDBD',extra='');s.b[-1]=s.b[-1].replace('<g ','<g opacity="1" ',1)
    s.b[-1]=s.b[-1][:-4]+f'<animate attributeName="opacity" values="0;0;1" keyTimes="0;{(i+1)/(i+2):.3f};1" dur="{(i+2)*.6:.1f}s"/></g>'
s.r(0,0,1000,40,'#fff','opacity=".04"><animate attributeName="y" from="-40" to="430" dur="6s" repeatCount="indefinite"/></rect><rect width="0"')
s.save('header.svg','KAUAMS. Kauã Mariano Santinho, front-end e engenharia de software')
# dividers
s=S(1000,24)
for i in range(125):s.r(i*8,10 if i%9 else 5,5,3 if i%9 else 13,'#777' if i%9 else '#E5E5E5')
s.save('rule.svg','')
random.seed(7);s=S(1000,30)
for _ in range(520):
    x=random.randrange(0,1000,5);y=int(random.gauss(14,5));s.r(x,y,random.choice([3,5,10]),2,random.choice(['#333','#777','#BDBDBD']))
s.save('tear.svg','')
# tech matrix
def gray(h):
    h=h[1:]
    if len(h)==3:h=''.join(a*2 for a in h)
    r,g,b=(int(h[i:i+2],16) for i in (0,2,4));v=int(.3*r+.59*g+.11*b);return '#%02x%02x%02x'%(v,v,v)
s=S(1000,400)
rows=[('/lang',['HTML5','CSS3','JavaScript','TypeScript']),('/lib',['React','Node.js','Express','Fastify','Prisma']),('/data',['PostgreSQL','MySQL']),('/tools',['Git','GitHub','Figma','Vite','Markdown']),('/studying',['React','Node.js','TypeScript'])]
for i,(d,items) in enumerate(rows):
    y=62+i*76;s.t(30,y,d,30,'#777');x=190
    for it in items:
        w=len(it)*12+28;s.r(x,y-30,w,44,'none',f'stroke="{"#E5E5E5" if i==4 else "#333"}" stroke-width="2"');s.t(x+14,y,it,30);x+=w+14
    s.r(30,y+30,940,1,'#333')
s.save('matrix.svg','Linguagens: HTML, CSS, JavaScript, TypeScript. Bibliotecas: React, Node.js, Express, Fastify, Prisma. Bancos: PostgreSQL, MySQL. Ferramentas: Git, GitHub, Figma, Vite, Markdown. Estudando: React, Node.js, TypeScript')
# project art
art={'draft':['   .-----.',' .\'  .-.  \'.',' |--( o )--|',' \'.  \'-\'  .\'',"   '-----'",'  LANCE: ___'],
'noema':['  _______ ','/      /, ','/  ~~  // ','/  ~~  //  ','/______//   ','(______(/   '],
'codecase':[' ._______. ',' | </>   | ',' |-------| ',' | [ ]   | ',' | [x]   | ',' \'-------\' '],
'jslab':['  _    _  ','  |    |  ','  )    (  ',' /  JS  \\ ','/  o   o \\','\\________/'],
'terminal':[' .--------. ',' |$ help_ | ',' |        | ',' \'--------\' ','    _||_    ','  [______]  ']}
for n,a in art.items():
    s=S(260,190);s.r(4,4,252,182,'none','stroke="#333" stroke-width="2"')
    for i,l in enumerate(a):s.t(130,42+i*27,l,30,anchor='m')
    s.save(f'p-{n}.svg','')
for n in ['github','linkedin','youtube']:
    s=S(300,70);s.r(3,3,294,64,'none','stroke="#777" stroke-width="2"');s.t(150,45,f'[ {n.upper()} ]',34,anchor='m');s.save(f'com-{n}.svg',n)
s=S(1000,230)
for i,l in enumerate(['kauams@kms-01:~$ shutdown -h now','encerrando processos de curiosidade ........ falhou','(eles continuam rodando)']):s.t(40,56+i*34,l,28,'#BDBDBD' if i else '#FFF')
s.t(500,190,'IT IS NOW SAFE TO CLOSE THIS TAB.',44,'#FFF','m');s.r(850,162,18,34,'#E5E5E5','><animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect><rect width="0"')
s.save('shutdown.svg','Sistema encerrado. É seguro fechar esta aba.')
s=S(1000,120);s.t(40,70,'metrics.dat: aguardando a primeira execução do GitHub Actions',28,'#777');s.save('metrics.svg','Métricas ainda não geradas')
# GIF
f=ImageFont.truetype('scripts/VT323.ttf',24);fr=[];random.seed(3)
lines=['KMS-BIOS v1.0','MEMORY TEST ........ OK','DETECTING KEYBOARD . OK','DETECTING COFFEE ... ??','BOOT FROM /dev/kauams','READY.']
for k in range(36):
    im=Image.new('L',(480,220),0);d=ImageDraw.Draw(im)
    for i,l in enumerate(lines[:k//4+1]):d.text((22,18+i*30),l,font=f,fill=229)
    if k%2:d.rectangle((22,196,36,210),fill=229)
    for y in range(0,220,4):d.line((0,y,480,y),fill=0)
    y=(k*13)%220;d.line((0,y,480,y),fill=51,width=3)
    for _ in range(90):d.point((random.randrange(480),random.randrange(220)),fill=random.randrange(60,170))
    fr.append(im)
fr[0].save(O+'boot.gif',save_all=True,append_images=fr[1:],duration=[140]*35+[2500],loop=0,optimize=True)

# ---- icons and extra SVGs ----
import json
IC=json.load(open('scripts/icons.json'))
def icon(s,n,x,y,size,fill='#E5E5E5'):s.b.append(f'<path transform="translate({x} {y}) scale({size/24:.3f})" d="{IC[n]}" fill="{fill}"/>')
def anim(attr,vals,dur,begin=0,extra=''):return f'<animate attributeName="{attr}" values="{vals}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" {extra}/>'

# technology matrix with logos
s=S(1000,600)
groups=[('/lang',[('html5','HTML5'),('css3','CSS3'),('javascript','JavaScript'),('typescript','TypeScript')]),
('/lib',[('react','React'),('nodedotjs','Node.js'),('express','Express'),('fastify','Fastify'),('prisma','Prisma')]),
('/data',[('postgresql','PostgreSQL'),('mysql','MySQL')]),
('/tools',[('git','Git'),('github','GitHub'),('figma','Figma'),('vite','Vite'),('markdown','Markdown')])]
k=0
for i,(g,items) in enumerate(groups):
    y=20+i*145;s.t(24,y+68,g,32,'#777')
    for j,(n,label) in enumerate(items):
        x=170+j*162
        s.b.append(f'<rect x="{x}" y="{y}" width="144" height="124" fill="#0A0A0A" stroke="#333" stroke-width="2">{anim("stroke","#333;#FFFFFF;#333;#333",8,k*.4,"keyTimes=\"0;0.05;0.15;1\"")}</rect>')
        s.r(x,y,8,8,'#777');s.r(x+136,y+116,8,8,'#777')
        icon(s,n,x+44,y+18,56);s.t(x+72,y+108,label,24,'#BDBDBD','m');k+=1
s.save('matrix.svg','Ícones: HTML5, CSS3, JavaScript, TypeScript, React, Node.js, Express, Fastify, Prisma, PostgreSQL, MySQL, Git, GitHub, Figma, Vite, Markdown')

# section headers
def pix(s,kind,x,y):
    P={'user':['..####..','..####..','..####..','...##...','.######.','########','########'],
    'chip':['.#.#.#..','#######.','.#...##.','##.#.#..','.#...##.','#######.','.#.#.#..'],
    'folder':['###.....','########','#......#','#......#','#......#','########','........'],
    'chart':['......##','......##','...##.##','...##.##','##.##.##','##.##.##','########'],
    'phone':['########','#......#','###..###','..####..','.##..##.','.######.','########']}[kind]
    for r,row in enumerate(P):
        for c,b in enumerate(row):
            if b=='#':s.r(x+c*6,y+r*6,5,5,'#FFF')
for name,kind,cmd in [('sysinfo','user','cat sysinfo.txt'),('tech','chip','ls /tech'),('archive','folder','dir archive'),('metrics','chart','top'),('dial','phone','dial')]:
    s=S(1000,72);pix(s,kind,16,15);s.t(84,49,'$ '+cmd,38,'#FFF')
    end=84+(len(cmd)+2)*GS[CM[ord('M')]].width*38/U+8
    s.b.append(f'<rect x="{end:.0f}" y="22" width="16" height="30" fill="#E5E5E5">{anim("opacity","1;0",1,0,"calcMode=\"discrete\"")}</rect>')
    for i in range(int(end)+40,900,14):s.r(i,36,7,2,'#333')
    for i in range(3):s.b.append(f'<rect x="{920+i*22}" y="28" width="12" height="16" fill="#777">{anim("fill","#333;#FFF;#333",1.5,i*.5)}</rect>')
    s.save(f'h-{name}.svg',cmd)

# navigation keys
for i,n in enumerate(['sysinfo','tech','archive','metrics','dial']):
    s=S(180,52);s.r(2,2,176,48,'none','stroke="#777" stroke-width="2"');s.r(8,9,34,34,'#E5E5E5');s.t(25,35,str(i+1),30,'#000','m');s.t(108,35,n,28,anchor='m');s.save(f'nav-{n}.svg',n)

# contact buttons with logos
for n,lab in [('github','GitHub'),('linkedin','LinkedIn'),('youtube','YouTube')]:
    s=S(300,90);s.r(3,3,294,84,'none','stroke="#777" stroke-width="2"');icon(s,n,28,22,46);s.t(96,56,lab,38)
    s.b.append(f'<rect x="262" y="38" width="14" height="14" fill="#FFF">{anim("opacity","1;0.15;1",2)}</rect>')
    s.save(f'com-{n}.svg',n)

# hardware panel: tape reels, oscilloscope, disk lights
s=S(1000,220)
for cx in (110,270):
    spokes=''.join(f'<rect x="-6" y="-58" width="12" height="38" fill="#BDBDBD" transform="rotate({a})"/>' for a in (0,120,240))
    s.b.append(f'<g transform="translate({cx} 100)"><circle r="68" fill="none" stroke="#777" stroke-width="4"/><g>{spokes}<circle r="12" fill="#FFF"/><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/></g></g>')
s.r(110,168,160,3,'#777');s.t(190,205,'TAPE 01: /home/kauams',22,'#777','m')
s.r(380,25,390,150,'none','stroke="#333" stroke-width="2"')
for x in range(419,770,39):s.r(x,25,1,150,'#222')
import math
pts=' '.join(f'{x},{100+45*math.sin(x/20)*math.sin(x/97):.1f}' for x in range(385,766,5))
s.b.append(f'<polyline points="{pts}" fill="none" stroke="#FFF" stroke-width="2.5" stroke-dasharray="90 14">{anim("stroke-dashoffset","208;0",2)}</polyline>')
s.t(575,205,'SIGNAL',22,'#777','m')
for r in range(5):
    for c in range(9):
        s.b.append(f'<rect x="{805+c*19}" y="{35+r*28}" width="11" height="14" fill="#333">{anim("fill","#333;#E5E5E5;#333",1+((r*7+c*3)%11)/5,((r+c*5)%9)/6,"calcMode=\"discrete\"")}</rect>')
s.t(886,205,'I/O',22,'#777','m')
s.save('hardware.svg','Painel animado com rolos de fita, osciloscópio e luzes')

# project cards: add a floppy frame and a scan bar
for n,a in art.items():
    s=S(260,230)
    s.b.append('<path d="M6 6H226L254 34V224H6Z" fill="#0A0A0A" stroke="#777" stroke-width="3"/>')
    s.r(62,6,120,26,'#333');s.r(146,10,22,18,'#000')
    for i,l in enumerate(a):s.t(130,62+i*27,l,30,anchor='m')
    s.b.append(f'<rect x="8" y="40" width="244" height="14" fill="#fff" opacity=".12">{anim("y","40;200;40",5)}</rect>')
    s.r(30,214,200,3,'#333');s.save(f'p-{n}.svg','')
