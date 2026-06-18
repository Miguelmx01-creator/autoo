# Motor Jaguar - Configuración Central
# Archivo de configuraciones y variables globales del sistema

import os
from pathlib import Path

# ============================================================================
# CONFIGURACIÓN DE RUTAS
# ============================================================================

# Obtener la ruta del directorio base del proyecto
RUTA_BASE = Path(__file__).parent.resolve()

# Ruta de la carpeta de descargas temporales
RUTA_DESCARGAS = RUTA_BASE / "descargas_temporales"

# Crear la carpeta de descargas si no existe
try:
    RUTA_DESCARGAS.mkdir(parents=True, exist_ok=True)
    print(f"✓ Carpeta de descargas verificada: {RUTA_DESCARGAS}")
except Exception as error:
    print(f"✗ Error al crear carpeta de descargas: {error}")
    raise

# ============================================================================
# CONFIGURACIÓN DE BÚSQUEDA
# ============================================================================

# Lista de palabras clave para búsqueda de videos culturales
PALABRAS_CLAVE = [
    "Banda Sinaloense en vivo",
    "Guelaguetza",
    "Danza folklórica mexicana",
    "Música tradicional zapoteca",
    "Son jarocho vivo",
    "Huapango mexicano",
]

# ============================================================================
# CONFIGURACIÓN DE yt-dlp
# ============================================================================

# Número máximo de resultados por búsqueda
LIMITE_RESULTADOS = 3

# Calidad máxima de video permitida (en pixels)
CALIDAD_MAXIMA_VIDEO = 1080

# Opciones por defecto para yt-dlp
OPCIONES_YTDLP = {
    "quiet": False,
    "no_warnings": False,
    "progress": True,
}

# ============================================================================
# CONFIGURACIÓN DE TIMEOUT Y REINTENTOS
# ============================================================================

# Timeout para peticiones de red (en segundos)
TIMEOUT_RED = 30

# Número máximo de reintentos en caso de error
REINTENTOS_MAXIMOS = 3

# Delay entre reintentos (en segundos)
DELAY_REINTENTO = 2
