import os

from PIL import Image, ImageEnhance


def main():
    path = "./images"
    path_out = "./edited-images"

    # Loop through each file in images folder
    for file_name in os.listdir(path):
        # Retrieve current image
        image = Image.open(os.path.join(path, file_name))

        # Create color-enhanced edit of the image
        edit = ImageEnhance.Color(image).enhance(1.5)

        # Retrieve the image's file name and extension
        file_name, extension = os.path.splitext(file_name)

        # Save edit into the edited-images folder with original image details
        edit.save(os.path.join(path_out, f"{file_name}_edited{extension}"))


if __name__ == "__main__":
    main()