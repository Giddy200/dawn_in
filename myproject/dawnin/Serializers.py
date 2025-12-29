from rest_framework import serializers
from .models import Task
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class TaskSerializer(serializers.ModelSerializer):
    # We can nest the user data or just show the ID
    owner_name = serializers.ReadOnlyField(source='owner.username')
    is_overdue = serializers.ReadOnlyField() # This calls the @property we made in the model

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'status', 
            'priority', 'due_date', 'owner', 'owner_name', 
            'is_overdue', 'created_at'
        ]
        read_only_fields = ['owner', 'created_at']