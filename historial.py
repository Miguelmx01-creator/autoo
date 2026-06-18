# Motor Jaguar - Gestión de Historial
# Módulo para guardar y consultar el historial de descargas

import json
import time
from datetime import datetime
from pathlib import Path
from config import RUTA_BASE
from logger import logger

# Archivo de historial en JSON
ARCHIVO_HISTORIAL = RUTA_BASE / "historial_descargas.json"


def obtener_historial():
    """
    Carga el historial de descargas desde archivo JSON.

    Retorna:
        dict: Historial con estructura {total, descargas: []}
    """

    try:
        if ARCHIVO_HISTORIAL.exists():
            with open(ARCHIVO_HISTORIAL, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Crear historial vacío si no existe
            return {"total": 0, "descargas": []}
    except Exception as e:
        logger.warning(f"Error al leer historial: {e}")
        return {"total": 0, "descargas": []}


def guardar_historial(historial):
    """
    Guarda el historial de descargas en archivo JSON.

    Parámetros:
        historial (dict): Historial a guardar
    """

    try:
        with open(ARCHIVO_HISTORIAL, 'w', encoding='utf-8') as f:
            json.dump(historial, f, indent=2, ensure_ascii=False)
        logger.debug(f"Historial guardado: {len(historial['descargas'])} descargas registradas")
    except Exception as e:
        logger.error(f"Error al guardar historial: {e}")


def registrar_descarga(url, id_video, titulo, canal, archivo_local, tamaño_mb, duracion_segundos):
    """
    Registra una descarga exitosa en el historial.

    Parámetros:
        url (str): URL del video
        id_video (str): ID único de YouTube
        titulo (str): Título del video
        canal (str): Nombre del canal
        archivo_local (str): Nombre del archivo descargado
        tamaño_mb (float): Tamaño del archivo en MB
        duracion_segundos (float): Tiempo que tomó descargar
    """

    historial = obtener_historial()

    # Crear registro de descarga
    registro = {
        "timestamp": datetime.now().isoformat(),
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "url": url,
        "id_video": id_video,
        "titulo": titulo,
        "canal": canal,
        "archivo": archivo_local,
        "tamaño_mb": round(tamaño_mb, 2),
        "duracion_segundos": round(duracion_segundos, 2),
    }

    # Agregar al historial
    historial["descargas"].append(registro)
    historial["total"] = len(historial["descargas"])

    # Guardar
    guardar_historial(historial)
    logger.info(f"Descarga registrada en historial: {titulo}")


def registrar_error_descarga(url, id_video, error):
    """
    Registra un error de descarga en el historial.

    Parámetros:
        url (str): URL del video
        id_video (str): ID del video
        error (str): Mensaje de error
    """

    historial = obtener_historial()

    registro = {
        "timestamp": datetime.now().isoformat(),
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "url": url,
        "id_video": id_video,
        "error": error,
        "estado": "error"
    }

    historial["descargas"].append(registro)
    guardar_historial(historial)
    logger.warning(f"Error registrado en historial: {id_video}")


def mostrar_historial(limite=10):
    """
    Muestra el historial reciente de descargas.

    Parámetros:
        limite (int): Número máximo de registros a mostrar
    """

    historial = obtener_historial()

    if not historial["descargas"]:
        print("\n📭 No hay descargas registradas")
        return

    print("\n" + "="*80)
    print("📜 HISTORIAL DE DESCARGAS (ÚLTIMAS DESCARGAS)")
    print("="*80)

    # Mostrar los últimos 'limite' registros
    descargas_recientes = historial["descargas"][-limite:]

    for idx, descarga in enumerate(descargas_recientes, 1):
        # Verificar si es descarga exitosa o error
        if "error" in descarga:
            print(f"\n❌ [{idx}] ERROR")
            print(f"   Fecha: {descarga['fecha']}")
            print(f"   ID: {descarga['id_video']}")
            print(f"   URL: {descarga['url']}")
            print(f"   Error: {descarga['error']}")
        else:
            print(f"\n✓ [{idx}] {descarga['titulo']}")
            print(f"   Canal: {descarga['canal']}")
            print(f"   Fecha: {descarga['fecha']}")
            print(f"   Archivo: {descarga['archivo']}")
            print(f"   Tamaño: {descarga['tamaño_mb']} MB")
            print(f"   Tiempo: {descarga['duracion_segundos']}s")

    print(f"\n" + "="*80)
    print(f"Total de registros: {historial['total']}")
    print("="*80)


def estadisticas_historial():
    """
    Muestra estadísticas generales del historial.
    """

    historial = obtener_historial()

    if not historial["descargas"]:
        print("\n📭 No hay datos para mostrar estadísticas")
        return

    # Calcular estadísticas
    descargas_exitosas = [d for d in historial["descargas"] if "error" not in d]
    descargas_error = [d for d in historial["descargas"] if "error" in d]

    tamaño_total_mb = sum(d.get("tamaño_mb", 0) for d in descargas_exitosas)
    tiempo_total = sum(d.get("duracion_segundos", 0) for d in descargas_exitosas)

    canales_unicos = set(d.get("canal", "Desconocido") for d in descargas_exitosas)

    # Mostrar estadísticas
    print("\n" + "="*80)
    print("📊 ESTADÍSTICAS DEL HISTORIAL")
    print("="*80)
    print(f"\n📥 Descargas Exitosas: {len(descargas_exitosas)}")
    print(f"❌ Descargas con Error: {len(descargas_error)}")
    print(f"📝 Total de Registros: {historial['total']}")
    print(f"\n💾 Tamaño Total Descargado: {tamaño_total_mb:.2f} MB")
    print(f"⏱️  Tiempo Total de Descarga: {tiempo_total:.0f} segundos ({tiempo_total/60:.1f} minutos)")
    print(f"🎬 Canales Únicos: {len(canales_unicos)}")

    if descargas_exitosas:
        print(f"\n📈 Estadísticas por Video:")
        print(f"   Promedio de tamaño: {tamaño_total_mb/len(descargas_exitosas):.2f} MB")
        print(f"   Promedio de tiempo: {tiempo_total/len(descargas_exitosas):.1f}s")

    print("\n" + "="*80)


def buscar_en_historial(termino):
    """
    Busca en el historial por título, canal o ID de video.

    Parámetros:
        termino (str): Término de búsqueda

    Retorna:
        list: Lista de registros que coinciden
    """

    historial = obtener_historial()
    resultados = []
    termino_lower = termino.lower()

    for descarga in historial["descargas"]:
        # Buscar en campos relevantes
        if (termino_lower in descarga.get("titulo", "").lower() or
            termino_lower in descarga.get("canal", "").lower() or
            termino_lower in descarga.get("id_video", "").lower() or
            termino_lower in descarga.get("archivo", "").lower()):
            resultados.append(descarga)

    return resultados


if __name__ == "__main__":
    # Test del historial
    print("✓ Módulo de historial cargado")

    # Mostrar historial existente
    mostrar_historial(5)

    # Mostrar estadísticas
    estadisticas_historial()
