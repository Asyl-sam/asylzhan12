from django.db import models
from django.contrib.auth.models import User


class Group(models.Model):
    name = models.CharField(max_length=100)
    curator = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Club(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    photo = models.ImageField(upload_to='students_photos/', blank=True, null=True)
    group = models.ForeignKey(Group, on_delete=models.CASCADE, null=True, blank=True)
    clubs = models.ManyToManyField(Club, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# 🔹 Profile моделі — User және Student-ті байланыстырады
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Django қолданушысы
    student = models.OneToOneField(Student, on_delete=models.CASCADE, null=True, blank=True)  # Студент мәліметі
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f"Профиль: {self.user.username}"
