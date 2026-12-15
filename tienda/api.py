from rest_framework import mixins, viewsets
from .models import Comic, Editorial
from .serializers import ComicSerializer, EditorialSerializer

class EditorialViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Editorial.objects.order_by('nombre')
    serializer_class = EditorialSerializer

class ComicViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Comic.objects.select_related('editorial').filter(disponible=True).order_by('id')
    serializer_class = ComicSerializer

    def get_queryset(self):
        comics = super().get_queryset()
        editorial = self.request.query_params.get('editorial')
        buscar = self.request.query_params.get('buscar', '').strip()

        if editorial and editorial.isdigit():
            comics = comics.filter(editorial_id=editorial)
        if buscar:
            comics = comics.filter(titulo__icontains=buscar)
        return comics