
from PIL import Image, ImageOps
from io import BytesIO


def convert_to_jpg(uploaded_image, quality=90):

    with Image.open(uploaded_image) as img:

        img = ImageOps.exif_transpose(img)

        rgba = img.convert("RGBA")

        background = Image.new(
            "RGB",
            rgba.size,
            "white"
        )

        background.paste(
            rgba,
            mask=rgba.getchannel("A")
        )

        output = BytesIO()

        background.save(
            output,
            format="JPEG",
            quality=quality
        )

        output.seek(0)

        return output
