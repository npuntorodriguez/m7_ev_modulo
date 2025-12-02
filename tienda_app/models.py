from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='productos'
    )

    etiquetas = models.ManyToManyField(
        Etiqueta,
        related_name='productos',
        blank=True
    )

    def __str__(self):
        return self.nombre


class DetalleProducto(models.Model):
    producto = models.OneToOneField(
        Producto,
        on_delete=models.CASCADE,
        related_name='detalles'
    )
    dimensiones = models.CharField(max_length=100, blank=True)
    peso = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"Detalles de {self.producto.nombre}"