from rest_framework import serializers
from .models import Comic, Editorial, Reserva
from .validators import validar_rut

class EditorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editorial
        fields = ['id', 'nombre']

class ReservaSerializer(serializers.ModelSerializer):
    usuario = serializers.ReadOnlyField(source='usuario.username')
    comic = serializers.PrimaryKeyRelatedField(
        queryset=Comic.objects.filter(disponible=True)
    )
    comic_titulo = serializers.ReadOnlyField(source='comic.titulo')
    rut_cliente = serializers.CharField(
        min_length=8, max_length=9, validators=[validar_rut]
    )
    cantidad_ejemplares = serializers.IntegerField(min_value=1, max_value=3)
    total = serializers.ReadOnlyField(source='valor_total')

    class Meta:
        model = Reserva
        fields = ['id', 'codigo_reserva', 'usuario', 'comic', 'comic_titulo',
                  'rut_cliente', 'cantidad_ejemplares', 'total',
                  'fecha_y_hora_reserva']
        read_only_fields = ['codigo_reserva', 'fecha_y_hora_reserva']

    def validate(self, datos):
        comic = datos['comic']
        if comic.stock == 0:
            raise serializers.ValidationError({'comic': 'Este cómic está agotado.'})
        if datos['cantidad_ejemplares'] > comic.stock:
            raise serializers.ValidationError(
                {'cantidad_ejemplares': f'Solo hay {comic.stock} en el stock.'}
            )
        return datos
    
class ComicSerializer(serializers.ModelSerializer):
    editorial = serializers.ReadOnlyField(source='editorial.nombre')
    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Comic
        fields = ['id', 'titulo', 'editorial', 'numero_tomo', 'tapa_dura',
                  'precio', 'stock', 'agotado', 'disponible', 'portada']
        read_only_fields = ['titulo', 'numero_tomo', 'tapa_dura', 'portada']

    def get_agotado(self, obj):
        return obj.stock == 0