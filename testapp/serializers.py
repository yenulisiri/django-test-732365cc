from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Check that division by zero is not performed.
        """
        if data['operation'] == 'divide' and data['input2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

    def create(self, validated_data):
        """
        Override the create method to handle the calculation logic.
        """
        try:
            return Calculation.objects.create(**validated_data)
        except ValueError as e:
            raise serializers.ValidationError(str(e))
        except Exception as e:
            raise serializers.ValidationError(str(e))