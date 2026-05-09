# students/serializers.py

from rest_framework import serializers
from .models import Students

class StudentSerializer(serializers.ModelSerializer):

    created_at = serializers.DateTimeField(read_only=True)
    
    class Meta:
        model = Students
        fields = ['id', 'full_name', 'age', 'phone', 'email', 'group_name', 'created_at']   

    def validate_age(self, value):
        if value < 5 or value > 120:
            raise serializers.ValidationError(
                "Age must be between 5 and 120"
            )
        return value
    
    def validate_phone(self, value):
        
        if not value:
            raise serializers.ValidationError("Phone cannot be empty")
        value = str(value).strip()
        cleaned = value.replace('+', '').replace('-', '').replace(' ', '')
        
        if not cleaned.isdigit():
            raise serializers.ValidationError(
                "Phone must contain only digits, +, - or spaces"
            )
        
        if len(cleaned) < 7:
            raise serializers.ValidationError(
                "Phone must be at least 7 digits"
            )
        
        return value
    
    def validate(self, data):
        return data