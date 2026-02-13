from django.db import models

# Create your models here.
from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100) # Ej: Logos, Flyers, Redes Sociales
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Diseno(models.Model):
    titulo = models.CharField(max_length=200) # Ej: Logo Minimalista Cafetería
    imagen = models.ImageField(upload_to='portafolio/') # La imagen del diseño
    descripcion = models.TextField()
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE) # Relación
    creado_el = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo