from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')

    def test_get_endpoint(self):
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)  # Initial result should be 0.0

    def test_post_addition_success(self):
        data = {
            'operation': 'addition',
            'num1': 12.34,
            'num2': 56.78
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 69.12)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 69.12)

    def test_post_addition_positive_negative(self):
        data = {
            'operation': 'addition',
            'num1': 98.76,
            'num2': -43.21
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 55.55)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 55.55)

    def test_post_addition_invalid_num1(self):
        data = {
            'operation': 'addition',
            'num1': 'abc',
            'num2': 12.34
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_addition_missing_num2(self):
        data = {
            'operation': 'addition',
            'num1': 5.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_subtraction_success(self):
        data = {
            'operation': 'subtraction',
            'num1': 10.5,
            'num2': 5.25
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.25)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.25)

    def test_post_subtraction_negative(self):
        data = {
            'operation': 'subtraction',
            'num1': 5.0,
            'num2': 12.75
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -7.75)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, -7.75)

    def test_post_subtraction_invalid_input(self):
        data = {
            'operation': 'subtraction',
            'num1': 'abc',
            'num2': 10.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_subtraction_missing_input(self):
        data = {
            'operation': 'subtraction',
            'num1': 10.0,
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_multiplication_success(self):
        data = {
            'operation': 'multiplication',
            'num1': 2.5,
            'num2': 4.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 10.0)

    def test_post_multiplication_positive_negative(self):
        data = {
            'operation': 'multiplication',
            'num1': 3.0,
            'num2': -2.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, -6.0)

    def test_post_multiplication_invalid_num1(self):
        data = {
            'operation': 'multiplication',
            'num1': 'abc',
            'num2': 2.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_multiplication_missing_num2(self):
        data = {
            'operation': 'multiplication',
            'num1': 2.0,
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_division_success(self):
        data = {
            'operation': 'division',
            'num1': 10.0,
            'num2': 2.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.0)

    def test_post_division_negative(self):
        data = {
            'operation': 'division',
            'num1': -10.0,
            'num2': 2.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, -5.0)

    def test_post_division_by_zero(self):
        data = {
            'operation': 'division',
            'num1': 10.0,
            'num2': 0.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_division_invalid_input(self):
        data = {
            'operation': 'division',
            'num1': 'abc',
            'num2': 2.0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_maintain_result(self):
        data = {
            'operation': 'addition',
            'num1': 10,
            'num2': 5
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)

        data = {
            'operation': 'subtraction',
            'num1': 20,
            'num2': 10
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_clear_operation(self):
        data = {
            'operation': 'addition',
            'num1': 5,
            'num2': 5
        }
        self.client.post(self.calculate_url, data, format='json')

        data = {
            'operation': 'clear',
            'num1': 0,
            'num2': 0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_clear_operation_after_multiple_calculations(self):
        data = {
            'operation': 'addition',
            'num1': 5,
            'num2': 5
        }
        self.client.post(self.calculate_url, data, format='json')

        data = {
            'operation': 'addition',
            'num1': 10,
            'num2': 10
        }
        self.client.post(self.calculate_url, data, format='json')

        data = {
            'operation': 'clear',
            'num1': 0,
            'num2': 0
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_invalid_operation(self):
        data = {
            'operation': 'invalid_operation',
            'num1': 10,
            'num2': 5
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)