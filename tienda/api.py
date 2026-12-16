from rest_framework import mixins, viewsets, permissions
from .models import Comic, Editorial, Reserva
from .serializers import ComicSerializer, EditorialSerializer, ReservaSerializer
from .views import generar_codigo_reserva

class EditorialViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Editorial.objects.order_by('nombre')
    serializer_class = EditorialSerializer

class ComicViewSet(mixins.UpdateModelMixin, viewsets.ReadOnlyModelViewSet):
    queryset = Comic.objects.select_related('editorial').order_by('id')
    serializer_class = ComicSerializer
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_permissions(self):
        if self.action == 'partial_update':
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        comics = super().get_queryset()
        if not self.request.user.is_staff:
            comics = comics.filter(disponible=True)

        editorial = self.request.query_params.get('editorial')
        buscar = self.request.query_params.get('buscar', '').strip()
        if editorial and editorial.isdigit():
            comics = comics.filter(editorial_id=editorial)
        if buscar:
            comics = comics.filter(titulo__icontains=buscar)
        return comics

class ReservaViewSet(mixins.ListModelMixin,
                     mixins.RetrieveModelMixin,
                     mixins.CreateModelMixin,
                     viewsets.GenericViewSet):
    serializer_class = ReservaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return (Reserva.objects.filter(usuario=self.request.user)
                .select_related('comic')
                .order_by('-fecha_y_hora_reserva'))

    def perform_create(self, serializer):
        comic = serializer.validated_data['comic']
        comic.stock -= serializer.validated_data['cantidad_ejemplares']
        comic.save()
        serializer.save(
            usuario=self.request.user,
            codigo_reserva=generar_codigo_reserva(),
        )