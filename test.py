from PIL import Image, ImageEnhance

# Input file path
input_path = "C:/Users/Shane/Desktop/program/baron.jpg"

# Output file path
output_path = "C:/Users/Shane/Desktop/program/baron.pdf"

# Open the image
image = Image.open(input_path)

# Enhance contrast
enhancer = ImageEnhance.Contrast(image)
image = enhancer.enhance(1.5)# 1.0 = no change, >1.0 = higher contrast

# Enhance sharpness
sharpness = ImageEnhance.Sharpness(image)
image = sharpness.enhance(2.0) # 1.0 = normal, >1,0 = sharpened

# Convert to RGB and save as PDF
image.convert("RGB").save(output_path, "PDF")

print("PDF saved in 'program' folder with improved quality!")
