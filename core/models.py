from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, blank=True)
    course = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.username

class Module(models.Model):
    code = models.CharField(max_length=10)
    name = models.CharField(max_length=100)
    semester = models.CharField(max_length=10, choices=[('Semester 1', 'Semester 1'), ('Semester 2', 'Semester 2')])
    students = models.ManyToManyField(User, related_name='modules')

    def __str__(self):
        return f"{self.code} - {self.name}"

class Assignment(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField()
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments')
    is_completed = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.title} ({self.module.code})"

class AssessmentMark(models.Model):
    ASSESSMENT_CHOICES = [
        ('Assignment', 'Assignment'),
        ('Test', 'Test'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    assessment_type = models.CharField(max_length=20, choices=ASSESSMENT_CHOICES)
    title = models.CharField(max_length=200)
    date = models.DateField()
    score = models.DecimalField(max_digits=5, decimal_places=2)
    total = models.DecimalField(max_digits=5, decimal_places=2)
    weight = models.DecimalField(max_digits=5, decimal_places=2, help_text="e.g., 20 for 20% weighting")
    feedback = models.TextField(blank=True)

    def percentage(self):
        return (self.score / self.total) * 100

    def weighted_score(self):
        return self.percentage() * (self.weight / 100)

    def __str__(self):
        return f"{self.student.username} - {self.module.code} - {self.assessment_type}: {self.title} - 'Mark: {self.score}/{self.total}'"



class MoodCheck(models.Model):
    MOOD_CHOICES = [
        ('😃', 'Happy'),
        ('🙂', 'Okay'),
        ('😐', 'Neutral'),
        ('😟', 'Stressed'),
        ('😢', 'Sad'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.CharField(max_length=10, choices=MOOD_CHOICES)
    stress_level = models.IntegerField(help_text="Rate from 1 (low) to 10 (high)")
    note = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.mood} on {self.timestamp.date()}"