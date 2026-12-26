import os
from PIL import Image, ImageEnhance, ImageFilter

path = "./images"
path_out = "./edited-images"

for file_name in os.listdir(path):
    image = Image.open(os.path.join(path, file_name))

    edit = ImageEnhance.Color(image).enhance(1.5)

    new_file_name, extension = os.path.splitext(file_name)

    edit.save(os.path.join(path_out, f"{new_file_name}_edited{extension}"))
