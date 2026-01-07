from rest_framework import generics, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import AccessLog
from .serializers import AccessLogSerializer

class AccessLogListCreateView(generics.ListCreateAPIView):
    """
    GET /api/logs/ - List all access logs
    POST /api/logs/ - Create new access log
    """
    queryset = AccessLog.objects.all()
    serializer_class = AccessLogSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['card_id', 'door_name', 'access_granted']

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )

class AccessLogDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET /api/logs/<id>/ - Retrieve single access log
    PUT /api/logs/<id>/ - Update access log
    DELETE /api/logs/<id>/ - Delete access log
    """
    queryset = AccessLog.objects.all()
    serializer_class = AccessLogSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)
