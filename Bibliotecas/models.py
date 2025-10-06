from django.db import models
from django.utils import timezone

# Create your models here.
class Biblioteca(models.Model):
    nombre = models.CharField(max_length=100)
    direccion=models.TextField()

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=200,blank=True)
    edad=models.IntegerField(null=True)

class Libro(models.Model):
    IDIOMAS=[
        ('ES','Español'),
        ('EN','Ingles'),
        ('FR','Frances'),
        ('IT','Italiano'),
    ]

    Biblioteca=models.ForeignKey(Biblioteca,on_delete=models.CASCADE,null=True)
    Autor=models.ForeignKey(Autor,on_delete=models.CASCADE,null=True)
    nombre = models.CharField(max_length=100)
    tipos=models.CharField(
        max_length=2,
        choices=IDIOMAS,
        default='ES',
    )

    descripcion=models.TextField()
    fecha_publicacion = models.DateField()

class Cliente(models.Model):
    Libro = models.ManyToManyField(Libro, through='Prestamos')
    nombre = models.CharField(max_length=100)
    email = models.CharField(max_length=200,blank=True)
    puntos=models.IntegerField(default=5.0,db_column="puntos_biblioteca")

class DatosCliente(models.Model):
    Cliente=models.OneToOneField(Cliente,on_delete=models.CASCADE,null=True)
    direccion=models.TextField()
    gustos=models.TextField()
    telefono=models.IntegerField()

class Prestamos(models.Model):
    Cliente=models.ForeignKey(Cliente,on_delete=models.CASCADE)
    Libro=models.ForeignKey(Libro,on_delete=models.CASCADE)
    fecha_prestamo =models.DateTimeField(default=timezone.now)