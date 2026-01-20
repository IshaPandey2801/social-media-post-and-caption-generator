const backendStatus = document.getElementById("backendStatus");
const imageStatus = document.getElementById("imageStatus");

async function generateContent() {
    const topic = document.getElementById("topic").value;
    const platform = document.getElementById("platform").value;

    if (!topic) {
        alert("Please enter a topic");
        return;
    }

    const captionEl = document.getElementById("caption");
    const img = document.getElementById("generatedImage");

    captionEl.innerText = "⏳ Generating caption...";
    img.style.display = "none";

    try {
        const response = await fetch("http://127.0.0.1:5000/api/generate-post", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ topic, platform })
        });

        const data = await response.json();

        captionEl.innerText = data.caption;
        img.src = "data:image/png;base64," + data.image;
        img.style.display = "block";

    } catch (error) {
        captionEl.innerText = "❌ Error generating post. Please try again.";
    }
}

async function checkServices() {
    // Backend health
    try {
        const res = await fetch("http://127.0.0.1:5000/health");
        if (res.ok) {
            backendStatus.innerText = "🟢 Backend: Connected";
            backendStatus.className = "status-ok";
        }
    } catch {
        backendStatus.innerText = "🔴 Backend: Disconnected";
        backendStatus.className = "status-error";
    }

    // Image service health
    try {
        const res = await fetch("http://127.0.0.1:5000/api/image-health");
        if (res.ok) {
            imageStatus.innerText = "🟢 Image Service: Connected";
            imageStatus.className = "status-ok";
        }
    } catch {
        imageStatus.innerText = "🔴 Image Service: Disconnected";
        imageStatus.className = "status-error";
    }
}
document.addEventListener("DOMContentLoaded", () => {
    checkServices();
});
