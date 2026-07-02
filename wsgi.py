from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import PRLLoginView, dashboard, api_resumen, empresas, empresa_create, evaluaciones, evaluacion_create, incidencias, incidencia_create

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('login/', PRLLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('api/resumen/', api_resumen, name='api_resumen'),
    path('empresas/', empresas, name='empresas'),
    path('empresas/nueva/', empresa_create, name='empresa_create'),
    path('evaluaciones/', evaluaciones, name='evaluaciones'),
    path('evaluaciones/nueva/', evaluacion_create, name='evaluacion_create'),
    path('incidencias/', incidencias, name='incidencias'),
    path('incidencias/nueva/', incidencia_create, name='incidencia_create'),
]
