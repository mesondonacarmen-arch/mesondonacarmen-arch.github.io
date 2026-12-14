import json, sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

F='/usr/share/fonts/truetype/liberation/'
pdfmetrics.registerFont(TTFont('N',F+'LiberationSansNarrow-Regular.ttf'))
pdfmetrics.registerFont(TTFont('NB',F+'LiberationSansNarrow-Bold.ttf'))
pdfmetrics.registerFont(TTFont('NI',F+'LiberationSansNarrow-Italic.ttf'))

NAVY=HexColor('#19344F'); PINK=HexColor('#F6D3D3'); TEAL=HexColor('#CDE6E4'); GREY=HexColor('#9AA5B1'); TPINK=HexColor('#E58F93'); TTEAL=HexColor('#3FA9A4')
W,H=98*mm,94*mm
menu=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'menu.json'))
fecha=sys.argv[2] if len(sys.argv)>2 else ''
out=sys.argv[3] if len(sys.argv)>3 else 'comandero_A4.pdf'
FS=8.2; LH=3.4*mm

def label(c,x,y,w,text,fill):  # y = top
    c.setFillColor(fill); c.roundRect(x,y-4*mm,w,4*mm,1*mm,stroke=0,fill=1)
    c.setFillColor(NAVY); c.setFont('NB',7.4); c.drawString(x+1.6*mm,y-2.85*mm,text)

def rows(c,x,y,w,items,col):  # returns bottom y
    bx=8*mm; bh=5.2*mm
    for it in items:
        lines=simpleSplit(it,'N',FS,w-bx-2*mm)
        rh=max(bh,len(lines)*LH+1.4*mm)+0.9*mm
        c.setStrokeColor(NAVY); c.setLineWidth(.9); c.setFillColor(HexColor('#FFFFFF'))
        c.rect(x,y-bh,bx,bh,stroke=1,fill=1)
        c.setFillColor(NAVY); c.setFont('N',FS)
        ty=y-3.6*mm
        for ln in lines:
            c.drawString(x+bx+1.8*mm,ty,ln); ty-=LH
        # fine dotted separator
        c.setStrokeColor(HexColor('#D5DBE1')); c.setLineWidth(.3); c.setDash(1,1.2)
        c.line(x+bx+1.8*mm,y-rh+.5*mm,x+w,y-rh+.5*mm); c.setDash()
        y-=rh
    return y

def ticket(c,ox,oy):
    c.saveState(); c.translate(ox,oy)
    top=H
    # borde
    c.setStrokeColor(GREY); c.setLineWidth(.4); c.rect(0,0,W,H,stroke=1,fill=0)
    # cabecera
    c.setFillColor(NAVY); c.rect(0,top-8*mm,W,8*mm,stroke=0,fill=1)
    c.setFillColor(HexColor('#FFFFFF')); c.setFont('NB',11); c.drawString(3*mm,top-5.6*mm,'COMANDA')
    c.setFont('NI',8); c.drawRightString(W-3*mm,top-5.5*mm,('Mesón Doña Carmen  ·  '+fecha) if fecha else 'Mesón Doña Carmen')
    # mesa / comensales
    y=top-10*mm
    c.setFillColor(NAVY); c.setFont('NB',9); c.drawString(3*mm,y-6.6*mm,'MESA')
    c.setLineWidth(1.3); c.setStrokeColor(NAVY); c.rect(15.5*mm,y-9.4*mm,22*mm,10*mm,stroke=1,fill=0)
    c.setFont('NB',9); c.drawString(44*mm,y-6.6*mm,'PERSONAS')
    c.rect(63*mm,y-9.4*mm,15*mm,10*mm,stroke=1,fill=0)
    c.setFont('NI',7); c.setFillColor(HexColor('#5B6B7C')); c.drawString(81*mm,y-3.4*mm,'Camarero/a'); c.setStrokeColor(HexColor('#9AA5B1')); c.setLineWidth(.4); c.line(80.5*mm,y-8*mm,W-3*mm,y-8*mm)
    cw=(W-9*mm)/2; lx=3*mm; rx=3*mm+cw+3*mm
    y0=top-22.5*mm
    def colh(items):
        t=0
        for it in items:
            n=len(simpleSplit(it,'N',FS,cw-8*mm-2*mm))
            t+=max(5.2*mm,n*LH+1.4*mm)+0.9*mm
        return t
    LAB=5.2*mm; OBS=24*mm
    hp,hs,hd=colh(menu['primeros']),colh(menu['segundos']),colh(menu['postres'])
    A=max(LAB+hp+OBS, 2*LAB+hs+hd)       # primeros+obs | segundos+postres
    B=max(2*LAB+hp+hd, LAB+hs+OBS)       # primeros+postres | segundos+obs
    def obs(x,ytop):
        label(c,x,ytop,cw,'BEBIDAS / OBSERVACIONES',TEAL)
        yy=ytop-4*mm-5.2*mm
        c.setStrokeColor(HexColor('#9AA5B1')); c.setLineWidth(.4)
        while yy>3*mm:
            c.line(x,yy,x+cw,yy); yy-=5.4*mm
    if A<=B:
        label(c,lx,y0,cw,'PRIMEROS',PINK); yb=rows(c,lx,y0-5*mm,cw,menu['primeros'],TPINK); obs(lx,yb-1.2*mm)
        label(c,rx,y0,cw,'SEGUNDOS',TEAL); yr=rows(c,rx,y0-5*mm,cw,menu['segundos'],TTEAL)
        label(c,rx,yr-1.2*mm,cw,'POSTRES',PINK); rows(c,rx,yr-1.2*mm-5*mm,cw,menu['postres'],TPINK)
    else:
        label(c,lx,y0,cw,'PRIMEROS',PINK); yb=rows(c,lx,y0-5*mm,cw,menu['primeros'],TPINK)
        label(c,lx,yb-1.2*mm,cw,'POSTRES',PINK); rows(c,lx,yb-1.2*mm-5*mm,cw,menu['postres'],TPINK)
        label(c,rx,y0,cw,'SEGUNDOS',TEAL); yr=rows(c,rx,y0-5*mm,cw,menu['segundos'],TTEAL); obs(rx,yr-1.2*mm)
    c.restoreState()

c=canvas.Canvas(out,pagesize=(210*mm,297*mm))
c.setTitle('Comandero Mesón Doña Carmen')
ox0=(210*mm-2*W)/2; oy0=(297*mm-3*H)/2
for r in range(3):
    for k in range(2):
        ticket(c,ox0+k*W,oy0+(2-r)*H)
# guías de corte
c.setStrokeColor(HexColor('#C9CED4')); c.setLineWidth(.25); c.setDash(2,2)
for r in range(4): c.line(ox0-4*mm,oy0+r*H,ox0+2*W+4*mm,oy0+r*H)
for k in range(3): c.line(ox0+k*W,oy0-4*mm,ox0+k*W,oy0+3*H+4*mm)
c.showPage(); c.save(); print('ok',out)
