
def add_movies(industry, genre, titles):
    return [
        {
            "title": title,
            "industry": industry,
            "genre": genre,
            "year": year
        }
        for title, year in titles
    ]


movies = []

# ------------------------------------
# HOLLYWOOD
# ------------------------------------

movies += add_movies("Hollywood", "Comedy", [
    ("The Intern", 2015),
    ("Paddington 2", 2017),
    ("Legally Blonde", 2001),
    ("The Hangover", 2009),
    ("Crazy Rich Asians", 2018),
    ("Game Night", 2018),
    ("Bridesmaids", 2011),
    ("School of Rock", 2003),
    ("21 Jump Street", 2012),
    ("The Devil Wears Prada", 2006)
])

movies += add_movies("Hollywood", "Feel-good", [
    ("Chef", 2014),
    ("Little Miss Sunshine", 2006),
    ("About Time", 2013),
    ("The Holiday", 2006),
    ("Wonder", 2017),
    ("The Intouchables", 2011),
    ("The Hundred-Foot Journey", 2014),
    ("The Peanut Butter Falcon", 2019),
    ("Sing Street", 2016),
    ("The Way Way Back", 2013)
])

movies += add_movies("Hollywood", "Adventure", [
    ("The Secret Life of Walter Mitty", 2013),
    ("Jumanji", 2017),
    ("Jungle Cruise", 2021),
    ("The Mummy", 1999),
    ("Pirates of the Caribbean", 2003),
    ("Life of Pi", 2012),
    ("Uncharted", 2022),
    ("Indiana Jones: Raiders of the Lost Ark", 1981),
    ("Dungeons & Dragons: Honor Among Thieves", 2023),
    ("The Lost City", 2022)
])

movies += add_movies("Hollywood", "Inspirational", [
    ("The Pursuit of Happyness", 2006),
    ("Hidden Figures", 2016),
    ("Rocky", 1976),
    ("The Blind Side", 2009),
    ("October Sky", 1999),
    ("The King's Speech", 2010),
    ("A Beautiful Mind", 2001),
    ("The Theory of Everything", 2014),
    ("Remember the Titans", 2000),
    ("The Shawshank Redemption", 1994)
])

movies += add_movies("Hollywood", "Mystery", [
    ("Knives Out", 2019),
    ("Glass Onion", 2022),
    ("Murder on the Orient Express", 2017),
    ("Enola Holmes", 2020),
    ("Sherlock Holmes", 2009),
    ("See How They Run", 2022),
    ("The Kid Detective", 2020),
    ("The Hateful Eight", 2015)
])

movies += add_movies("Hollywood", "Thriller", [
    ("Shutter Island", 2010),
    ("Gone Girl", 2014),
    ("Prisoners", 2013),
    ("Se7en", 1995),
    ("Zodiac", 2007),
    ("Nightcrawler", 2014),
    ("The Silence of the Lambs", 1991),
    ("The Girl with the Dragon Tattoo", 2011),
    ("A Quiet Place", 2018),
    ("The Invisible Man", 2020)
])


# ------------------------------------
# BOLLYWOOD
# ------------------------------------

movies += add_movies("Bollywood", "Comedy", [
    ("3 Idiots", 2009),
    ("Hera Pheri", 2000),
    ("PK", 2014),
    ("Dhamaal", 2007),
    ("Chup Chup Ke", 2006),
    ("Bhool Bhulaiyaa", 2007),
    ("Fukrey", 2013),
    ("Bareilly Ki Barfi", 2017),
    ("Badhaai Ho", 2018),
    ("Munna Bhai M.B.B.S.", 2003)
])

movies += add_movies("Bollywood", "Feel-good", [
    ("Queen", 2013),
    ("Zindagi Na Milegi Dobara", 2011),
    ("Piku", 2015),
    ("Wake Up Sid", 2009),
    ("Kapoor & Sons", 2016),
    ("Qarib Qarib Singlle", 2017),
    ("Dear Zindagi", 2016),
    ("Karwaan", 2018),
    ("Nil Battey Sannata", 2016),
    ("Dum Laga Ke Haisha", 2015)
])

movies += add_movies("Bollywood", "Adventure", [
    ("Jagga Jasoos", 2017),
    ("Baahubali: The Beginning", 2015),
    ("Baahubali 2: The Conclusion", 2017),
    ("Krrish", 2006),
    ("Krrish 3", 2013),
    ("Dhoom 2", 2006),
    ("Bang Bang!", 2014),
    ("Thugs of Hindostan", 2018),
    ("Brahmastra", 2022),
    ("Adipurush", 2023)
])

movies += add_movies("Bollywood", "Inspirational", [
    ("Dangal", 2016),
    ("Chak De! India", 2007),
    ("English Vinglish", 2012),
    ("Mary Kom", 2014),
    ("Bhaag Milkha Bhaag", 2013),
    ("Iqbal", 2005),
    ("Super 30", 2019),
    ("12th Fail", 2023),
    ("Swades", 2004),
    ("Taare Zameen Par", 2007),
    ("Udaan", 2010),
    ("Manjhi: The Mountain Man", 2015)
])

movies += add_movies("Bollywood", "Mystery", [
    ("Talaash", 2012),
    ("Kahaani", 2012),
    ("Andhadhun", 2018),
    ("Drishyam", 2015),
    ("Badla", 2019),
    ("Ittefaq", 2017),
    ("Jaane Jaan", 2023),
    ("Raat Akeli Hai", 2020),
    ("Gupt", 1997),
    ("Detective Byomkesh Bakshy!", 2015)
])

movies += add_movies("Bollywood", "Thriller", [
    ("A Wednesday!", 2008),
    ("Special 26", 2013),
    ("Baby", 2015),
    ("Raazi", 2018),
    ("NH10", 2015),
    ("Article 15", 2019),
    ("Ek Hasina Thi", 2004),
    ("Johnny Gaddaar", 2007),
    ("Badlapur", 2015),
    ("Mardaani", 2014)
])


# ------------------------------------
# EMOTION-BASED RECOMMENDATIONS
# ------------------------------------

emotion_genres = {
    "happy": ["Comedy", "Feel-good"],
    "sad": ["Inspirational", "Feel-good"],
    "angry": ["Feel-good", "Comedy"],
    "fear": ["Adventure", "Comedy"],
    "surprise": ["Mystery", "Adventure"],
    "disgust": ["Comedy", "Feel-good"],
    "neutral": ["Adventure", "Mystery", "Feel-good"],
}


def recommend_movies(emotion, preference, genre="Any"):

    emotion = emotion.lower()
    preferred_genres = emotion_genres.get(
        emotion,
        ["Comedy", "Feel-good"]
    )

    filtered_movies = [
        movie for movie in movies
        if movie["industry"] == preference
    ]

    # Apply genre filter if selected
    if genre != "Any":
        filtered_movies = [
            movie for movie in filtered_movies
            if movie["genre"] == genre
        ]

    # Prioritise movies matching the detected emotion
    matching = [
        movie for movie in filtered_movies
        if movie["genre"] in preferred_genres
    ]

    other_movies = [
        movie for movie in filtered_movies
        if movie["genre"] not in preferred_genres
    ]

    # Return up to 10 recommendations
    return (matching + other_movies)[:10]
