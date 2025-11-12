from django.urls import path, include
from . import views

urlpatterns = [
    path('silk/', include('silk.urls', namespace='silk')),
    # path('movies/', views.movie_list, name='movie_list'),
    # path('increment_ratings/', views.increment_ratings, name='increment_ratings'),
    # path('movies_lab2_step1/', views.movie_list_lab2_step1, name='movies_lab2_step1'),
    # path('movies_lab2_step3/', views.movie_list_lab2_step3, name='movies_lab2_step3'),
    # path('movies_lab2_step3_values/', views.movie_list_lab2_step3_values, name='movies_lab2_step3_values'),
]
