import os
from PIL import Image

# Input and output folders
input_folder = "C:\Users\Admin\Desktop\portfolio-flask\image\lohith wallpaper.jpeg"          # put your images here
output_folder = "resized_images" # output folder

# Create output folder if not exists
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Resize settings
new_size = (300, 300)  # width, height

for file_name in os.listdir(input_folder):
    try:
        # Full path
        file_path = os.path.join(input_folder, file_name)

        # Open image
        with Image.open(file_path) as img:
            # Resize
            resized_img = img.resize(new_size)

            # Save as PNG (you can change format)
            base_name, _ = os.path.splitext(file_name)
            new_file_path = os.path.join(output_folder, f"{base_name}.png")
            resized_img.save(new_file_path, "PNG")

            print(f"✅ Resized and saved: {new_file_path}")

    except Exception as e:
        print(f"❌ Error processing {file_name}: {e}")
