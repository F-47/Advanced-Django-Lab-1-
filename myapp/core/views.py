
from django.shortcuts import render
from .tasks import heavy_task_1, heavy_task_2
from django.views.decorators.cache import cache_page
from .utils import get_top_movies  

def trigger_tasks(request):
    heavy_task_1.delay()
    heavy_task_2.delay()
    return render(request, 'core/message.html', {'message': 'Tasks started in background!'})

@cache_page(60 * 5)  
def top_movies_view(request):
    movies = get_top_movies()
    return render(request, 'core/top_movies.html', {'movies': movies})
