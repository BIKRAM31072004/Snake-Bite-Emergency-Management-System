document.addEventListener("DOMContentLoaded", function () {
    const video = document.getElementById("camera-stream");
    const canvas = document.getElementById("snapshot-canvas");
    const captureBtn = document.getElementById("capture-btn");
    const photoInput = document.getElementById("bite_photo_input");
    const previewImg = document.getElementById("photo-preview");
    const startCameraBtn = document.getElementById("start-camera-btn");

    let streamInstance = null;

    if (startCameraBtn) {
        startCameraBtn.addEventListener("click", async function (e) {
            e.preventDefault();
            try {
                streamInstance = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" }, audio: false });
                video.srcObject = streamInstance;
                video.style.display = "block";
                captureBtn.style.display = "inline-block";
                startCameraBtn.style.display = "none";
            } catch (err) {
                alert("Camera access denied or unavailable.");
            }
        });
    }

    if (captureBtn) {
        captureBtn.addEventListener("click", function (e) {
            e.preventDefault();
            const context = canvas.getContext("2d");
            canvas.width = video.videoWidth || 640;
            canvas.height = video.videoHeight || 480;
            context.drawImage(video, 0, 0, canvas.width, canvas.height);

            canvas.toBlob(function (blob) {
                const file = new File([blob], "bite_capture.jpg", { type: "image/jpeg" });
                const dataTransfer = new DataTransfer();
                dataTransfer.items.add(file);
                photoInput.files = dataTransfer.files;

                previewImg.src = URL.createObjectURL(blob);
                previewImg.style.display = "block";
                
                if (streamInstance) {
                    streamInstance.getTracks().forEach(track => track.stop());
                    video.style.display = "none";
                    captureBtn.style.display = "none";
                }
            }, "image/jpeg");
        });
    }
});