from django.db import models
from django.conf import settings

class Editorial(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre

class Comic(models.Model):
    titulo = models.CharField(max_length=50)
    editorial = models.ForeignKey(Editorial, on_delete=models.CASCADE)
    portada = models.ImageField(upload_to='portadas/', blank=True)
    portada_alternativa = models.ImageField(upload_to='portadas/', blank=True)
    numero_tomo = models.PositiveIntegerField()
    tapa_dura = models.BooleanField()
    stock = models.PositiveIntegerField()
    precio = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo

class Reserva(models.Model):
    comic = models.ForeignKey(Comic, on_delete=models.CASCADE)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservas',
    )
    rut_cliente = models.CharField(max_length=10, unique=True)
    cantidad_ejemplares = models.PositiveIntegerField()
    fecha_y_hora_reserva = models.DateTimeField(auto_now_add=True)
    codigo_reserva = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"Reserva de {self.usuario} para {self.comic.titulo}"

    def valor_total(self):
        return self.comic.precio * self.cantidad_ejemplares