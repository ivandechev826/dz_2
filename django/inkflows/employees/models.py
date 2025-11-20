from django.contrib.auth.models import User
from django.db import models


class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
    ]
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        default='M',)

    patronymic = models.CharField(max_length=150, blank=True)

    skills = models.CharField(
        max_length=300,
        help_text='Перечислите навыки через запятую, например: frontend,backend,testing',
        blank=True,)

    skill_level = models.PositiveSmallIntegerField(
        default=1,
        help_text='Общая оценка навыков от 1 до 10',)

    description = models.TextField(blank=True)

    def __str__(self):
        return f'{self.user.first_name} {self.user.last_name}'