from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from decimal import Decimal

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def test_serializer_valid_data(self):
        data = {
            'input1': Decimal('10.0'),
            'input2': Decimal('5.0'),
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, Decimal('15.0'))

    def test_serializer_invalid_data_division_by_zero(self):
        data = {
            'input1': Decimal('10.0'),
            'input2': Decimal('0.0'),
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Division by zero is not allowed.", serializer.errors['non_field_errors'])

    def test_serializer_create_valid_data(self):
        data = {
            'input1': Decimal('10.0'),
            'input2': Decimal('2.0'),
            'operation': 'multiply'
        }

        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.create(validated_data=serializer.validated_data)

        self.assertEqual(calculation.input1, Decimal('10.0'))
        self.assertEqual(calculation.input2, Decimal('2.0'))
        self.assertEqual(calculation.operation, 'multiply')
        self.assertEqual(calculation.result, Decimal('20.0'))