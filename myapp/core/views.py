from django.shortcuts import render
# from .models import Movie
# from django.db.models import Count


# Lab 1 

# This is N+1 method, this method took 
# 12:33:25.240
# 200 GET
# /movies/
# 20028ms overall
# 4924ms on queries
# 9743 queries

# def movie_list(request):
#     movies = Movie.objects.all()
#     data = []
#     for movie in movies:
#         data.append({
#             'title': movie.title,
#             'year': movie.year,
#             'genres': movie.genres,
#             'ratings_count': movie.rating_set.count(), 
#         })
#     return render(request, 'core/movie_list.html', {'movies': data})



# Optimized version: fetch ratings count in a single query
# 12:35:23.169
# 200 GET
# /movies/
# 8397ms overall
# 5752ms on queries
# 2 queries
# def movie_list(request):
#     movies = Movie.objects.select_related().prefetch_related('rating_set').annotate(ratings_count=Count('rating'))
#     data = []  
#     for movie in movies:
#         data.append({
#             'title': movie.title,
#             'year': movie.year,
#             'genres': movie.genres,
#             'ratings_count': movie.ratings_count, 
#         })
#     return render(request, 'core/movie_list.html', {'movies': data})


# ---------------

# Lab 2

from django.shortcuts import render
from django.db.models import Q
from .models import Movie
from .models import Rating
from django.db.models import F
import time


# Lab 2 - Step 1: Dynamic filtering
# from silky 
# 12:41:28.101
# 200 GET
# /movies_lab2_step1/
# 594ms overall
# 52ms on queries
# 1 queries

# def movie_list_lab2_step1(request):
#     movies = Movie.objects.filter(
#         Q(genres__icontains='Action') | Q(genres__icontains='Comedy')
#     )
#     data = []
#     for movie in movies:
#         data.append({
#             'title': movie.title,
#             'year': movie.year,
#             'genres': movie.genres
#         })

#     return render(request, 'core/movie_list.html', {'movies': data})

# Lab 2 - Step 2: Update using F()
# from Sliky 
# 12:44:19.630
# 200 GET
# /increment_ratings/
# 1760ms overall
# 1119ms on queries
# 2 queries

# def increment_ratings(request):
#     Rating.objects.update(rating=F('rating') + 0.1)
#     count = Rating.objects.count()
#     return render(request, 'core/message.html', {'message': f'{count} ratings updated by 0.1'})

# Lab 2 - Step 3a: only() and defer()
# def movie_list_lab2_step3(request):
#     movies = Movie.objects.only('title', 'year')
#     data = []
#     for movie in movies:
#         data.append({
#             'title': movie.title,
#             'year': movie.year,
#             # genres field deferred
#         })
#     return render(request, 'core/movie_list.html', {'movies': data})

# Lab 2 - Step 3b: values() and values_list()
# def movie_list_lab2_step3_values(request):
#     movies_dicts = Movie.objects.values('title', 'year')
#     return render(request, 'core/movie_list.html', {'movies': movies_dicts})

# Lab 2 - Step 4: Retrieve data as tuple
# def movie_list_lab2_step4_values_list(request):
#     movies_tuples = Movie.objects.values_list('title', 'year')
#     return render(request, 'core/movie_list.html', {'movies': movies_tuples})



# Lab 2 - Step 5: Compare indexed vs non-indexed lookups
# def movie_index_vs_nonindex(request):
#     n = 10 

#     start = time.time()
#     indexed_movies = Movie.objects.filter(title__icontains='Godfather')[:n]
#     indexed_time = round((time.time() - start) * 1000, 2)

#     start = time.time()
#     nonindexed_movies = Movie.objects.filter(genres__icontains='Action')[:n]
#     nonindexed_time = round((time.time() - start) * 1000, 2)

#     message = (
#         f"Indexed lookup (title): {indexed_time} ms for {n} rows | "
#         f"Non-indexed lookup (genres): {nonindexed_time} ms for {n} rows"
#     )

#     return render(request, 'core/message.html', {'message': message})
