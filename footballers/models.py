from django.db import models

class Footballer(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя футболиста")
    club = models.CharField(max_length=100, verbose_name="Клуб")
    position = models.CharField(max_length=50, verbose_name="Позиция (нападающий, вратарь и т.д.)")
    goals = models.IntegerField(default=0, verbose_name="Забитые голы")
    is_favorite = models.BooleanField(default=False, verbose_name="В избранном")
    added_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return f"{self.name} ({self.club})"

    class Meta:
        verbose_name = "Футболист"
        verbose_name_plural = "Футболисты"