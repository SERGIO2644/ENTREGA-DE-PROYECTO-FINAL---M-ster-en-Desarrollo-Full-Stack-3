from django.db import models
from django.contrib.auth.models import User

class Empresa(models.Model):
    nombre = models.CharField(max_length=150)
    cif = models.CharField(max_length=20, unique=True)
    direccion = models.CharField(max_length=255, blank=True)
    actividad = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.nombre

class CentroTrabajo(models.Model):
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name='centros')
    nombre = models.CharField(max_length=150)
    ubicacion = models.CharField(max_length=255, blank=True)
    num_trabajadores = models.PositiveIntegerField(default=0)
    def __str__(self): return f'{self.nombre} - {self.empresa.nombre}'

class EvaluacionRiesgo(models.Model):
    NIVEL = [('Bajo','Bajo'),('Medio','Medio'),('Alto','Alto'),('Crítico','Crítico')]
    centro = models.ForeignKey(CentroTrabajo, on_delete=models.CASCADE, related_name='evaluaciones')
    puesto = models.CharField(max_length=150)
    riesgo = models.CharField(max_length=255)
    descripcion = models.TextField()
    nivel = models.CharField(max_length=20, choices=NIVEL)
    medida_preventiva = models.TextField()
    responsable = models.CharField(max_length=120, blank=True)
    fecha_revision = models.DateField(null=True, blank=True)
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.puesto} - {self.riesgo}'

class Incidencia(models.Model):
    ESTADOS = [('Abierta','Abierta'),('En revisión','En revisión'),('Cerrada','Cerrada')]
    centro = models.ForeignKey(CentroTrabajo, on_delete=models.CASCADE, related_name='incidencias')
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Abierta')
    fecha = models.DateField()
    accion_correctiva = models.TextField(blank=True)
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.titulo
