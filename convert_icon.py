from PIL import Image
import os

# Source image from the brain directory
source_path = r"C:\Users\SANDEEP\.gemini\antigravity\brain\7d8c0bc5-3720-4be0-90fb-8105849fdcee\mp3_renamer_icon_raw_1775659720897.png"
output_path = "mp3_icon.ico"

def create_ico():
    if not os.path.exists(source_path):
        print(f"Error: Source image not found at {source_path}")
        return

    img = Image.open(source_path)
    # Define standard Windows icon sizes
    icon_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    
    # Save with multiple sizes for high quality
    img.save(output_path, format='ICO', sizes=icon_sizes)
    print(f"Successfully created high-quality icon: {output_path}")

if __name__ == "__main__":
    create_ico()
