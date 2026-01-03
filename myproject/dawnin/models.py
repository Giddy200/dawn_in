from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    # Add your custom fields here
    email = models.EmailField(unique=True) # Make email required and unique
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username
    



class Task(models.Model):
    # Defining Choices for Status and Priority
    class Status(models.TextChoices):
        TODO = 'TODO', 'To Do'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        DONE = 'DONE', 'Done'

    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'

    # Core Fields
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=20, 
        choices=Status.choices, 
        default=Status.TODO
    )
    priority = models.CharField(
        max_length=10, 
        choices=Priority.choices, 
        default=Priority.MEDIUM
    )
    due_date = models.DateTimeField(null=True, blank=True)

    # Relationships
    # settings.AUTH_USER_MODEL points to the Custom User we created
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE, 
        related_name='tasks'
    )

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at'] # Newest tasks first

    def __str__(self):
        return f"{self.title} ({self.status})"