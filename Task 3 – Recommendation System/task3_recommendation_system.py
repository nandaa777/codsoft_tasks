"""
CodSoft AI Internship - Task 4
Recommendation System
Author: Nanda Maheshwar Reddy
Description: A movie recommendation system using:
             1. Content-Based Filtering (genre + rating similarity)
             2. Collaborative Filtering (user-based cosine similarity)
"""

import math
from collections import defaultdict


MOVIES = [
    {"id": 1,  "name": "Inception",          "genres": ["Sci-Fi", "Thriller"],        "rating": 8.8, "year": 2010},
    {"id": 2,  "name": "The Dark Knight",    "genres": ["Action", "Thriller"],        "rating": 9.0, "year": 2008},
    {"id": 3,  "name": "Interstellar",       "genres": ["Sci-Fi", "Drama"],           "rating": 8.6, "year": 2014},
    {"id": 4,  "name": "The Matrix",         "genres": ["Sci-Fi", "Action"],          "rating": 8.7, "year": 1999},
    {"id": 5,  "name": "Avengers: Endgame",  "genres": ["Action", "Adventure"],       "rating": 8.4, "year": 2019},
    {"id": 6,  "name": "La La Land",         "genres": ["Romance", "Drama", "Musical"],"rating": 8.0, "year": 2016},
    {"id": 7,  "name": "Parasite",           "genres": ["Thriller", "Drama"],         "rating": 8.5, "year": 2019},
    {"id": 8,  "name": "The Shawshank Redemption", "genres": ["Drama"],              "rating": 9.3, "year": 1994},
    {"id": 9,  "name": "Forrest Gump",       "genres": ["Drama", "Romance"],          "rating": 8.8, "year": 1994},
    {"id": 10, "name": "Get Out",            "genres": ["Horror", "Thriller"],        "rating": 7.7, "year": 2017},
    {"id": 11, "name": "Spirited Away",      "genres": ["Animation", "Adventure"],    "rating": 8.6, "year": 2001},
    {"id": 12, "name": "The Godfather",      "genres": ["Drama", "Crime"],            "rating": 9.2, "year": 1972},
    {"id": 13, "name": "Hereditary",         "genres": ["Horror", "Drama"],           "rating": 7.3, "year": 2018},
    {"id": 14, "name": "Dune",               "genres": ["Sci-Fi", "Adventure"],       "rating": 8.0, "year": 2021},
    {"id": 15, "name": "Whiplash",           "genres": ["Drama", "Musical"],          "rating": 8.5, "year": 2014},
]

# User ratings: {movie_id: rating (1-5)}
USER_RATINGS = {
    "Alice": {1: 5, 2: 4, 3: 5, 4: 4, 14: 5},
    "Bob":   {5: 5, 2: 5, 4: 3, 11: 4, 1: 3},
    "Carol": {6: 5, 9: 5, 8: 4, 15: 5, 7: 4},
    "David": {7: 5, 10: 4, 13: 5, 12: 4, 2: 3},
    "Emma":  {3: 5, 14: 5, 4: 4, 11: 5, 1: 4},
    "Frank": {8: 5, 9: 4, 12: 5, 6: 3, 15: 4},
    "Grace": {10: 5, 13: 4, 7: 5, 2: 3, 12: 4},
}


# ─────────────────────────────────────────────
# 1. Content-Based Filtering
# ─────────────────────────────────────────────

def content_based_recommend(liked_genres: list, min_rating: float = 7.0, top_n: int = 5) -> list:
    """
    Recommend movies based on genre preferences and rating threshold.
    Uses Jaccard-style genre similarity + normalized rating.
    """
    liked_set = set(liked_genres)
    scored = []

    for movie in MOVIES:
        if movie["rating"] < min_rating:
            continue
        movie_genres = set(movie["genres"])
        genre_overlap = len(liked_set & movie_genres)
        if genre_overlap == 0:
            continue
        genre_sim = genre_overlap / len(liked_set | movie_genres)
        rating_norm = (movie["rating"] - 6.0) / 4.0  # normalize 6-10 to 0-1
        score = 0.7 * genre_sim + 0.3 * rating_norm
        scored.append((movie, round(score * 100, 1)))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_n]


# ─────────────────────────────────────────────
# 2. Collaborative Filtering (User-Based)
# ─────────────────────────────────────────────

def cosine_similarity(ratings_a: dict, ratings_b: dict) -> float:
    """Compute cosine similarity between two user rating vectors."""
    all_ids = set(ratings_a) | set(ratings_b)
    dot = sum(ratings_a.get(i, 0) * ratings_b.get(i, 0) for i in all_ids)
    mag_a = math.sqrt(sum(v ** 2 for v in ratings_a.values()))
    mag_b = math.sqrt(sum(v ** 2 for v in ratings_b.values()))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


