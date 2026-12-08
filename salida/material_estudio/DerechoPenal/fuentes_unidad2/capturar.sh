# Captura organizador_A/B.html a PNG con Edge headless y recorta el blanco inferior.
cd "$(dirname "$0")"
python -I generar_organizadores.py .
for v in A B; do
  "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=1600,1000 --screenshot="$(cygpath -w "$PWD")\organizador_$v.png" "file:///$(cygpath -m "$PWD")/organizador_$v.html" 2>/dev/null
  python -I -c "
import sys
from PIL import Image, ImageOps
im=Image.open(sys.argv[1]).convert('RGB'); bb=ImageOps.invert(im).getbbox()
im.crop((0,0,im.width,min(im.height,bb[3]+40))).save(sys.argv[1])
print(sys.argv[1], im.size, '->', bb[3]+40)" organizador_$v.png
done
