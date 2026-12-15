# uso: python3 rasterizar.py entrada.pdf salida.pdf [dpi]
# Convierte el PDF en imagen de alta resolucion dentro de un PDF A4: se imprime igual en cualquier impresora/movil (sin fallos de tipografias).
import sys, subprocess, tempfile, os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
src,dst=sys.argv[1],sys.argv[2]; dpi=int(sys.argv[3]) if len(sys.argv)>3 else 600
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm','-r',str(dpi),'-png','-singlefile',src,os.path.join(t,'p')],check=True)
    im=Image.open(os.path.join(t,'p.png')).convert('L' if len(sys.argv)>4 and sys.argv[4]=='gris' else 'RGB')
    im.save(dst,'PDF',resolution=dpi,quality=95,subsampling=0)
print('ok',dst,im.size)
