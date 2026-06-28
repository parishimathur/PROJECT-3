from image_generator import generate_image
from PIL import Image

prompt = input("Enter image description: ")

width = input("Enter width (example 1024): ")

height = input("Enter height (example 1024): ")


try:

    # generate image
    file_path = generate_image(
        prompt,
        width,
        height
    )

    print("Image generated successfully")

    # open image
    img = Image.open(file_path)

    img.show()

except Exception as e:

    print("Error:", e)