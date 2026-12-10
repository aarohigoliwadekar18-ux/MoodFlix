
movies = [
    # HOLLYWOOD
    {"title": "The Intern", "industry": "Hollywood", "genre": "Comedy", "year": 2015},
    {"title": "Paddington 2", "industry": "Hollywood", "genre": "Comedy", "year": 2017},
    {"title": "Legally Blonde", "industry": "Hollywood", "genre": "Comedy", "year": 2001},
    {"title": "Chef", "industry": "Hollywood", "genre": "Feel-good", "year": 2014},
    {"title": "Little Miss Sunshine", "industry": "Hollywood", "genre": "Feel-good", "year": 2006},
    {"title": "The Secret Life of Walter Mitty", "industry": "Hollywood", "genre": "Adventure", "year": 2013},
    {"title": "Jumanji", "industry": "Hollywood", "genre": "Adventure", "year": 2017},
    {"title": "The Pursuit of Happyness", "industry": "Hollywood", "genre": "Inspirational", "year": 2006},
    {"title": "Hidden Figures", "industry": "Hollywood", "genre": "Inspirational", "year": 2016},

    # BOLLYWOOD
    {"title": "3 Idiots", "industry": "Bollywood", "genre": "Comedy", "year": 2009},
    {"title": "Hera Pheri", "industry": "Bollywood", "genre": "Comedy", "year": 2000},
    {"title": "PK", "industry": "Bollywood", "genre": "Comedy", "year": 2014},
    {"title": "Queen", "industry": "Bollywood", "genre": "Feel-good", "year": 2013},
    {"title": "Zindagi Na Milegi Dobara", "industry": "Bollywood", "genre": "Feel-good", "year": 2011},
    {"title": "Piku", "industry": "Bollywood", "genre": "Feel-good", "year": 2015},
    {"title": "Dangal", "industry": "Bollywood", "genre": "Inspirational", "year": 2016},
    {"title": "Chak De! India", "industry": "Bollywood", "genre": "Inspirational", "year": 2007},
    {"title": "English Vinglish", "industry": "Bollywood", "genre": "Inspirational", "year": 2012},
]

# Different recommendations for different emotions
emotion_genres = {
    "happy": ["Comedy", "Feel-good"],
    "sad": ["Inspirational"],
    "angry": ["Feel-good", "Comedy"],
    "fear": ["Adventure"],
    "surprise": ["Inspirational", "Adventure"],
    "disgust": ["Comedy"],
    "neutral": ["Adventure", "Feel-good"],
}

def recommend_movies(emotion, preference, genre="Any"):
    emotion = emotion.lower()
    preferred_genres = emotion_genres.get(emotion, ["Comedy", "Feel-good"])

    filtered_movies = [
        movie for movie in movies
        if movie["industry"] == preference
    ]

    if genre != "Any":
        filtered_movies = [
            movie for movie in filtered_movies
            if movie["genre"] == genre
        ]

    # Prioritise genres that match the detected emotion
    matching = [
        movie for movie in filtered_movies
        if movie["genre"] in preferred_genres
    ]

    other_movies = [
        movie for movie in filtered_movies
        if movie["genre"] not in preferred_genres
    ]

    return (matching + other_movies)[:5]
