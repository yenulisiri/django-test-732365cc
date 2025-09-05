from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)
        self.list_url = reverse('calculation-list')

    def test_get_endpoint(self):
        Calculation.objects.create(input1=Decimal('10'), input2=Decimal('5'), operation='add')
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_post_endpoint_valid_data(self):
        data = {
            'input1': '10.0',
            'input2': '5.0',
            'operation': 'add'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.get().result, Decimal('15.0'))

    def test_post_endpoint_invalid_data(self):
        data = {
            'input1': '10.0',
            'input2': '0.0',
            'operation': 'divide'
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Division by zero is not allowed.", response.data['non_field_errors'])

    def test_calculation_detail_get(self):
        calculation = Calculation.objects.create(input1=Decimal('10'), input2=Decimal('5'), operation='add')
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Decimal(response.data['result']), Decimal('15.0'))

    def test_calculation_detail_put(self):
        calculation = Calculation.objects.create(input1=Decimal('10'), input2=Decimal('5'), operation='add')
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'input1': '20', 'input2': '5', 'operation': 'subtract'}
        response = self.client.put(detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.result, Decimal('15.0'))

    def test_calculation_detail_delete(self):
        calculation = Calculation.objects.create(input1=Decimal('10'), input2=Decimal('5'), operation='add')
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_detail_not_found(self):
        detail_url = reverse('calculation-detail', kwargs={'pk': 999})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)