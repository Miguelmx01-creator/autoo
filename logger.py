# Motor Jaguar - Sistema de Logging
# Módulo para registrar todas las operaciones del sistema

import logging
import sys
from datetime import datetime
from pathlib import Path
from config import RUTA_BASE

# Crear directorio de logs si no existe
RUTA_LOGS = RUTA_BASE / "logs"
RUTA_LOGS.mkdir(parents=True, exist_ok=True)

# Archivo de log con fecha
fecha_actual = datetime.now().strftime("%Y-%m-%d")
ARCHIVO_LOG = RUTA_LOGS / f"motor_jaguar_{fecha_actual}.log"


def configurar_logging():
    """
    Configura el sistema de logging para el Motor Jaguar.
    Los logs se guardan en archivo y se muestran en consola con colores.

    Retorna:
        logging.Logger: Logger configurado
    """

    # Crear logger principal
    logger = logging.getLogger("MotorJaguar")
    logger.setLevel(logging.DEBUG)

    # Evitar duplicación de handlers
    if logger.handlers:
        return logger

    # Formato detallado con colores para consola
    formato_consola = "%(asctime)s | %(levelname)-8s | %(message)s"
    formato_archivo = "%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s"

    # ============================================================================
    # HANDLER PARA ARCHIVO
    # ============================================================================
    try:
        handler_archivo = logging.FileHandler(ARCHIVO_LOG, encoding='utf-8')
        handler_archivo.setLevel(logging.DEBUG)
        formatter_archivo = logging.Formatter(formato_archivo, datefmt="%Y-%m-%d %H:%M:%S")
        handler_archivo.setFormatter(formatter_archivo)
        logger.addHandler(handler_archivo)
    except Exception as e:
        print(f"⚠ Advertencia: No se pudo crear archivo de log: {e}")

    # ============================================================================
    # HANDLER PARA CONSOLA CON COLORES
    # ============================================================================
    handler_consola = logging.StreamHandler(sys.stdout)
    handler_consola.setLevel(logging.INFO)
    formatter_consola = logging.Formatter(formato_consola, datefmt="%H:%M:%S")
    handler_consola.setFormatter(formatter_consola)
    logger.addHandler(handler_consola)

    return logger


# Instancia global del logger
logger = configurar_logging()


def log_busqueda(palabra_clave, cantidad_resultados, duracion_segundos):
    """Registra un evento de búsqueda."""
    logger.info(f"🔍 Búsqueda: '{palabra_clave}' → {cantidad_resultados} resultados ({duracion_segundos:.2f}s)")


def log_descarga_iniciada(url, id_video):
    """Registra el inicio de una descarga."""
    logger.info(f"⬇️  Descarga iniciada: ID={id_video} | URL={url}")


def log_descarga_exitosa(id_video, nombre_archivo, tamaño_mb):
    """Registra una descarga exitosa."""
    logger.info(f"✓ Descarga completada: {nombre_archivo} ({tamaño_mb:.2f} MB)")


def log_descarga_error(id_video, error):
    """Registra un error en descarga."""
    logger.warning(f"✗ Error en descarga {id_video}: {error}")


def log_error_general(mensaje, excepcion=None):
    """Registra errores generales del sistema."""
    if excepcion:
        logger.error(f"{mensaje} → {excepcion}")
    else:
        logger.error(mensaje)


def log_advertencia(mensaje):
    """Registra advertencias del sistema."""
    logger.warning(f"⚠ {mensaje}")


def log_debug(mensaje):
    """Registra información de debug."""
    logger.debug(f"🐛 {mensaje}")


if __name__ == "__main__":
    # Test del sistema de logging
    logger.info("✓ Sistema de logging inicializado")
    logger.debug("Mensaje de debug de prueba")
    logger.warning("Advertencia de prueba")
    logger.error("Error de prueba")
    print(f"\n📄 Archivo de log: {ARCHIVO_LOG}")
