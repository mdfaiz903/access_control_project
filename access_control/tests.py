from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import AccessLog
# Create your tests here.

class AccessLogAPITestCase(APITestCase):
    
    def setUp(self):
        """Create test data"""
        self.log1 = AccessLog.objects.create(
            card_id="C1001",
            door_name="Main Entrance",
            access_granted=True
        )
        self.log2 = AccessLog.objects.create(
            card_id="C1002",
            door_name="Back Door",
            access_granted=False
        )
        self.list_url = reverse('accesslog-list-create')

    def test_create_access_log(self):
        """Test creating a new access log"""
        data = {
            'card_id': 'C1003',
            'door_name': 'Side Entrance',
            'access_granted': True
        }
        response = self.client.post(self.list_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(AccessLog.objects.count(), 3)
        self.assertEqual(response.data['card_id'], 'C1003')

    def test_list_access_logs(self):
        """Test retrieving list of access logs"""
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)

    def test_retrieve_access_log(self):
        """Test retrieving a single access log"""
        url = reverse('accesslog-detail', kwargs={'pk': self.log1.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['card_id'], 'C1001')

    def test_update_access_log(self):
        """Test updating an access log"""
        url = reverse('accesslog-detail', kwargs={'pk': self.log1.pk})
        data = {
            'card_id': 'C1001',
            'door_name': 'Updated Door',
            'access_granted': False
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['door_name'], 'Updated Door')

    def test_delete_access_log(self):
        """Test deleting an access log"""
        url = reverse('accesslog-detail', kwargs={'pk': self.log1.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(AccessLog.objects.count(), 1)

    def test_filter_by_card_id(self):
        """Test filtering logs by card_id"""
        response = self.client.get(self.list_url, {'card_id': 'C1001'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['card_id'], 'C1001')