import os, shutil, re

src_dir = r"C:\Users\nerb\Desktop\HSEQMUNDIAL"
dest_dir = r"C:\Users\nerb\Desktop\HSEQMUNDIAL_PRODUCCION"

if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

# Read index.html
with open(os.path.join(src_dir, 'index.html'), 'r', encoding='utf-8') as f:
    html = f.read()

# Find all local assets
assets = set()
assets.add('css/styles.css')
assets.add('js/main.js')

for match in re.findall(r'src="([^"]+)"', html):
    if not match.startswith('http'):
        assets.add(match)

for match in re.findall(r'href="([^"]+)"', html):
    if not match.startswith('http') and not match.startswith('#'):
        assets.add(match)

# Copy files
for asset in assets:
    src_path = os.path.join(src_dir, asset.replace('/', '\\'))
    dest_path = os.path.join(dest_dir, asset.replace('/', '\\'))
    
    if os.path.exists(src_path):
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        shutil.copy2(src_path, dest_path)
        print(f'Copiado: {asset}')
    else:
        print(f'Faltante: {asset}')

# Copy index.html
shutil.copy2(os.path.join(src_dir, 'index.html'), os.path.join(dest_dir, 'index.html'))
print("¡Carpeta de producción lista! Se encuentra en el Escritorio.")
