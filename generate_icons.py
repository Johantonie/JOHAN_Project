#!/usr/bin/env python3
"""Generate PWA icons from SVG"""
import os

os.makedirs('public/icons', exist_ok=True)

svg_192 = '''<svg width="192" height="192" viewBox="0 0 192 192" xmlns="http://www.w3.org/2000/svg">
  <rect width="192" height="192" rx="40" fill="#0E0E0F"/>
  <rect x="40" y="40" width="48" height="48" rx="10" fill="#C8FF00"/>
  <rect x="104" y="40" width="48" height="48" rx="10" fill="#C8FF00"/>
  <rect x="40" y="104" width="48" height="48" rx="10" fill="#C8FF00"/>
  <rect x="104" y="104" width="48" height="48" rx="10" fill="#C8FF00" opacity="0.4"/>
</svg>'''

svg_512 = svg_192.replace('width="192" height="192" viewBox="0 0 192 192"',
                           'width="512" height="512" viewBox="0 0 512 512"')\
                  .replace('rx="40"', 'rx="100"')\
                  .replace('"40" y="40" width="48" height="48" rx="10"', '"100" y="100" width="130" height="130" rx="24"')\
                  .replace('"104" y="40"', '"282" y="100"')\
                  .replace('"40" y="104"', '"100" y="282"')\
                  .replace('"104" y="104"', '"282" y="282"')

with open('public/icons/icon-192.svg', 'w') as f:
    f.write(svg_192)
with open('public/icons/icon-512.svg', 'w') as f:
    f.write(svg_512)

# Create simple PNG placeholders using Python
try:
    from PIL import Image, ImageDraw
    for size in [192, 512]:
        img = Image.new('RGBA', (size, size), (14, 14, 15, 255))
        d = ImageDraw.Draw(img)
        r = size//5
        pad = size//5
        half = size//2
        lime = (200, 255, 0, 255)
        lime_dim = (200, 255, 0, 100)
        sq = size//4
        gap = size//20
        # Top-left
        d.rounded_rectangle([pad, pad, pad+sq, pad+sq], radius=size//20, fill=lime)
        # Top-right  
        d.rounded_rectangle([half+gap, pad, half+gap+sq, pad+sq], radius=size//20, fill=lime)
        # Bottom-left
        d.rounded_rectangle([pad, half+gap, pad+sq, half+gap+sq], radius=size//20, fill=lime)
        # Bottom-right (dimmed)
        d.rounded_rectangle([half+gap, half+gap, half+gap+sq, half+gap+sq], radius=size//20, fill=lime_dim)
        img.save(f'public/icons/icon-{size}.png')
    print("PNG icons created with Pillow")
except ImportError:
    # Fallback: copy SVG as placeholder
    import shutil
    for size in [192, 512]:
        shutil.copy(f'public/icons/icon-{size}.svg', f'public/icons/icon-{size}.png')
    print("SVG icons copied as PNG placeholders (install Pillow for real PNGs)")

print("Icons generated successfully!")
