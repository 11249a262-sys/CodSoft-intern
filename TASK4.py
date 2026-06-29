import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie Dataset
movies = {
    "Movie": [
        "Avatar",
        "Titanic",
        "Avengers",
        "Iron Man",
        "Doctor Strange",
        "The Notebook",
        "Interstellar",
        "The Dark Knight",
        "Inception",
        "Endgame"
    ],

    "Genre": [
        "Action Adventure Sci-Fi",
        "Romance Drama",
        "Action Superhero",
        "Action Superhero",
        "Action Fantasy Superhero",
        "Romance Drama",
        "Sci-Fi Adventure",
        "Action Crime",
        "Sci-Fi Thriller",
        "Action Superhero"
    ]
}

df = pd.DataFrame(movies)

# Convert text to vectors
cv = CountVectorizer()
matrix = cv.fit_transform(df["Genre"])

# Similarity
similarity = cosine_similarity(matrix)

def recommend(movie_name):

    movie_name = movie_name.lower()

    if movie_name not in df["Movie"].str.lower().values:
        print("\nMovie Not Found!")
        return

    movie_index = df[df["Movie"].str.lower() == movie_name].index[0]

    distances = list(enumerate(similarity[movie_index]))

    distances = sorted(
        distances,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:\n")

    count = 0

    for movie in distances:

        if movie[0] != movie_index:
            print(df.iloc[movie[0]].Movie)
            count += 1

        if count == 5:
            break


print("========== Movie Recommendation System ==========\n")

while True:

    movie = input("Enter Movie Name: ")

    recommend(movie)

    choice = input("\nDo you want another recommendation? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThank You!")
        break