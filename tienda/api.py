from rest_framework import mixins, viewsets
from .models import Comic, Editorial
from .serializers import ComicSerializer, EditorialSerializer

class EditorialViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Editorial.objects.order_by('nombre')
    serializer_class = EditorialSerializer

class ComicViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Comic.objects.select_related('editorial').filter(disponible=True).order_by('id')
    serializer_class = ComicSerializer