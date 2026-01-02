from rest_framework import serializers
from .models import User, Task

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone_number', 'is_verified', 'password']
        extra_kwargs = {
            'password': {'write_only': True},
            'is_verified': {'read_only': True} # Prevent users from verifying themselves manually
        }

    def create(self, validated_data):
        # Correctly hashes the password when creating a user
        return User.objects.create_user(**validated_data)
    

    class TaskSerializer(serializers.ModelSerializer):
    # This will display the choices labels (e.g., "To Do") instead of "TODO" in GET requests
        status_display = serializers.CharField(source='get_status_display', read_only=True)
        priority_display = serializers.CharField(source='get_priority_display', read_only=True)

        class Meta:
            model = Task
            fields = [
                'id', 'title', 'description', 'status', 'status_display', 
                'priority', 'priority_display', 'due_date', 'owner', 
                'created_at', 'updated_at'
            ]
            read_only_fields = ['created_at', 'updated_at']