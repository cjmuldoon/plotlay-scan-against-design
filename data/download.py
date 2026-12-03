"""Downloads room L3_C110 of the LivingBIM dataset (Zenodo record 17934615, CC BY 4.0) into data/: the laser scan
(L3_C110.pts, 1.55 GB of text: x y z in metres in the scanner's own frame, intensity, r g b) and the as-designed model (L3_HW_C110.ifc, also in
model/). About 1.1 GB to download. python3 data/download.py"""
import hashlib, os, sys, urllib.request, zipfile

URL = 'https://zenodo.org/records/17934615/files/L3_C110.zip/content'
SHA256 = 'ec611180773d9bb8733b9739614f4a0ba4ead86b15c5f8a50e527b33b0ffe151'
HERE = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(HERE, 'L3_C110.zip')

if not os.path.exists(ZIP):
    print('Downloading', URL)
    urllib.request.urlretrieve(URL, ZIP, lambda b, bs, t: sys.stdout.write(f'\r{b * bs / 1e6:,.0f} of {t / 1e6:,.0f} MB'))
    print()
h = hashlib.sha256()
with open(ZIP, 'rb') as f:
    for block in iter(lambda: f.read(1 << 20), b''): h.update(block)
if h.hexdigest() != SHA256: sys.exit(f'{ZIP}: checksum {h.hexdigest()} is not the one this repository was made from')
with zipfile.ZipFile(ZIP) as z: z.extractall(HERE)
print('Unzipped into', HERE)
