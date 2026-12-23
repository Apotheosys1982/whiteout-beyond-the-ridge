"""Rebuild the Netlify loader, sharing assets and scene from the offline edition."""
import gzip
import hashlib
import json
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent
assets = root / 'hosting'
out = root / 'site-dist'
page = (assets / 'index.html').read_text(encoding='utf-8')
cfg, _ = json.JSONDecoder().raw_decode(page.split('const cfg=', 1)[1])
data = (root / 'docs' / 'index.html').read_bytes()
data = data.replace(b'</head>', b'<link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/mark-180.png"><link rel="icon" href="/mark-192.png">' + b'</head>', 1)
if len(data) != cfg['size'] or hashlib.sha256(data).hexdigest() != cfg['sha']:
    raise SystemExit("Unexpected scene revision. Check the offline edition and site loader.")
if cfg['gzip']:
    data = gzip.compress(data, compresslevel=8, mtime=0)
# Different zlib versions can produce different sizes. Split across the
# declared filenames while keeping the uncompressed digest constant.
step = 1_500_000
if (len(data) + step - 1) // step != len(cfg['files']):
    step = (len(data) + len(cfg['files']) - 1) // len(cfg['files'])
out.mkdir(exist_ok=False)
for i, name in enumerate(cfg['files']):
    if Path(name).name != name or not name.endswith('.bin'):
        raise ValueError(name)
    (out / name).write_bytes(data[i * step:(i + 1) * step])
for file in assets.iterdir():
    if file.name == 'inset.css' or file.name.startswith('.'):
        continue
    shutil.copyfile(file, out / file.name)
print('Verified scene and prepared', out)
