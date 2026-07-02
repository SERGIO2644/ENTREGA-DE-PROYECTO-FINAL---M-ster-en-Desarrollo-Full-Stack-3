from django import forms
from .models import Empresa, CentroTrabajo, EvaluacionRiesgo, Incidencia

class EmpresaForm(forms.ModelForm):
    class Meta:
        model = Empresa
        fields = ['nombre','cif','direccion','actividad']

class CentroTrabajoForm(forms.ModelForm):
    class Meta:
        model = CentroTrabajo
        fields = ['empresa','nombre','ubicacion','num_trabajadores']

class EvaluacionRiesgoForm(forms.ModelForm):
    class Meta:
        model = EvaluacionRiesgo
        fields = ['centro','puesto','riesgo','descripcion','nivel','medida_preventiva','responsable','fecha_revision']
        widgets = {'fecha_revision': forms.DateInput(attrs={'type':'date'})}

class IncidenciaForm(forms.ModelForm):
    class Meta:
        model = Incidencia
        fields = ['centro','titulo','descripcion','estado','fecha','accion_correctiva']
        widgets = {'fecha': forms.DateInput(attrs={'type':'date'})}
