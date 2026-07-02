from django.contrib import admin
from .models import Empresa, CentroTrabajo, EvaluacionRiesgo, Incidencia

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ('nombre','cif','actividad','created_at')
    search_fields = ('nombre','cif')

@admin.register(CentroTrabajo)
class CentroTrabajoAdmin(admin.ModelAdmin):
    list_display = ('nombre','empresa','ubicacion','num_trabajadores')
    list_filter = ('empresa',)

@admin.register(EvaluacionRiesgo)
class EvaluacionRiesgoAdmin(admin.ModelAdmin):
    list_display = ('puesto','riesgo','nivel','centro','fecha_revision')
    list_filter = ('nivel','centro')
    search_fields = ('puesto','riesgo','descripcion')

@admin.register(Incidencia)
class IncidenciaAdmin(admin.ModelAdmin):
    list_display = ('titulo','estado','centro','fecha')
    list_filter = ('estado','centro')
    search_fields = ('titulo','descripcion')
