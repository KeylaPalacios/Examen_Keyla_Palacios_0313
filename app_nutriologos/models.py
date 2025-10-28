from django.db import models

# ----------------------------
# Modelo de Nutriólogos
# ----------------------------
class Nutriologo(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    correo = models.EmailField(unique=True)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=15)
    
    # Foto del nutriólogo
    foto = models.ImageField(upload_to='img_nutriologos/', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Nutriólogo"
        verbose_name_plural = "Nutriólogos"
        ordering = ['apellido', 'nombre']


# ----------------------------
# Modelo de Recetas
# ----------------------------
class Receta(models.Model):
    nutriologo = models.ForeignKey(Nutriologo, on_delete=models.CASCADE, related_name='recetas')
    ingredientes = models.TextField()
    tipocomida = models.CharField(max_length=100)
    medicamento = models.CharField(max_length=100, blank=True, null=True)
    duracion = models.CharField(max_length=50)
    alergias = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Receta de {self.nutriologo.nombre} - {self.tipocomida}"

    class Meta:
        verbose_name = "Receta"
        verbose_name_plural = "Recetas"
        ordering = ['nutriologo', 'tipocomida']
