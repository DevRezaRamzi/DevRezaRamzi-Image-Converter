
from django import forms


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):

    def __init__(self, *args, **kwargs):
        kwargs.setdefault(
            "widget",
            MultipleFileInput()
        )
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):

        single_file_clean = super().clean

        if isinstance(data, (list, tuple)):
            result = [
                single_file_clean(file, initial)
                for file in data
            ]
        else:
            result = [
                single_file_clean(data, initial)
            ]

        return result


class ImageUploadForm(forms.Form):

    images = MultipleFileField(
        label="انتخاب تصاویر",
        widget=MultipleFileInput(
            attrs={
                "multiple": True,
                "accept": ".webp,.png,.jfif"
            }
        )
    )

    def clean_images(self):

        images = self.cleaned_data["images"]

        if len(images) > 50:
            raise forms.ValidationError(
                "حداکثر 50 تصویر مجاز است."
            )

        allowed_extensions = [
            ".webp",
            ".png",
            ".jfif"
        ]

        for image in images:

            extension = "." + image.name.rsplit(
                ".",
                1
            )[-1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    "فقط تصاویر WEBP و PNG و JFIF مجاز هستند."
                )

        return images
