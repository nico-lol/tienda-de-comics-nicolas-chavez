from rest_framework import serializers
from .models import Comic, Editorial

class EditorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editorial
        fields = ['id', 'nombre']

class ComicSerializer(serializers.ModelSerializer):
    editorial = serializers.ReadOnlyField(source='editorial.nombre')
    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Comic
        fields = ['id', 'titulo', 'editorial', 'numero_tomo', 'tapa_dura',
                  'precio', 'stock', 'agotado', 'disponible', 'portada']

    def get_agotado(self, obj):
        return obj.stock == 0