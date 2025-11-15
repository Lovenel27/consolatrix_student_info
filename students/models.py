from django.db import models
from django.urls import reverse

class Student(models.Model):
    STUDENT_LEVELS = [
        ('HS', 'Highschool'),
        ('UG', 'Undergraduate'),
        ('GR', 'Graduate'),
    ]
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    course = models.CharField(max_length=100, blank=True)
    level = models.CharField(max_length=2, choices=STUDENT_LEVELS, default='UG')
    enrolled_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student_id} - {self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse('students:student_detail', args=[str(self.id)])
