# uso: python3 comandero_grande.py menu.json "mar 15 dic" salida.pdf [a5|a6|bolsillo]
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
NAVY=HexColor('#000000'); PINK=HexColor('#E4E4E4'); TEAL=HexColor('#E4E4E4'); GREY=HexColor('#7A7A7A'); WHITE=HexColor('#FFFFFF')

menu=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'menu.json',encoding='utf-8'))
fecha=sys.argv[2] if len(sys.argv)>2 else ''
out=sys.argv[3] if len(sys.argv)>3 else 'comandero_grande.pdf'
fmt=sys.argv[4] if len(sys.argv)>4 else 'a5'
CFG={
 'a5':dict(W=143,H=200,sheet=(297,210),cols=2,rows=1,TOP=13,BOT=38,lab=6.6,labf=13.5,gap=1.4,rowgap=0.8,
           sizes=[(17,8.0),(16,8.0),(15,7.8),(15,7.0),(14,6.8),(13,6.8),(12,6.8),(11,6.4),(10,6.0)],mesa=(62,30),hf=(20,13.5),pbox=(24,8.6),obs_lines=3,pad=5),
 'bolsillo':dict(W=85,H=135,sheet=(210,297),cols=2,rows=2,TOP=8.5,BOT=17.5,lab=4.4,labf=9,gap=0.8,rowgap=0.3,
           sizes=[(12.5,6.2),(12,6.0),(11.4,5.8),(10.8,5.6),(10.4,5.5),(10,5.4),(9.6,5.2),(9,5.0),(8.4,4.8)],mesa=(28,13.5),hf=(13.5,9.6),pbox=(14,5.8),obs_lines=1,pad=3.2,obsoff=3.6),
 'a6':dict(W=100,H=141,sheet=(210,297),cols=2,rows=2,TOP=9,BOT=22,lab=5.2,labf=9.8,gap=1.2,rowgap=0.5,
           sizes=[(12.5,5.8),(12,5.8),(11.4,5.6),(10.8,5.4),(10,5.2),(10,4.9),(9.2,5.0),(8.4,4.8)],mesa=(36,17),hf=(15,10.5),pbox=(15,6),obs_lines=1,pad=3.5),
}[fmt]
W,H=CFG['W']*mm,CFG['H']*mm; TOP=CFG['TOP']*mm; BOT=CFG['BOT']*mm; PADX=CFG['pad']*mm
SECS=[('PRIMEROS',menu['primeros'],PINK),('SEGUNDOS',menu['segundos'],TEAL),('POSTRES',menu['postres'],PINK)]
LAB=CFG['lab']*mm; GAP=CFG['gap']*mm; RG=CFG['rowgap']*mm

def layout(fs,bh):
    bw=bh*mm*1.75; tw=W-2*PADX-bw-3*mm; lh=fs*1.12; tot=0
    for _,items,_ in SECS:
        tot+=LAB+GAP+GAP
        for it in items:
            n=len(simpleSplit(it,'N',fs,tw))
            tot+=max(bh*mm,n*lh+1.0*mm)+RG
    return tot
avail=H-TOP-BOT-3*mm
for fs,bh in CFG['sizes']:
    if layout(fs,bh)<=avail: break
FS,BH=fs,bh*mm; BW=BH*1.75; TW=W-2*PADX-BW-3*mm; LH=FS*1.12

def label(c,y,text,fill):
    c.setFillColor(fill); c.roundRect(PADX,y-LAB,W-2*PADX,LAB,1.4*mm,stroke=0,fill=1)
    c.setFillColor(NAVY); c.setFont('NB',CFG['labf']); c.drawString(PADX+2.2*mm,y-LAB/2-CFG['labf']*0.33,text)
    return y-LAB-GAP
def rows(c,y,items):
    for it in items:
        lines=simpleSplit(it,'N',FS,TW)
        rh=max(BH,len(lines)*LH+1.0*mm)
        c.setStrokeColor(NAVY); c.setLineWidth(1.0); c.setFillColor(WHITE)
        c.rect(PADX,y-BH,BW,BH,stroke=1,fill=1)
        c.setFillColor(NAVY); c.setFont('N',FS)
        ty=y-BH/2+(len(lines)-1)*LH/2-FS*0.34 if len(lines)>1 else y-BH/2-FS*0.34
        for ln in lines:
            c.drawString(PADX+BW+2.6*mm,ty,ln); ty-=LH
        yy=y-rh-RG/2
        c.setStrokeColor(HexColor('#9A9A9A')); c.setLineWidth(.3); c.setDash(1,1.2)
        c.line(PADX+BW+2.6*mm,yy,W-PADX,yy); c.setDash()
        y-=rh+RG
    return y

