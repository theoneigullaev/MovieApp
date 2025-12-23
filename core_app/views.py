from django.shortcuts import render, get_object_or_404
from .models import Movie

def movie_list(request):
    movies = Movie.objects.all()
    context = {
        'movies': movies
    }
    # 1. Убрал кавычки у request
    # 2. Проверь: если файл называется index.html, замени 'movies.html' на 'index.html'
    return render(request, "index.html", context) 

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    context = {
        'movie': movie
    }
    return render(request, "movie_detail.html", context)