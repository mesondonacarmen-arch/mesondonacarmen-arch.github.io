# uso: python3 menu_a4.py [menu_out.png] salida.pdf  -> PDF A4 (210x297 mm) con el menu centrado y entero, listo para imprimir al 100 %
import sys
from PIL import Image
src=sys.argv[1] if len(sys.argv)>2 else 'menu_out.png'; dst=sys.argv[-1]
DPI=300; W,H=2480,3508; M=int(5/25.4*DPI)+4
im=Image.open(src).convert('RGB'); h=H-2*M; w=round(im.width*h/im.height)
im=im.resize((w,h),Image.LANCZOS)
pg=Image.new('RGB',(W,H),'white'); pg.paste(im,((W-w)//2,M))
pg.save(dst,'PDF',resolution=DPI,quality=95,subsampling=0); print('ok',dst,w,h)
