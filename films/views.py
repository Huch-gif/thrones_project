from django.shortcuts import render, redirect
from .models import Film
from .forms import FilmForm


def add_film(request):
    """
    Страница для добавления нового фильма.
    Обрабатывает GET (показ формы) и POST (сохранение данных).
    """
    if request.method == 'POST':
        form = FilmForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('film_list')
    else:
        form = FilmForm()
    return render(request, 'add_film.html', {'form': form})


def film_list(request):
    """
    Страница со списком всех фильмов.
    Передаёт все объекты Film в шаблон.
    """
    films = Film.objects.all()
    return render(request, 'film_list.html', {'films': films})
