# core/utils.py
from django.core.cache import cache
from .models import Movie  # import your model
import time

def get_top_movies():
    cache_key = "top_movies"
    cached_result = cache.get(cache_key)
    if cached_result:
        return cached_result
    
    # Simulate heavy computation or heavy DB query
    time.sleep(5)
    movies = list(Movie.objects.order_by('-rating')[:10])
    
    # Cache the result for 10 minutes
    cache.set(cache_key, movies, timeout=600)
    return movies
