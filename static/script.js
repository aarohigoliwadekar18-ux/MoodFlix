
const cameraButton = document.getElementById("cameraButton");
const photoUpload = document.getElementById("photoUpload");
const detectButton = document.getElementById("detectButton");
const recommendButton = document.getElementById("recommendButton");

const cameraVideo = document.getElementById("cameraVideo");
const previewImage = document.getElementById("previewImage");
const captureCanvas = document.getElementById("captureCanvas");
const cameraPlaceholder = document.getElementById("cameraPlaceholder");
const cameraFrame = document.querySelector(".camera-frame");

const cameraMessage = document.getElementById("cameraMessage");
const detectedResult = document.getElementById("detectedResult");
const detectedMood = document.getElementById("detectedMood");
const quizMessage = document.getElementById("quizMessage");

const resultsSection = document.getElementById("resultsSection");
const movieGrid = document.getElementById("movieGrid");
const resultsSubtitle = document.getElementById("resultsSubtitle");

let cameraStream = null;
let selectedPhoto = null;
let detectedEmotion = null;
let selectedIndustry = "Hollywood";
let selectedGenre = "Any";

// ------------------------------------
// CAMERA
// ------------------------------------

cameraButton.addEventListener("click", async () => {
    if (cameraStream) {
        stopCamera();
        return;
    }

    try {
        cameraStream = await navigator.mediaDevices.getUserMedia({
            video: {
                facingMode: "user"
            },
            audio: false
        });

        cameraVideo.srcObject = cameraStream;
        cameraVideo.classList.add("active");
        previewImage.classList.remove("active");
        cameraPlaceholder.style.display = "none";
        cameraFrame.classList.add("active");

        selectedPhoto = null;
        detectButton.disabled = false;
        cameraButton.textContent = "× Close camera";
        cameraMessage.textContent = "Position your face and click Detect my mood.";

    } catch (error) {
        console.error(error);
        cameraMessage.textContent =
            "Could not access your camera. Please allow camera permission or upload a photo.";
    }
});

function stopCamera() {
    if (cameraStream) {
        cameraStream.getTracks().forEach(track => track.stop());
        cameraStream = null;
    }

    cameraVideo.srcObject = null;
    cameraVideo.classList.remove("active");
    cameraFrame.classList.remove("active");
    cameraPlaceholder.style.display = "block";
    cameraButton.textContent = "◎ Open camera";
}

// ------------------------------------
// PHOTO UPLOAD
// ------------------------------------

photoUpload.addEventListener("change", (event) => {
    const file = event.target.files[0];

    if (!file) return;

    if (!file.type.startsWith("image/")) {
        cameraMessage.textContent = "Please select a valid image file.";
        return;
    }

    selectedPhoto = file;

    stopCamera();

    const imageURL = URL.createObjectURL(file);

    previewImage.src = imageURL;
    previewImage.classList.add("active");
    cameraPlaceholder.style.display = "none";

    detectButton.disabled = false;
    cameraMessage.textContent = "Photo selected. Ready to detect your mood.";

    detectedResult.hidden = true;
    detectedEmotion = null;
    quizMessage.textContent = "Detect your mood first to continue.";
});

// ------------------------------------
// CAPTURE CAMERA IMAGE
// ------------------------------------

function captureCameraImage() {
    if (!cameraVideo.videoWidth || !cameraVideo.videoHeight) {
        throw new Error("Camera is not ready yet. Please try again.");
    }

    captureCanvas.width = cameraVideo.videoWidth;
    captureCanvas.height = cameraVideo.videoHeight;

    const context = captureCanvas.getContext("2d");

    context.drawImage(
        cameraVideo,
        0,
        0,
        captureCanvas.width,
        captureCanvas.height
    );

    return new Promise((resolve, reject) => {
        captureCanvas.toBlob((blob) => {
            if (blob) {
                resolve(blob);
            } else {
                reject(new Error("Could not capture the image."));
            }
        }, "image/jpeg");
    });
}

// ------------------------------------
// DETECT EMOTION
// ------------------------------------

detectButton.addEventListener("click", async () => {
    try {
        let photoToSend = selectedPhoto;

        if (cameraStream) {
            photoToSend = await captureCameraImage();
        }

        if (!photoToSend) {
            cameraMessage.textContent = "Please open the camera or upload a photo first.";
            return;
        }

        detectButton.disabled = true;
        detectButton.textContent = "Analysing your expression...";

        const formData = new FormData();
        formData.append("photo", photoToSend, "photo.jpg");

        const response = await fetch("/api/analyze", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Emotion detection failed.");
        }

        if (!data.emotion) {
            throw new Error("No emotion was returned. Please try another photo.");
        }

        detectedEmotion = data.emotion;

        detectedMood.textContent = detectedEmotion;
        detectedResult.hidden = false;

        cameraMessage.textContent = "Mood detected successfully!";
        quizMessage.textContent = "Great! Now choose your movie preferences.";

        stopCamera();

        document.querySelector(".quiz-panel").scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

    } catch (error) {
        console.error(error);
        cameraMessage.textContent = error.message;
    } finally {
        detectButton.disabled = false;
        detectButton.textContent = "Detect my mood →";
    }
});

