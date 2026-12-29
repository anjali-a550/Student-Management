from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)
    duration = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(
        Course, on_delete=models.PROTECT, related_name="students"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course.name}"
