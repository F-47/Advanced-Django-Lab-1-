import csv
import os
from datetime import datetime
from django.db import transaction
from .models import User, Movie, Rating, Tag

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_users(reset=False):
    print("▶ Loading users...")
    if reset:
        User.objects.all().delete()

    user_ids = set()
    for filename in ['ratings.csv', 'tags.csv']:
        path = os.path.join(BASE_DIR, 'db', filename)
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                user_ids.add(int(row['userId']))

    existing_ids = set(User.objects.values_list('id', flat=True))
    new_users = [User(id=uid) for uid in user_ids if uid not in existing_ids]

    User.objects.bulk_create(new_users, batch_size=2000, ignore_conflicts=True)
    print(f"✅ Inserted {len(new_users)} new users.")


def load_movies(reset=False):
    print("▶ Loading movies...")
    if reset:
        Movie.objects.all().delete()

    path = os.path.join(BASE_DIR, 'db', 'movies.csv')
    movies = []

    with open(path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            year = int(row['title'][-5:-1]) if row['title'][-5:-1].isdigit() else 0
            movies.append(Movie(
                id=int(row['movieId']),
                title=row['title'],
                year=year,
                genres=row['genres']
            ))

    existing_ids = set(Movie.objects.values_list('id', flat=True))
    new_movies = [m for m in movies if m.id not in existing_ids]

    Movie.objects.bulk_create(new_movies, batch_size=2000, ignore_conflicts=True)
    print(f"✅ Inserted {len(new_movies)} new movies.")


def load_ratings(reset=False):
    print("▶ Loading ratings...")
    if reset:
        Rating.objects.all().delete()

    path = os.path.join(BASE_DIR, 'db', 'ratings.csv')
    ratings = []

    with open(path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            ratings.append(Rating(
                user_id=int(row['userId']),
                movie_id=int(row['movieId']),
                rating=float(row['rating']),
                timestamp=datetime.fromtimestamp(int(row['timestamp']))
            ))

    with transaction.atomic():
        Rating.objects.bulk_create(ratings, batch_size=5000, ignore_conflicts=True)
    print(f"✅ Inserted {len(ratings)} ratings.")


def load_tags(reset=False):
    print("▶ Loading tags...")
    if reset:
        Tag.objects.all().delete()

    path = os.path.join(BASE_DIR, 'db', 'tags.csv')
    tags = []

    with open(path, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            tags.append(Tag(
                user_id=int(row['userId']),
                movie_id=int(row['movieId']),
                tag=row['tag'],
                timestamp=datetime.fromtimestamp(int(row['timestamp']))
            ))

    with transaction.atomic():
        Tag.objects.bulk_create(tags, batch_size=5000, ignore_conflicts=True)
    print(f"✅ Inserted {len(tags)} tags.")


def load_all(reset=False):
    """Runs all loaders in the fastest order."""
    print("🚀 Starting full data load...\n")
    load_movies(reset)
    load_users(reset)
    load_ratings(reset)
    load_tags(reset)
    print("\n🎉 All data loaded successfully!")
