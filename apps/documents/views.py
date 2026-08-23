import logging
from rest_framework import viewsets
from .models import Document
from .serializers import DocumentSerializer

logger = logging.getLogger(__name__)

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def perform_create(self, serializer):
        document = serializer.save()
        logger.info("Document created id=%s title=%s", document.id, document.title)