def collaborative_recommend(target_user: str, top_n: int = 5) -> list:
    """
    Recommend movies for target_user based on similar users' preferences.
    Uses cosine similarity to find the nearest neighbor.
    """
    if target_user not in USER_RATINGS:
        return []

    target_ratings = USER_RATINGS[target_user]

    # Find most similar user
    similarities = []
    for user, ratings in USER_RATINGS.items():
        if user == target_user:
            continue
        sim = cosine_similarity(target_ratings, ratings)
        similarities.append((user, sim))

    similarities.sort(key=lambda x: x[1], reverse=True)
    best_user, best_sim = similarities[0]
    best_ratings = USER_RATINGS[best_user]

    # Recommend movies the target user hasn't seen
    seen = set(target_ratings.keys())
    movie_lookup = {m["id"]: m for m in MOVIES}
    recs = []
    for movie_id, user_rating in sorted(best_ratings.items(), key=lambda x: x[1], reverse=True):
        if movie_id not in seen and movie_id in movie_lookup:
            recs.append((movie_lookup[movie_id], user_rating, best_user, round(best_sim * 100, 1)))

    return recs[:top_n]


# ─────────────────────────────────────────────
# CLI Interface
# ─────────────────────────────────────────────

DIVIDER   = "=" * 52
THIN_LINE = "-" * 52


def header(title):
    print(f"\n{DIVIDER}")
    print(f"  {title}")
    print(DIVIDER)


def show_content_recs():
    header("Content-Based Filtering")

    all_genres = sorted(set(g for m in MOVIES for g in m["genres"]))

    print("\n  Select genres by number (e.g. 1 3 5):\n")
    for i, g in enumerate(all_genres, 1):
        print(f"    {i:2}. {g}")

    print()
    raw = input("  Your choices: ").strip().split()
    selected_indices = []
    for x in raw:
        if x.isdigit() and 1 <= int(x) <= len(all_genres):
            selected_indices.append(int(x) - 1)

    if not selected_indices:
        print("\n  [!] No valid genre numbers entered. Please try again.")
        return

    liked = [all_genres[i] for i in selected_indices]
    print(f"\n  Genres selected : {', '.join(liked)}")

    print("\n  Minimum rating options:")
    rating_options = [6.0, 7.0, 7.5, 8.0, 8.5, 9.0]
    for i, r in enumerate(rating_options, 1):
        print(f"    {i}. {r}+")
    r_choice = input("\n  Pick a number (default 3 -> 7.5): ").strip()
    if r_choice.isdigit() and 1 <= int(r_choice) <= len(rating_options):
        min_r = rating_options[int(r_choice) - 1]
    else:
        min_r = 7.5
    print(f"  Minimum rating  : {min_r}+")

    recs = content_based_recommend(liked, min_rating=min_r)

    print(f"\n{THIN_LINE}")
    print(f"  Top Recommendations")
    print(THIN_LINE)

    if not recs:
        print("  No matching movies found.")
        print("  Try selecting more genres or a lower rating.\n")
        return

    for i, (movie, score) in enumerate(recs, 1):
        print(f"\n  {i}. {movie['name']} ({movie['year']})")
        print(f"     Rating  : {'*' * round(movie['rating'] / 2)} {movie['rating']}/10")
        print(f"     Genres  : {', '.join(movie['genres'])}")
        print(f"     Match   : {score}%")

    print(f"\n{THIN_LINE}\n")


def show_collab_recs():
    header("Collaborative Filtering  (User-Based)")

    users = list(USER_RATINGS.keys())
    print("\n  Select a user profile by number:\n")
    for i, u in enumerate(users, 1):
        print(f"    {i}. {u}")

    print()
    choice = input("  Your choice: ").strip()
    if not choice.isdigit() or not (1 <= int(choice) <= len(users)):
        print("\n  [!] Invalid selection. Please enter a number from the list.")
        return

    user = users[int(choice) - 1]
    recs = collaborative_recommend(user)

    print(f"\n{THIN_LINE}")
    print(f"  Recommendations for  ->  {user}")
    print(THIN_LINE)

    if not recs:
        print("  No recommendations found.\n")
        return

    for i, (movie, user_rating, sim_user, sim_pct) in enumerate(recs, 1):
        print(f"\n  {i}. {movie['name']} ({movie['year']})")
        print(f"     Rating     : {'*' * round(movie['rating'] / 2)} {movie['rating']}/10")
        print(f"     Genres     : {', '.join(movie['genres'])}")
        print(f"     Rated by   : {sim_user}  ->  {user_rating}/5")
        print(f"     Similarity : {sim_pct}%")

    print(f"\n{THIN_LINE}\n")



def main():
    print("\n" + "=" * 52)
    print("   Recommendation System  |  CodSoft Task 4")
    print("   Author : Nanda Maheshwar Reddy")
    print("=" * 52)

    while True:
        print("\n  What would you like to do?\n")
        print("    1.  Content-Based Recommendations")
        print("    2.  Collaborative Filtering Recommendations")
        print("    3.  Exit")
        print()
        choice = input("  Enter choice (1 / 2 / 3): ").strip()

        if choice == "1":
            show_content_recs()
        elif choice == "2":
            show_collab_recs()
        elif choice == "3":
            print("\n  Goodbye! Happy watching!\n")
            break
        else:
            print("\n  [!] Invalid input. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
