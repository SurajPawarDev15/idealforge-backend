from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

User = get_user_model()

class ProjectAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', password='StrongPass123')
        self.token_url = reverse('token_obtain_pair')

    def authenticate(self):
        response = self.client.post(self.token_url, {'username': 'alice', 'password': 'StrongPass123'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        access = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')

    def test_create_project_unique_name(self):
        self.authenticate()
        url = '/api/projects/'

        response1 = self.client.post(url, {'name':'UniqueProject1', 'description':'First project'}, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['name'], 'UniqueProject1')

        response2 = self.client.post(url, {'name':'UniqueProject1', 'description':'Duplicate project'}, format='json')
        self.assertEqual(response2.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response2.data)

    def test_get_projects_owned_by_user(self):
        self.authenticate()
        url = '/api/projects/'

        self.client.post(url, {'name':'Proj1', 'description':'A project'}, format='json')
        self.client.post(url, {'name':'Proj2', 'description':'Another project'}, format='json')

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_other_user_cannot_see_project(self):
        self.authenticate()
        url = '/api/projects/'

        self.client.post(url, {'name':'PrivateProject', 'description':'Not shared'}, format='json')

        self.client.credentials()  # logout
        bob = User.objects.create_user(username='bob', password='SecretPass1')
        response = self.client.post(self.token_url, {'username': 'bob', 'password': 'SecretPass1'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        access = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')

        response2 = self.client.get(url)
        self.assertEqual(response2.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response2.data), 0)
