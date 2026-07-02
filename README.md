# PRL Manager

Aplicación web para la gestión de evaluaciones de riesgos laborales e incidencias preventivas en empresas.

## Funcionalidades

- Login de usuarios mediante el sistema de autenticación de Django.
- Gestión de empresas y centros de trabajo.
- Registro de evaluaciones de riesgo por puesto, nivel y medidas preventivas.
- Registro de incidencias preventivas y acciones correctivas.
- Dashboard con métricas generales.
- Vista React mínima que consume datos del backend desde `/api/resumen/`.
- Panel de administración de Django.

## Instalación local

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Después entra en `http://127.0.0.1:8000/`.

## Despliegue

Preparado para desplegar en Render, Railway, PythonAnywhere o VPS. Antes de producción se debe configurar:

- `SECRET_KEY` segura mediante variable de entorno.
- `DEBUG=False`.
- `ALLOWED_HOSTS` con el dominio real.
- Base de datos persistente si la plataforma no mantiene SQLite.

## Estructura

- `prl_manager/`: configuración general del proyecto Django.
- `core/`: modelos, formularios, vistas, urls, templates y React mínimo.
- `requirements.txt`: dependencias.

## Autoría y defensa

Este proyecto debe ser revisado, ejecutado y comprendido por el alumno antes de la defensa. El objetivo es poder explicar modelos, vistas, rutas, seguridad, flujo de datos y decisiones técnicas.
