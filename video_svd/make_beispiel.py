"""Schreibt beispiel.js (Beispielvideo als Einzelbilder) und icon.png für die Video-SVD.
Aufruf: python make_beispiel.py VIDEO      (braucht ffmpeg und pillow)
Vorlage: "DiagonalCrosswalkYongeDundas.webm", Raysonho, CC0, Wikimedia Commons."""
import sys, json, base64, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw
video, hier = sys.argv[1], pathlib.Path(__file__).parent
W, H, N = 384, 216, 120
dauer = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video]))
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'fps={N / dauer},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}',
                    '-frames:v', str(N), '-q:v', '3', f'{d}/%04d.jpg'], check=True)
    f = [base64.b64encode(p.read_bytes()).decode() for p in sorted(pathlib.Path(d).glob('*.jpg'))]
(hier / 'beispiel.js').write_text('const BEISPIEL=' + json.dumps(dict(w=W, h=H, fps=round(len(f) / dauer, 3), f=f)) + ';\n')
im = Image.new('RGB', (720, 720), '#1a2444'); z = ImageDraw.Draw(im)
for i, farbe in enumerate(['#D55E00', '#8791ad', '#8791ad', '#8791ad']):
    z.rounded_rectangle([130, 140 + 116 * i, 590, 230 + 116 * i], 16, fill=farbe)
im.resize((180, 180), Image.LANCZOS).save(hier / 'icon.png')
print(len(f), 'Bilder')
