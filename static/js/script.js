
const input = document.getElementById("id_images");
const fileList = document.getElementById("fileList");
const uploadBox = document.getElementById("uploadBox");

const form = document.getElementById("converterForm");
const convertBtn = document.getElementById("convertBtn");

const successMessage = document.getElementById("successMessage");
const errorMessage = document.getElementById("errorMessage");


function showFiles(files) {

    fileList.innerHTML = "";

    const items = Array.from(files);

    if (!items.length) {
        return;
    }

    const title = document.createElement("strong");

    title.textContent =
        items.length + " تصویر انتخاب شد:";

    fileList.appendChild(title);

    items.forEach(file => {

        const item = document.createElement("div");

        item.textContent = "📷 " + file.name;

        fileList.appendChild(item);

    });

}


// انتخاب تصاویر
input.addEventListener("change", function () {

    showFiles(this.files);

    successMessage.style.display = "none";
    errorMessage.style.display = "none";

});


// شروع کشیدن فایل روی کادر
uploadBox.addEventListener("dragover", function (event) {

    event.preventDefault();

    uploadBox.classList.add("dragover");

});


// خارج شدن فایل از کادر
uploadBox.addEventListener("dragleave", function () {

    uploadBox.classList.remove("dragover");

});


// رها کردن تصاویر داخل کادر
uploadBox.addEventListener("drop", function (event) {

    event.preventDefault();

    uploadBox.classList.remove("dragover");

    input.files = event.dataTransfer.files;

    showFiles(input.files);

});


// ارسال تصاویر به سرور
form.addEventListener("submit", async function (event) {

    event.preventDefault();

    successMessage.style.display = "none";
    errorMessage.style.display = "none";

    if (input.files.length === 0) {

        errorMessage.textContent =
            "لطفاً ابتدا تصاویر خود را انتخاب کن.";

        errorMessage.style.display = "block";

        return;

    }

    convertBtn.disabled = true;

    convertBtn.textContent =
        "در حال تبدیل تصاویر...";

    try {

        const response = await fetch(
            window.location.href,
            {
                method: "POST",
                body: new FormData(form)
            }
        );

        const contentType =
            response.headers.get("content-type") || "";

        if (
            response.ok &&
            contentType.includes("application/zip")
        ) {

            const blob = await response.blob();

            const url = window.URL.createObjectURL(blob);

            const link = document.createElement("a");

            link.href = url;

            link.download = "DevRezaRamzi_Images.zip";

            document.body.appendChild(link);

            link.click();

            link.remove();

            window.URL.revokeObjectURL(url);

            successMessage.style.display = "block";

        } else {

            const data = await response.json();

            let messages = [];

            if (data.errors) {

                Object.values(data.errors).forEach(errors => {

                    errors.forEach(error => {

                        messages.push(error.message);

                    });

                });

            }

            errorMessage.textContent =
                messages.join(" | ") ||
                "خطایی هنگام تبدیل تصاویر رخ داد.";

            errorMessage.style.display = "block";

        }

    } catch (error) {

        errorMessage.textContent =
            "ارتباط با سرور برقرار نشد. دوباره تلاش کن.";

        errorMessage.style.display = "block";

    } finally {

        convertBtn.disabled = false;

        convertBtn.textContent =
            "تبدیل تصاویر به JPG";

    }

});
