
const form = document.getElementById("orderForm");

function getCookie(name) {
    const cookies = document.cookie.split("; ");

    for (let cookie of cookies) {
        if (cookie.startsWith(name + "=")) {
            return decodeURIComponent(
                cookie.substring(name.length + 1)
            );
        }
    }

    return null;
}

form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const mobile = document.getElementById("mobile").value.trim();
    const file = document.getElementById("document").files[0];

    if (name.length < 2) {
        alert("Enter a valid name");
        return;
    }

    if (!/^[0-9]{10}$/.test(mobile)) {
        alert("Enter a valid 10-digit mobile number");
        return;
    }

    if (!file) {
        alert("Please select a document");
        return;
    }

    const allowedTypes = [
        "application/pdf",
        "image/jpeg",
        "image/png"
    ];

    if (!allowedTypes.includes(file.type)) {
        alert("Only PDF, JPG and PNG files are allowed");
        return;
    }

    try {

        // Get CSRF cookie
        await fetch("http://127.0.0.1:8000/api/csrf/", {
            credentials: "include"
        });

        const csrfToken = getCookie("csrftoken");

        if (!csrfToken) {
            throw new Error("CSRF token not found");
        }

        // Prepare form data
        const formData = new FormData();

        formData.append("name", name);
        formData.append("mobile", mobile);
        formData.append("document", file);
        formData.append("copies",document.getElementById("copies").value);
        formData.append("colour",document.getElementById("colour").value);
        formData.append("side",document.getElementById("side").value);
        formData.append("pages",document.getElementById("pages").value);

        // Send fil to Django
        const response = await fetch(
            "http://127.0.0.1:8000/api/upload/",
            {
                method: "POST",

                credentials: "include",

                headers: {
                    "X-CSRFToken": csrfToken
                },

                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Upload failed");
        }

        alert(data.message);

        console.log("Order Details:", data);

        form.reset();

    } catch (error) {

        console.error("Error:", error);
        alert(error.message);

    }

});


