from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.db.models import Count
from .models import Empresa, CentroTrabajo, EvaluacionRiesgo, Incidencia
from .forms import EmpresaForm, CentroTrabajoForm, EvaluacionRiesgoForm, IncidenciaForm

class PRLLoginView(LoginView):
    template_name = 'core/login.html'

@login_required
def dashboard(request):
    context = {
        'empresas': Empresa.objects.count(),
        'centros': CentroTrabajo.objects.count(),
        'evaluaciones': EvaluacionRiesgo.objects.count(),
        'incidencias_abiertas': Incidencia.objects.filter(estado='Abierta').count(),
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def api_resumen(request):
    niveles = list(EvaluacionRiesgo.objects.values('nivel').annotate(total=Count('id')).order_by('nivel'))
    incidencias = list(Incidencia.objects.values('estado').annotate(total=Count('id')).order_by('estado'))
    return JsonResponse({'niveles_riesgo': niveles, 'incidencias': incidencias})

@login_required
def empresas(request):
    return render(request, 'core/empresas.html', {'empresas': Empresa.objects.all()})

@login_required
def empresa_create(request):
    form = EmpresaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save(); return redirect('empresas')
    return render(request, 'core/form.html', {'form': form, 'titulo':'Nueva empresa'})

@login_required
def evaluaciones(request):
    qs = EvaluacionRiesgo.objects.select_related('centro','centro__empresa').order_by('-created_at')
    return render(request, 'core/evaluaciones.html', {'evaluaciones': qs})

@login_required
def evaluacion_create(request):
    form = EvaluacionRiesgoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        obj = form.save(commit=False); obj.creado_por = request.user; obj.save(); return redirect('evaluaciones')
    return render(request, 'core/form.html', {'form': form, 'titulo':'Nueva evaluación de riesgo'})

@login_required
def incidencias(request):
    qs = Incidencia.objects.select_related('centro','centro__empresa').order_by('-fecha')
    return render(request, 'core/incidencias.html', {'incidencias': qs})

@login_required
def incidencia_create(request):
    form = IncidenciaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        obj = form.save(commit=False); obj.creado_por = request.user; obj.save(); return redirect('incidencias')
    return render(request, 'core/form.html', {'form': form, 'titulo':'Nueva incidencia'})