// ------------------------------------
// INDUSTRY SELECTION
// ------------------------------------

const industryButtons = document.querySelectorAll(
    "#industryChoices .choice-card"
);

industryButtons.forEach(button => {
    button.addEventListener("click", () => {
        industryButtons.forEach(item => {
            item.classList.remove("selected");
        });

        button.classList.add("selected");
        selectedIndustry = button.dataset.value;
    });
});

// ------------------------------------
// GENRE SELECTION
// ------------------------------------

const genreButtons = document.querySelectorAll(
    "#genreChoices .genre-chip"
);

genreButtons.forEach(button => {
    button.addEventListener("click", () => {
        genreButtons.forEach(item => {
            item.classList.remove("selected");
        });

        button.classList.add("selected");
        selectedGenre = button.dataset.value;
    });
});

// ------------------------------------
// GET MOVIE RECOMMENDATIONS
// ------------------------------------

recommendButton.addEventListener("click", async () => {
    if (!detectedEmotion) {
        quizMessage.textContent = "Please detect your mood before finding movies.";
        document.querySelector(".camera-panel").scrollIntoView({
            behavior: "smooth",
            block: "center"
        });
        return;
    }

    try {
        recommendButton.disabled = true;
        recommendButton.textContent = "Finding your movies...";

        resultsSection.hidden = false;
        movieGrid.innerHTML =
            '<div class="loading-message">Finding movies for your mood... ✳</div>';

        resultsSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

        const response = await fetch("/api/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                emotion: detectedEmotion,
                industry: selectedIndustry,
                genre: selectedGenre
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Could not get recommendations.");
        }

        const movies = data.movies || [];

        if (movies.length === 0) {
            movieGrid.innerHTML =
                '<div class="empty-message">No movies found for this combination. Try another genre!</div>';
        } else {
            displayMovies(movies);
        }

        resultsSubtitle.textContent =
            `Based on your ${detectedEmotion} mood · ${selectedIndustry} · ${selectedGenre}`;

    } catch (error) {
        console.error(error);

        movieGrid.innerHTML =
            `<div class="error-message">${escapeHTML(error.message)}</div>`;

    } finally {
        recommendButton.disabled = false;
        recommendButton.innerHTML = 'Find my movies <span>↗</span>';
    }
});

// ------------------------------------
// DISPLAY MOVIE CARDS
// ------------------------------------

function displayMovies(movies) {
    movieGrid.innerHTML = "";

    movies.forEach(movie => {
        const card = document.createElement("article");
        card.className = "movie-card";

        const poster = document.createElement("div");
        poster.className = "movie-poster";

        if (movie.poster) {
            const image = document.createElement("img");
            image.src = movie.poster;
            image.alt = movie.title || "Movie poster";
            image.loading = "lazy";

            image.onerror = () => {
                poster.innerHTML = "";
                const fallback = document.createElement("div");
                fallback.className = "poster-fallback";
                fallback.textContent = movie.title || "Movie";
                poster.appendChild(fallback);
            };

            poster.appendChild(image);
        } else {
            const fallback = document.createElement("div");
            fallback.className = "poster-fallback";
            fallback.textContent = movie.title || "Movie";
            poster.appendChild(fallback);
        }

        const info = document.createElement("div");
        info.className = "movie-info";

        const category = document.createElement("div");
        category.className = "movie-category";
        category.textContent = movie.genre || "Movie";

        const title = document.createElement("h3");
        title.textContent = movie.title || "Untitled movie";

        const meta = document.createElement("div");
        meta.className = "movie-meta";

        const details = [
            movie.year,
            movie.industry
        ].filter(Boolean);

        meta.textContent = details.join(" · ");

        info.appendChild(category);
        info.appendChild(title);
        info.appendChild(meta);

        card.appendChild(poster);
        card.appendChild(info);

        movieGrid.appendChild(card);
    });
}

// ------------------------------------
// TRY ANOTHER COMBINATION
// ------------------------------------

document.getElementById("tryAgainButton").addEventListener("click", () => {
    resultsSection.hidden = true;

    document.querySelector(".quiz-panel").scrollIntoView({
        behavior: "smooth",
        block: "center"
    });
});

// ------------------------------------
// SAFE TEXT DISPLAY
// ------------------------------------

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, character => {
        const entities = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        };

        return entities[character];
    });
}
