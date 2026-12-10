
from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
from deepface import DeepFace
from urllib.parse import quote
import requests

from recommender import recommend_movies

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze_emotion():
    try:
        if "photo" not in request.files:
            return jsonify({"error": "No photo uploaded."}), 400

        photo = request.files["photo"]

        image_bytes = np.frombuffer(photo.read(), np.uint8)
        image = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

        if image is None:
            return jsonify({"error": "Invalid image."}), 400

        result = DeepFace.analyze(
            image,
            actions=["emotion"],
            enforce_detection=True
        )

        emotion = result[0]["dominant_emotion"]

        return jsonify({"emotion": emotion})

    except Exception as e:
        print("Emotion detection error:", e)
        return jsonify({"error": "Could not detect your mood. Try another photo with your face clearly visible."}), 500


def get_movie_poster(title, year):
    try:
        url = (
            "https://v3-cinemeta.strem.io/catalog/movie/top/"
            f"search={quote(title)}.json"
        )

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        movies = response.json().get("metas", [])

        for movie in movies:
            if (
                movie.get("name", "").lower() == title.lower()
                and str(movie.get("year", "")) == str(year)
            ):
                return movie.get("poster")

        for movie in movies:
            if movie.get("name", "").lower() == title.lower():
                return movie.get("poster")

    except Exception as e:
        print("Poster error:", e)

    return None


@app.route("/api/recommend", methods=["POST"])
def get_recommendations():
    try:
        data = request.get_json()

        emotion = data.get("emotion")
        industry = data.get("industry")
        genre = data.get("genre")

        movies = recommend_movies(emotion, industry, genre)

        recommendations = []

        for movie in movies:
            title = movie.get("title")
            year = movie.get("year")

            recommendations.append({
                "title": title,
                "year": year,
                "genre": movie.get("genre"),
                "industry": movie.get("industry"),
                "poster": get_movie_poster(title, year)
            })

        return jsonify({"movies": recommendations})

    except Exception as e:
        print("Recommendation error:", e)
        return jsonify({"error": "Could not generate recommendations."}), 500


if __name__ == "__main__":
    app.run(debug=True)
