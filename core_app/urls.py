from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'), 
    path('movie/detail/<int:pk>/', views.movie_detail, name='movie_detail'),
]

# Важно: эти строки должны быть БЕЗ отступов (вплотную к левому краю)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)