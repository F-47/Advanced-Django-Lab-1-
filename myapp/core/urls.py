from django.urls import path, include
from . import views
from django.conf import settings


urlpatterns = [
    path('trigger-tasks/', views.trigger_tasks, name='trigger_tasks'),
]


if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns