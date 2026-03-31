from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

User = get_user_model()


class AIApiTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', password='TestPass123')
        self.token_url = reverse('token_obtain_pair')
        
    def authenticate(self):
        response = self.client.post(self.token_url, {'username': 'alice', 'password': 'TestPass123'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        access = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')

    def test_suggest_idea(self):
        """Test AI idea suggestion endpoint"""
        self.authenticate()
        url = '/api/ai/suggest-idea/'
        
        response = self.client.post(url, {
            'title': 'Mobile App Feature',
            'description': 'Add offline functionality to improve user experience when internet is unavailable'
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('suggested_titles', response.data)
        self.assertIn('tags', response.data)
        self.assertIn('quality_score', response.data)

    def test_analyze_feedback(self):
        """Test AI feedback sentiment analysis"""
        self.authenticate()
        url = '/api/ai/analyze-feedback/'
        
        response = self.client.post(url, {
            'comment': 'This is a wonderful idea that will really help users!',
            'rating': 5
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('sentiment', response.data)
        self.assertIn('confidence', response.data)
        self.assertIn('emotion', response.data)

    def test_usage_stats(self):
        """Test AI usage statistics endpoint"""
        self.authenticate()
        url = '/api/ai/usage-stats/'
        
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('total_requests', response.data)
        self.assertIn('by_feature', response.data)