def ticket(c,ox,oy):
    c.saveState(); c.translate(ox,oy)
    c.setStrokeColor(GREY); c.setLineWidth(.4); c.rect(0,0,W,H,stroke=1,fill=0)
    # cabecera: COMANDA | fecha | PERSONAS [casilla]
    c.setFillColor(NAVY); c.rect(0,H-TOP,W,TOP,stroke=0,fill=1)
    hf1,hf2=CFG['hf']
    c.setFillColor(WHITE); c.setFont('NB',hf1); c.drawString(PADX,H-TOP/2-hf1*0.34,'COMANDA')
    pw,ph=CFG['pbox'][0]*mm,CFG['pbox'][1]*mm
    px=W-PADX-pw; py=H-TOP/2-ph/2
    c.setFillColor(WHITE); c.roundRect(px,py,pw,ph,1.2*mm,stroke=0,fill=1)
    c.setFillColor(WHITE); c.setFont('NB',hf2*0.78); c.drawRightString(px-1.6*mm,H-TOP/2-hf2*0.26,'PERSONAS')
    if fecha:
        c.setFont('NI',hf2); c.drawCentredString(W*0.46,H-TOP/2-hf2*0.32,fecha)
    # platos
    y=H-TOP-3*mm
    for name,items,col in SECS:
        y=label(c,y,name,col); y=rows(c,y,items); y-=GAP
    # MESA en la esquina inferior derecha
    mw,mh=CFG['mesa'][0]*mm,CFG['mesa'][1]*mm
    c.setStrokeColor(NAVY); c.setLineWidth(1.8); c.setFillColor(WHITE)
    c.rect(W-3*mm-mw,3*mm,mw,mh,stroke=1,fill=1)
    c.setFillColor(NAVY); c.setFont('NB',CFG['labf']*1.3); c.drawString(W-3*mm-mw+2*mm,3*mm+mh-CFG['labf']*1.3*0.8-0.6*mm,'MESA')
    # observaciones (izquierda, abajo)
    ow=W-2*PADX-mw-3*mm
    top_obs=3*mm+mh
    c.setFillColor(TEAL); c.roundRect(PADX,top_obs-LAB,ow,LAB,1.4*mm,stroke=0,fill=1)
    c.setFillColor(NAVY); c.setFont('NB',CFG['labf']-0.6); c.drawString(PADX+2.2*mm,top_obs-LAB/2-(CFG['labf']-0.6)*0.33,'BEBIDAS / OBSERVACIONES')
    c.setStrokeColor(GREY); c.setLineWidth(.45)
    n=CFG['obs_lines']; step=(top_obs-LAB-3*mm-7*mm)/max(n,1) if n>1 else 0
    yy=top_obs-LAB-CFG.get('obsoff',6.2)*mm
    for i in range(n):
        c.line(PADX,yy,PADX+ow,yy); yy-=max(step,5.6*mm)
    c.setFillColor(HexColor('#333333')); c.setFont('NI',8.6); c.drawString(PADX,4.2*mm,'Camarero/a')
    c.setStrokeColor(GREY); c.line(PADX+17*mm,4*mm,PADX+ow,4*mm)
    c.restoreState()

SW,SH=CFG['sheet']; cols,rws=CFG['cols'],CFG['rows']
c=canvas.Canvas(out,pagesize=(SW*mm,SH*mm)); c.setTitle('Comandero Mesón Doña Carmen')
ox0=(SW*mm-cols*W)/2; oy0=(SH*mm-rws*H)/2
for r in range(rws):
    for k in range(cols):
        ticket(c,ox0+k*W,oy0+(rws-1-r)*H)
c.setStrokeColor(HexColor('#8A8A8A')); c.setLineWidth(.25); c.setDash(2,2)
for r in range(rws+1): c.line(ox0-4*mm,oy0+r*H,ox0+cols*W+4*mm,oy0+r*H)
for k in range(cols+1): c.line(ox0+k*W,oy0-4*mm,ox0+k*W,oy0+rws*H+4*mm)
c.showPage(); c.save(); print('ok',out,fmt,'fuente',FS,'casilla mm',round(BH/mm,1))
