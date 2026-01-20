
import base64
from PIL import Image
import io
import os

def convert_logo():
    input_path = "favicon.png"
    icon_output_path = "public/icon.svg"
    full_output_path = "public/logo_full.svg"
    
    # Ensure public directory exists
    os.makedirs("public", exist_ok=True)
    
    print(f"Processing {input_path}...")
    
    try:
        if not os.path.exists(input_path):
            print(f"Error: {input_path} not found.")
            return

        img = Image.open(input_path)
        img = img.convert("RGBA")
        datas = img.getdata()
        
        newData = []
        # Threshold: if a pixel is not bright enough (likely background), make it transparent.
        # Assuming the logo is white/bright and the checkerboard is grey/darker.
        threshold = 200 
        
        for item in datas:
            # Check brightness (average of R, G, B)
            brightness = sum(item[:3]) / 3
            if brightness < threshold:
                # Make transparent
                newData.append((255, 255, 255, 0))
            else:
                # Keep original color
                newData.append(item)
                
        img.putdata(newData)
        
        # Crop to content (remove empty transparent space)
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)
            
        # Resize if too huge (optional, but good for SVG embedding)
        # img.thumbnail((256, 256)) 
        
        # Save processed PNG to buffer for embedding
        buffered = io.BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        width, height = img.size
        
        # 1. Generate Icon Only SVG
        svg_content_icon = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <image width="{width}" height="{height}" href="data:image/png;base64,{img_str}"/>
</svg>'''

        with open(icon_output_path, "w") as f:
            f.write(svg_content_icon)
        print(f"Created {icon_output_path}")

        # 2. Generate Full Logo SVG (Icon + Text)
        # Text settings
        text = "Orqum.ai"
        # Scale text height based on icon height
        font_size = height * 0.8  
        
        # Spacing
        padding = width * 0.2
        text_offset_x = width + padding
        
        # Approximate text width (rough estimate)
        char_width_factor = 0.55
        text_width = len(text) * font_size * char_width_factor
        total_width = text_offset_x + text_width
        
        # Vertical centering
        # SVG text baseline is bottom-left, need to shift down to visual middle
        text_y = (height / 2) + (font_size * 0.35) 

        svg_content_full = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total_width}" height="{height}" viewBox="0 0 {total_width} {height}">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=calibri:wght@700&display=swap');
        text {{
            font-family: 'Calibri', 'Inter', sans-serif;
            font-weight: bold;
            fill: white;
        }}
    </style>
    <image width="{width}" height="{height}" href="data:image/png;base64,{img_str}"/>
    <text x="{text_offset_x}" y="{text_y}" font-size="{font_size}px">{text}</text>
</svg>'''

        with open(full_output_path, "w") as f:
            f.write(svg_content_full)
        print(f"Created {full_output_path}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    convert_logo()
