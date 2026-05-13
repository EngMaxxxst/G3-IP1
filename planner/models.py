# models.py

from django.db import models
from django.contrib.auth.models import User


# TASK MODEL
class Task(models.Model):

    STATUS_CHOICES = (

        ('Not Started', 'Not Started'),

        ('Pending', 'Pending'),

        ('Completed', 'Completed'),

    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    # NEW
    study_guide = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    # NEW
    study_guide_file = models.FileField(
        upload_to='study_guides/',
        blank=True,
        null=True
    )

    subject = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    deadline = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Not Started'
    )

    def __str__(self):

        return self.title

# SUBJECT MODEL
class Subject(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    subject_name = models.CharField(
        max_length=200
    )

    subject_code = models.CharField(
        max_length=50
    )

    instructor = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):

        return self.subject_name


# USER PROFILE MODEL
class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    first_name = models.CharField(
        max_length=100,
        default=''
    )

    middle_name = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    last_name = models.CharField(
        max_length=100,
        default=''
    )

    suffix = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    course = models.CharField(
        max_length=200,
        default=''
    )

    birthday = models.DateField(
        null=True,
        blank=True
    )

    year_level = models.CharField(
        max_length=50,
        default=''
    )

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        default='profile_pictures/default.png'
    )

    def __str__(self):

        return self.user.username