
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

from zipfile import ZipFile
from io import BytesIO

from .forms import ImageUploadForm
from .converter import convert_to_jpg


def home(request):

    if request.method == "POST":

        form = ImageUploadForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            uploaded_images = form.cleaned_data["images"]

            zip_buffer = BytesIO()

            try:

                with ZipFile(
                    zip_buffer,
                    "w"
                ) as zip_file:

                    used_names = set()

                    for image in uploaded_images:

                        converted_image = convert_to_jpg(image)

                        original_name = image.name.rsplit(
                            ".",
                            1
                        )[0]

                        output_name = original_name + ".jpg"

                        counter = 1

                        while output_name.lower() in used_names:
                            output_name = (
                                f"{original_name}_{counter}.jpg"
                            )
                            counter += 1

                        used_names.add(output_name.lower())

                        zip_file.writestr(
                            output_name,
                            converted_image.getvalue()
                        )

                zip_buffer.seek(0)

                response = HttpResponse(
                    zip_buffer.getvalue(),
                    content_type="application/zip"
                )

                response["Content-Disposition"] = (
                    'attachment; filename="DevRezaRamzi_Images.zip"'
                )

                return response

            except Exception:
                return JsonResponse(
                    {
                        "errors": {
                            "images": [
                                {
                                    "message": "یکی از تصاویر قابل تبدیل نیست. لطفاً سالم بودن فایل‌ها را بررسی کن."
                                }
                            ]
                        }
                    },
                    status=400
                )

        return JsonResponse(
            {
                "errors": form.errors.get_json_data()
            },
            status=400
        )

    else:

        form = ImageUploadForm()

    return render(
        request,
        "converter/home.html",
        {"form": form}
    )
