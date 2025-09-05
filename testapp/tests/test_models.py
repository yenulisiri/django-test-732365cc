from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('10.5'),
            input2=Decimal('5.25'),
            operation='add'
        )
        self.assertEqual(calculation.input1, Decimal('10.5'))
        self.assertEqual(calculation.input2, Decimal('5.25'))
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, Decimal('15.75'))

    def test_model_validation_division_by_zero(self):
        with self.assertRaises(ValueError) as context:
             Calculation.objects.create(
                input1=Decimal('10'),
                input2=Decimal('0'),
                operation='divide'
             )

        self.assertEqual(str(context.exception), "Division by zero is not allowed.")

    def test_model_methods_addition(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5'),
            input2=Decimal('3'),
            operation='add'
        )
        self.assertEqual(calculation.result, Decimal('8'))

    def test_model_methods_subtraction(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5'),
            input2=Decimal('3'),
            operation='subtract'
        )
        self.assertEqual(calculation.result, Decimal('2'))

    def test_model_methods_multiplication(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5'),
            input2=Decimal('3'),
            operation='multiply'
        )
        self.assertEqual(calculation.result, Decimal('15'))

    def test_model_methods_division(self):
        calculation = Calculation.objects.create(
            input1=Decimal('10'),
            input2=Decimal('2'),
            operation='divide'
        )
        self.assertEqual(calculation.result, Decimal('5'))
        
    def test_model_string_representation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('10'),
            input2=Decimal('2'),
            operation='divide'
        )
        self.assertEqual(str(calculation), "10.0000000000 divide 2.0000000000 = 5.0000000000")