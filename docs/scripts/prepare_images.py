"""Make the web-sized images used by the project page.

Usage: python docs/scripts/prepare_images.py <docs folder> <repo root> <paper .docx>
Paper figures 1-6 are word/media/image9.png ... image14.png inside the 10-page paper .docx.
"""
import sys, os, glob, zipfile, io
from PIL import Image
D, R, DOCX = sys.argv[1], sys.argv[2], sys.argv[3]
out = os.path.join(D, 'static/images'); os.makedirs(out, exist_ok=True)
def save(src, dst, w):
    im = (Image.open(io.BytesIO(src)) if isinstance(src, bytes) else Image.open(src)).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    im.save(os.path.join(out, dst), quality=88)
for i in range(9, 15):
    save(zipfile.ZipFile(DOCX).read(f'word/media/image{i}.png'), f'fig{i-8}.jpg', 2200)
for f in glob.glob(os.path.join(R, 'freedom-lora-sdxl/results/images/*.jpg')):
    save(f, 'freedom_' + os.path.basename(f), 640)
for m, d in [('sdxl','comparison/images/sdxl_base'),('klein','comparison/images/flux2_klein_4b'),('qwen','comparison/images/qwen_image_edit')]:
    for f in glob.glob(os.path.join(R, d, '*.jpg')):
        save(f, f'{m}_' + os.path.basename(f), 640)
for f in []:
    p = os.path.join(R, 'freedom-lora-sdxl/images', f)
    if os.path.exists(p): save(p, os.path.splitext(f)[0] + '.jpg', 2000)
print(len(os.listdir(out)))
