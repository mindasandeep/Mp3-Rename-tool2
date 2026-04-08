from PIL import Image, ImageDraw
import os

# Create a music note icon
size = 256
img = Image.new('RGB', (size, size), color=(255, 255, 255))
draw = ImageDraw.Draw(img)

# Draw a cyan/blue background circle
draw.ellipse([10, 10, size-10, size-10], fill=(30, 144, 255), outline=(0, 102, 204))

# Draw musical note
# First note head
draw.ellipse([80, 140, 130, 190], fill=(0, 255, 255), outline=(0, 200, 200))
# Second note head
draw.ellipse([150, 160, 200, 210], fill=(0, 255, 255), outline=(0, 200, 200))

# Connecting stem
draw.rectangle([125, 70, 145, 160], fill=(0, 255, 255))
draw.rectangle([195, 90, 215, 160], fill=(0, 255, 255))

# Beam connecting notes
draw.polygon([(125, 70), (215, 90), (215, 110), (125, 90)], fill=(0, 255, 255))

# Save as ICO
img.save('mp3_icon.ico')
print("Icon created successfully: mp3_icon.ico")
