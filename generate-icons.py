from PIL import Image, ImageDraw, ImageFont
import os

def make_icon(size, path):
    img = Image.new('RGB', (size, size), color='#1a1a1a')
    draw = ImageDraw.Draw(img)
    # Draw a simple coin/finance icon
    margin = size // 6
    # Circle background
    draw.ellipse([margin, margin, size-margin, size-margin], fill='#f5c518')
    # RM text
    font_size = size // 3
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', font_size)
    except:
        font = ImageFont.load_default()
    text = 'RM'
    bbox = draw.textbbox((0,0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((size-tw)//2, (size-th)//2 - size//16), text, fill='#1a1a1a', font=font)
    img.save(path)
    print(f'Created {path}')

make_icon(192, '/home/claude/myfinance/icon-192.png')
make_icon(512, '/home/claude/myfinance/icon-512.png')
