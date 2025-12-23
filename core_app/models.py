from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField("Заголовок", max_length=255)
    year = models.IntegerField("Год производства")
    poster = models.CharField("Постер (ссылка Url)", max_length=500)
    director = models.CharField("Режиссер", max_length=50)
    description = models.TextField("Описание фильма")
    iframe_url = models.URLField(max_length=500, verbose_name="Ссылка на плеер", null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Кино"
        verbose_name_plural = "Фильмы"