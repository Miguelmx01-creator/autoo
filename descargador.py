# Motor Jaguar - Descargador de Videos
# Módulo encargado de descargar videos y audio en máxima calidad

import json
import subprocess
import time
from pathlib import Path
from config import RUTA_DESCARGAS, REINTENTOS_MAXIMOS, DELAY_REINTENTO, TIMEOUT_RED, CALIDAD_MAXIMA_VIDEO
from logger import logger, log_descarga_iniciada, log_descarga_exitosa, log_descarga_error
from historial import registrar_descarga, registrar_error_descarga


def _obtener_metadatos_video(url_video):
    """
    Obtiene título y canal del video sin descargarlo.

    Retorna:
        tuple: (titulo, canal)
    """
    try:
        resultado = subprocess.run(
            [
                "yt-dlp",
                "--dump-json",
                "--no-warnings",
                "--skip-download",
                url_video,
            ],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_RED + 10,
        )
        if resultado.returncode == 0 and resultado.stdout.strip():
            info = json.loads(resultado.stdout.strip().split("\n")[0])
            return info.get("title", "Sin título"), info.get("uploader", "Desconocido")
    except Exception as error:
        logger.debug(f"No se pudieron obtener metadatos: {error}")

    return "Sin título", "Desconocido"


def descargar_video(url_video):
    """
    Descarga un video de YouTube en máxima calidad (hasta 1080p).
    Descarga tanto video como audio en la mejor calidad disponible.

    Parámetros:
        url_video (str): URL del video de YouTube a descargar

    Retorna:
        dict: Información de la descarga {exito, archivo, id, ruta_completa}

    Excepciones:
        Exception: Si después de reintentos falla la descarga
    """

    # Validar URL
    if not url_video or not isinstance(url_video, str):
        raise ValueError("La URL debe ser una cadena de texto válida")

    if "youtube.com" not in url_video and "youtu.be" not in url_video:
        raise ValueError("La URL debe ser de YouTube")

    # Extraer ID del video de la URL (formato simple)
    id_video = url_video.split("v=")[-1] if "v=" in url_video else url_video.split("/")[-1]
    id_video = id_video.split("&")[0]  # Remover parámetros adicionales

    print(f"\n⬇️  Iniciando descarga: {url_video}")
    print(f"   ID del video: {id_video}")

    # Registrar en logger
    log_descarga_iniciada(url_video, id_video)
    titulo, canal = _obtener_metadatos_video(url_video)

    # Patrón de nombre de archivo usando ID del video
    patron_salida = str(RUTA_DESCARGAS / f"{id_video}.%(ext)s")

    # Reintentos de descarga
    for intento in range(1, REINTENTOS_MAXIMOS + 1):
        inicio_descarga = time.time()
        try:
            # Comando yt-dlp para descargar en máxima calidad
            # Explicación de opciones:
            # -f: Selecciona el mejor formato (video + audio)
            # --merge-output-format: Combina video y audio en un contenedor
            # -o: Especifica patrón de salida
            comando = [
                "yt-dlp",
                "-f", f"(bestvideo[height<={CALIDAD_MAXIMA_VIDEO}]+bestaudio/best[height<={CALIDAD_MAXIMA_VIDEO}])",
                "--merge-output-format", "mp4",  # Formato de salida
                "-o", patron_salida,  # Patrón de nombre
                "--socket-timeout", str(TIMEOUT_RED),  # Timeout
                "--progress",  # Mostrar progreso
                url_video
            ]

            print(f"   Intento {intento}/{REINTENTOS_MAXIMOS}...")

            # Ejecutar descarga
            resultado = subprocess.run(
                comando,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_RED + 60
            )

            # Verificar éxito
            if resultado.returncode != 0:
                raise Exception(f"yt-dlp error: {resultado.stderr}")

            # Verificar que el archivo se creó
            archivos_descargados = list(RUTA_DESCARGAS.glob(f"{id_video}.*"))

            if not archivos_descargados:
                raise Exception("Archivo no encontrado después de descarga")

            archivo_descargado = archivos_descargados[0]

            print(f"   ✓ Descarga completada exitosamente")
            print(f"   📁 Archivo: {archivo_descargado.name}")
            print(f"   💾 Tamaño: {archivo_descargado.stat().st_size / (1024*1024):.2f} MB")

            tamaño_mb = archivo_descargado.stat().st_size / (1024*1024)
            duracion_descarga = time.time() - inicio_descarga
            log_descarga_exitosa(id_video, archivo_descargado.name, tamaño_mb)
            registrar_descarga(
                url_video,
                id_video,
                titulo,
                canal,
                archivo_descargado.name,
                tamaño_mb,
                duracion_descarga,
            )

            return {
                "exito": True,
                "archivo": archivo_descargado.name,
                "id": id_video,
                "ruta_completa": str(archivo_descargado),
                "url": url_video
            }

        except subprocess.TimeoutExpired:
            print(f"   ⏱ Intento {intento}/{REINTENTOS_MAXIMOS}: Timeout en descarga")
            if intento < REINTENTOS_MAXIMOS:
                time.sleep(DELAY_REINTENTO)
            continue

        except Exception as error:
            print(f"   ✗ Intento {intento}/{REINTENTOS_MAXIMOS}: Error - {error}")
            log_descarga_error(id_video, str(error))
            if intento < REINTENTOS_MAXIMOS:
                time.sleep(DELAY_REINTENTO)
            continue

    # Todos los reintentos fallaron
    mensaje_error = f"No se pudo descargar el video después de {REINTENTOS_MAXIMOS} intentos"
    print(f"   ✗ {mensaje_error}")
    registrar_error_descarga(url_video, id_video, mensaje_error)
    raise Exception(mensaje_error)


def descargar_multiples(lista_urls):
    """
    Descarga múltiples videos secuencialmente.

    Parámetros:
        lista_urls (list): Lista de URLs de videos a descargar

    Retorna:
        dict: Resumen de descargas {total, exitosas, fallidas, detalles}
    """

    if not lista_urls or not isinstance(lista_urls, list):
        raise ValueError("Debe proporcionar una lista de URLs")

    resultados = {
        "total": len(lista_urls),
        "exitosas": 0,
        "fallidas": 0,
        "detalles": []
    }

    print(f"\n{'='*60}")
    print(f"📥 DESCARGADOR DE VIDEOS - Motor Jaguar")
    print(f"{'='*60}")
    print(f"Total de videos a descargar: {len(lista_urls)}")

    for idx, url in enumerate(lista_urls, 1):
        print(f"\n[{idx}/{len(lista_urls)}]")

        try:
            resultado_descarga = descargar_video(url)
            resultados["exitosas"] += 1
            resultados["detalles"].append(resultado_descarga)

        except Exception as error:
            print(f"   ✗ Error en descarga: {error}")
            resultados["fallidas"] += 1
            resultados["detalles"].append({
                "exito": False,
                "url": url,
                "error": str(error)
            })

    # Mostrar resumen final
    print(f"\n{'='*60}")
    print(f"📊 RESUMEN DE DESCARGAS")
    print(f"{'='*60}")
    print(f"✓ Exitosas: {resultados['exitosas']}")
    print(f"✗ Fallidas: {resultados['fallidas']}")
    print(f"📂 Guardadas en: {RUTA_DESCARGAS}")

    return resultados


if __name__ == "__main__":
    # Script de prueba para el descargador
    try:
        url_prueba = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        resultado = descargar_video(url_prueba)
        print(f"\nResultado: {resultado}")
    except Exception as e:
        print(f"Error en descarga: {e}")
