from django.db import models

class Faculty(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='faculties/')
    description = models.TextField()

    def __str__(self):
        return self.name

class Achievement(models.Model):
    CATEGORY_CHOICES = [
        ('Sports', 'Sports'),
        ('Science', 'Science'),
        ('Arts', 'Arts'),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=200)
    prize = models.CharField(max_length=200)
    date = models.DateField()

    def __str__(self):
        return f"{self.title} - {self.category}"


class SSLCResult(models.Model):
    student_name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    marks = models.IntegerField()
    #percentage = models.FloatField()
    percentage = models.FloatField(default=0.0)
    rank = models.IntegerField()

    def __str__(self):
        return f"{self.student_name} - {self.percentage}%"

class Facility(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='facilities/')

    def __str__(self):
        return self.name
