"""
Configuración principal del proyecto Django.
Aquí se define la base de datos, apps instaladas, templates, etc.
"""

from pathlib import Path
from decouple import config  # Para leer variables de entorno de forma segura

# --------------------------------------------------------------------------
# RUTAS BASE
# --------------------------------------------------------------------------
# BASE_DIR apunta a la carpeta que contiene manage.py
BASE_DIR = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# CONFIGURACIONES CRÍTICAS DE SEGURIDAD (usar .env en producción)
# --------------------------------------------------------------------------
SECRET_KEY = config('SECRET_KEY', default='clave-segura-cambiar-en-produccion')
DEBUG = config('DEBUG', default=True, cast=bool)

# Hosts permitidos. En producción poner tu dominio, ej: ['midominio.com']
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='*', cast=lambda v: v.split(','))

# --------------------------------------------------------------------------
# APLICACIONES INSTALADAS
# --------------------------------------------------------------------------
# Django trae apps por defecto (admin, auth, sessions...).
# Añadimos nuestras apps personalizadas.
INSTALLED_APPS = [
    # Apps nativas de Django
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Apps de terceros (si las necesitas, ej: crispy_forms)

    # Nuestras apps del proyecto
    'apps.accounts',    # Módulo de autenticación y roles
    'apps.dashboard',   # Módulo de vistas por rol
]

# --------------------------------------------------------------------------
# MIDDLEWARE (capas de procesamiento de peticiones)
# --------------------------------------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# --------------------------------------------------------------------------
# ENRUTAMIENTO PRINCIPAL
# --------------------------------------------------------------------------
ROOT_URLCONF = 'core.urls'

# --------------------------------------------------------------------------
# CONFIGURACIÓN DE TEMPLATES
# --------------------------------------------------------------------------
# Le decimos a Django dónde buscar los archivos HTML.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Carpeta global de templates
        'APP_DIRS': True,  # También busca templates dentro de cada app
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# --------------------------------------------------------------------------
# WSGI (punto de entrada para servidores de producción)
# --------------------------------------------------------------------------
WSGI_APPLICATION = 'core.wsgi.application'

# --------------------------------------------------------------------------
# BASE DE DATOS (SQLite por defecto, fácil de cambiar a PostgreSQL/MySQL)
# --------------------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# --------------------------------------------------------------------------
# VALIDACIÓN DE CONTRASEÑAS
# --------------------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --------------------------------------------------------------------------
# INTERNACIONALIZACIÓN
# --------------------------------------------------------------------------
LANGUAGE_CODE = 'es-es'      # Español
TIME_ZONE = 'America/Bogota' # Cambia a tu zona horaria
USE_I18N = True
USE_TZ = True

# --------------------------------------------------------------------------
# ARCHIVOS ESTÁTICOS (CSS, JS, imágenes)
# --------------------------------------------------------------------------
STATIC_URL = 'static/'       # URL para acceder a archivos estáticos
STATICFILES_DIRS = [BASE_DIR / 'static']  # Carpeta donde los colocas en desarrollo
STATIC_ROOT = BASE_DIR / 'staticfiles'    # Django los recopila aquí en producción

# --------------------------------------------------------------------------
# ARCHIVOS MEDIA (subidos por usuarios: fotos de perfil, documentos)
# --------------------------------------------------------------------------
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# --------------------------------------------------------------------------
# REDIRECCIONES POR DEFECTO DE AUTENTICACIÓN
# --------------------------------------------------------------------------
# A dónde mandar al usuario después de login/logout
LOGIN_REDIRECT_URL = 'dashboard:redirect_by_role'  # Vista que decide según rol
LOGOUT_REDIRECT_URL = 'accounts:login'
LOGIN_URL = 'accounts:login'  # Si intenta entrar a algo privado sin sesión

# --------------------------------------------------------------------------
# CONFIGURACIÓN DE CORREO (opcional, para recuperación de contraseña)
# --------------------------------------------------------------------------
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# EMAIL_HOST = 'smtp.gmail.com'
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = config('EMAIL_USER', default='')
# EMAIL_HOST_PASSWORD = config('EMAIL_PASS', default='')