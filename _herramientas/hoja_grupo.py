# Hoja de cocina para grupos grandes: pagina 1 = totales, pagina 2 = detalle por comensal. uso: python3 hoja_grupo.py grupo.json salida.pdf
import sys, json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('A','/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'))
pdfmetrics.registerFont(TTFont('S','/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('SB','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'))
MAR=HexColor('#521A1B'); CRE=HexColor('#FCF6EA'); BEI=HexColor('#EFD9A8'); GOLDBAR=HexColor('#8A5E15'); GL=HexColor('#B9913A'); GT=HexColor('#E3C57C'); GREY=HexColor('#6B5B55'); WH=HexColor('#FFF5EB'); INK=HexColor('#1B1011'); RED=HexColor('#8B1A1A'); PINK=HexColor('#F6D5CF')
cfg=json.load(open(sys.argv[1],encoding='utf-8')); out=sys.argv[2]
PW,PH=595.28,841.89; X0=28; X1=PW-28; W=X1-X0
c=canvas.Canvas(out,pagesize=(PW,PH)); c.setTitle('Hoja de cocina - '+cfg['nombre'])
def sw(s,f,z,cs=0): return pdfmetrics.stringWidth(s,f,z)+cs*len(s)
def txt(x,y,s,font,size,col,cs=0,anchor='l'):
    c.setFillColor(col); t=c.beginText(); t.setFont(font,size); t.setCharSpace(cs)
    w=sw(s,font,size,cs)
    if anchor=='c': x-=w/2
    elif anchor=='r': x-=w
    t.setTextOrigin(x,y); t.textOut(s); c.drawText(t)
def bar(y,h,s,col=MAR,size=14,cs=3):
    c.setFillColor(col); c.rect(X0,y-h,W,h,stroke=0,fill=1); txt(X0+W/2,y-h/2-size*0.33,s,'A',size,WH,cs,'c')
def cbox(x,y,s):
    c.setStrokeColor(MAR); c.setLineWidth(1.3); c.setFillColor(HexColor('#FFFFFF')); c.roundRect(x,y-s,s,s,3,stroke=1,fill=1)
def header(etq,titulo='HOJA DE COCINA'):
    y=PH-24; h=46
    c.setFillColor(MAR); c.rect(X0,y-h,W,h,stroke=0,fill=1)
    txt(X0+16,y-h+13,titulo,'A',32 if len(titulo)<16 else 25,WH,2)
    txt(X1-14,y-h+17,etq,'A',14,GT,2.4,'r')
    y-=h+10
    txt(X0,y-20,cfg['campo'],'A',14,MAR,1.6)
    lx=X0+sw(cfg['campo'],'A',14,1.6)+10; fx=X0+W*0.64
    c.setStrokeColor(MAR); c.setLineWidth(1); c.line(lx,y-24,fx-14,y-24)
    txt(lx+8,y-20,cfg['nombre'].upper(),'A',20,INK,1)
    txt(fx,y-20,'FECHA','A',14,MAR,1.6); c.line(fx+52,y-24,X1,y-24)
    if cfg.get('fecha'): txt(fx+60,y-20,cfg['fecha'],'A',19,INK,1)
    return y-34
def seccion(y,titulo,col,filas):
    bar(y,22,titulo,col); y-=22
    for i,f in enumerate(filas):
        nom,sub,n=f[0],f[1],f[2]; flag=f[3] if len(f)>3 else ''
        rh=36
        c.setFillColor(CRE if i%2==0 else HexColor('#FFFFFF')); c.rect(X0,y-rh,W,rh,stroke=0,fill=1)
        fs=22
        while sw(nom.upper(),'A',fs,0.5)>205: fs-=0.5
        if sub or flag:
            txt(X0+14,y-21.5,nom.upper(),'A',fs,MAR,0.5)
            if sub: txt(X0+14,y-32.5,sub,'SB',9.5,INK)
            if flag: txt(X0+14+(sw(sub,'SB',9.5)+8 if sub else 0),y-32.5,flag,'SB',9.5,RED)
        else:
            txt(X0+14,y-rh/2-fs*0.34,nom.upper(),'A',fs,MAR,0.5)
        c.setFillColor(BEI); c.roundRect(X0+226,y-rh+4,52,rh-8,8,stroke=0,fill=1)
        z=min((rh-8)*0.82,40); txt(X0+226+26,y-rh/2-z*0.34,str(n),'A',z,MAR,0,'c')
        for k in range(n):
            cbox(X0+292+k*18,y-(rh-14)/2,14)
        y-=rh
    c.setStrokeColor(GL); c.setLineWidth(1); c.line(X0,y,X1,y)
    return y-10
# ---------- pagina 1
y=header(cfg['etiqueta'])
y=seccion(y,'PRIMEROS  ·  %d'%sum(f[2] for f in cfg['primeros']),MAR,cfg['primeros'])
y=seccion(y,'PRINCIPALES  ·  %d'%sum(f[2] for f in cfg['segundos']),MAR,cfg['segundos'])
y=seccion(y,'POSTRES  ·  %d'%sum(f[2] for f in cfg['postres']),GOLDBAR,cfg['postres'])
c.setFillColor(BEI); c.rect(X0,y-28,W,28,stroke=0,fill=1)
txt(X0+W/2,y-19,cfg['total_texto'],'A',17,MAR,1.6,'c'); y-=38
hh=max(y-22,60)
c.setStrokeColor(MAR); c.setLineWidth(1.8); c.rect(X0,y-hh,W,hh,stroke=1,fill=0)
txt(X0+12,y-15,'ALERGIAS / OBSERVACIONES','A',12,MAR,1.6)
ly=y-22
for t in cfg.get('notas',[]):
    c.setFillColor(PINK); c.rect(X0+8,ly-16,W-16,20,stroke=0,fill=1)
    txt(X0+14,ly-10,t,'SB',11,RED); ly-=24
c.setStrokeColor(GL); c.setLineWidth(.7)
ly-=2
while ly>y-hh+8:
    c.line(X0+12,ly,X1-12,ly); ly-=20
c.showPage()
# ---------- pagina 2: detalle por comensal
y=header(cfg['etiqueta'],'DETALLE POR COMENSAL')
cols=[(X0,24,'Nº'),(X0+24,100,'COMENSAL'),(X0+124,128,'PRIMERO'),(X0+252,138,'SEGUNDO'),(X0+390,W-390,'POSTRE')]
c.setFillColor(MAR); c.rect(X0,y-20,W,20,stroke=0,fill=1)
for x,w,t in cols: txt(x+6,y-14,t,'A',11,WH,1.6)
y-=20
RH=(y-30)/len(cfg['detalle'])
for i,d in enumerate(cfg['detalle']):
    nom,p,s,po=d[0],d[1],d[2],d[3]; flag=d[4] if len(d)>4 else ''
    c.setFillColor(PINK if flag else (CRE if i%2==0 else HexColor('#FFFFFF'))); c.rect(X0,y-RH,W,RH,stroke=0,fill=1)
    ty=y-RH/2-3.6
    txt(cols[0][0]+6,ty,str(i+1),'SB',10.5,GREY)
    z=11
    while sw(nom,'SB',z)>cols[1][1]-8: z-=0.5
    txt(cols[1][0]+6,ty+(3 if flag else 0),nom,'SB',z,INK)
    for k,(x,w,_) in enumerate(cols[2:]):
        s_=[p,s,po][k]; z=11
        while sw(s_,'S',z)>w-10: z-=0.25
        txt(x+6,ty,s_,'S',z,INK)
    if flag: txt(cols[1][0]+6,y-RH+4.2,flag,'SB',6.8,RED,0.3)
    y-=RH
c.setStrokeColor(GL); c.setLineWidth(1); c.line(X0,y,X1,y)
c.showPage(); c.save(); print('ok',out)
