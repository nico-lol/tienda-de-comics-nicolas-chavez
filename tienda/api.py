from rest_framework import mixins, viewsets
from .models import Editorial
from .serializers import EditorialSerializer

class EditorialViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Editorial.objects.order_by('nombre')
    serializer_class = EditorialSerializer