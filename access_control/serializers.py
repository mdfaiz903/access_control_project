from rest_framework import serializers
from .models import AccessLog

class AccessLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessLog
        fields = ['id', 'card_id', 'door_name', 'access_granted', 'timestamp']
        read_only_fields = ['id', 'timestamp']

    def update(self, instance, validated_data):
        # Ensure timestamp cannot be updated
        validated_data.pop('timestamp', None)
        return super().update(instance, validated_data)