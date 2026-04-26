import os, shutil, re

src_dir = r"C:\Users\nerb\Desktop\HSEQMUNDIAL"
dest_dir = r"C:\Users\nerb\Desktop\HSEQMUNDIAL_PRODUCCION"

def clean_string(s):
    # Remove accents and replace spaces
    import unicodedata
    s = unicodedata.normalize('NFKD', s).encode('ASCII', 'ignore').decode('utf-8')
    s = s.replace(' ', '_')
    return s

# 1. Rename the main image folder
old_img_dir = os.path.join(src_dir, 'Imágenes de la portada')
new_img_dir = os.path.join(src_dir, 'portadas')
if os.path.exists(old_img_dir):
    try:
        os.rename(old_img_dir, new_img_dir)
    except:
        pass

# 2. Read index.html
html_path = os.path.join(src_dir, 'index.html')
with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

new_html = html
assets = set()

# Find all assets
for m in re.findall(r'(?:src|href)="([^"#]+)"', html):
    if not m.startswith('http') and not m.startswith('mailto:'):
        assets.add(m)

# 3. Rename files and update HTML
for asset in assets:
    # asset might be 'Imágenes de la portada/Altura.jpg'
    # on disk, if it was in the folder, it is now in 'portadas/Altura.jpg'
    disk_rel_path = asset.replace('Imágenes de la portada', 'portadas')
    
    # Calculate what the new clean name should be in HTML
    parts = asset.split('/')
    clean_parts = [clean_string(p) for p in parts]
    new_asset = '/'.join(clean_parts)
    
    if new_asset != asset:
        new_html = new_html.replace(f'"{asset}"', f'"{new_asset}"')
        
        # Modify the file on disk
        old_path = os.path.join(src_dir, disk_rel_path.replace('/', '\\'))
        
        # new_path should be inside the renamed dirs too (like portadas)
        new_disk_rel_path = new_asset.replace('Imagenes_de_la_portada', 'portadas')
        new_html = new_html.replace(f'"{new_asset}"', f'"{new_disk_rel_path}"') # ensure HTML points to portadas
        
        new_path = os.path.join(src_dir, new_disk_rel_path.replace('/', '\\'))
        
        if os.path.exists(old_path) and old_path != new_path:
            os.makedirs(os.path.dirname(new_path), exist_ok=True)
            os.rename(old_path, new_path)

# Update CSS / JS links to just be clean if needed (they don't have spaces tho)

# Save the new index.html locally
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(new_html)

# 4. Rebuild the PRODUCCION folder using the cleaned HTML
if os.path.exists(dest_dir):
    shutil.rmtree(dest_dir) # clear it to prevent old files from persisting
os.makedirs(dest_dir)

assets_final = set()
assets_final.add('css/styles.css')
assets_final.add('js/main.js')

for m in re.findall(r'(?:src|href)="([^"#]+)"', new_html):
    if not m.startswith('http') and not m.startswith('mailto:'):
        assets_final.add(m)

for asset in assets_final:
    src_path = os.path.join(src_dir, asset.replace('/', '\\'))
    prod_path = os.path.join(dest_dir, asset.replace('/', '\\'))
    if os.path.exists(src_path):
        os.makedirs(os.path.dirname(prod_path), exist_ok=True)
        shutil.copy2(src_path, prod_path)

shutil.copy2(html_path, os.path.join(dest_dir, 'index.html'))

print("Correción completada. Archivos limpios de acentos y espacios generados en HSEQMUNDIAL_PRODUCCION.")
