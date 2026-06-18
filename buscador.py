# Motor Jaguar - Buscador de Videos
# Módulo encargado de buscar videos en YouTube usando yt-dlp
# Utiliza la sintaxis 'ytsearch:' de yt-dlp sin depender de la API de Google

import json
import subprocess
import time
from config import LIMITE_RESULTADOS, REINTENTOS_MAXIMOS, DELAY_REINTENTO, TIMEOUT_RED
from logger import logger, log_busqueda, log_error_general, log_debug


def buscar_videos(palabra_clave):
    """
    Busca videos en YouTube usando yt-dlp con la sintaxis ytsearch:.

    Parámetros:
        palabra_clave (str): La palabra clave a buscar en YouTube

    Retorna:
        list: Lista con diccionarios contiendo {id, url, titulo, canal}
              de los 3 mejores videos encontrados

    Excepciones:
        Exception: Si después de todos los reintentos falla la búsqueda
    """

    # Validar que la palabra clave no esté vacía
    if not palabra_clave or not isinstance(palabra_clave, str):
        raise ValueError("La palabra clave debe ser una cadena de texto no vacía")

    # Limpiar espacios en blanco
    palabra_clave = palabra_clave.strip()

    # Formato de búsqueda de yt-dlp: ytsearch + cantidad + palabra clave
    query_busqueda = f"ytsearch{LIMITE_RESULTADOS}:{palabra_clave}"

    print(f"\n🔍 Iniciando búsqueda: '{palabra_clave}'...")
    inicio_busqueda = time.time()

    # Intentar la búsqueda con reintentos
    for intento in range(1, REINTENTOS_MAXIMOS + 1):
        try:
            # Comando para ejecutar yt-dlp con extracción de información
            comando = [
                "yt-dlp",
                "--dump-json",  # Salida en formato JSON
                "--no-warnings",  # Suprimir advertencias
                "--socket-timeout", str(TIMEOUT_RED),  # Timeout de red
                query_busqueda
            ]

            # Ejecutar el comando y capturar la salida
            resultado = subprocess.run(
                comando,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_RED + 10
            )

            # Verificar si el comando fue exitoso
            if resultado.returncode != 0:
                raise Exception(f"yt-dlp error: {resultado.stderr}")

            # Procesar la salida JSON
            videos_encontrados = []

            # Cada línea es un JSON válido
            for linea in resultado.stdout.strip().split('\n'):
                if not linea:
                    continue

                try:
                    video_info = json.loads(linea)

                    # Extraer información relevante del video
                    video_procesado = {
                        "id": video_info.get("id"),
                        "url": video_info.get("webpage_url"),
                        "titulo": video_info.get("title"),
                        "canal": video_info.get("uploader"),
                        "duracion": video_info.get("duration"),
                        "vistas": video_info.get("view_count"),
                    }

                    videos_encontrados.append(video_procesado)

                except json.JSONDecodeError as e:
                    print(f"⚠ Advertencia: No se pudo procesar JSON: {e}")
                    continue

            # Validar que se encontraron videos
            if not videos_encontrados:
                raise Exception("No se encontraron videos para esta búsqueda")

            # Retornar los resultados
            print(f"✓ Búsqueda exitosa: {len(videos_encontrados)} video(s) encontrado(s)")
            for i, video in enumerate(videos_encontrados, 1):
                print(f"  {i}. {video['titulo']} - {video['canal']}")

            # Registrar en logger
            duracion_segundos = time.time() - inicio_busqueda
            log_busqueda(palabra_clave, len(videos_encontrados), duracion_segundos)

            return videos_encontrados

        except subprocess.TimeoutExpired:
            print(f"⏱ Intento {intento}/{REINTENTOS_MAXIMOS}: Timeout en búsqueda")
            if intento < REINTENTOS_MAXIMOS:
                time.sleep(DELAY_REINTENTO)
            continue

        except Exception as error:
            print(f"✗ Intento {intento}/{REINTENTOS_MAXIMOS}: Error en búsqueda - {error}")
            if intento < REINTENTOS_MAXIMOS:
                time.sleep(DELAY_REINTENTO)
            continue

    # Si llegamos aquí, todos los reintentos fallaron
    mensaje_error = f"No se pudo completar la búsqueda después de {REINTENTOS_MAXIMOS} intentos"
    print(f"✗ {mensaje_error}")
    log_error_general(f"Búsqueda fallida: {palabra_clave}", mensaje_error)
    raise Exception(mensaje_error)


if __name__ == "__main__":
    # Script de prueba para el buscador
    try:
        videos = buscar_videos("Banda Sinaloense en vivo")
        print("\n📊 Resultados:")
        for video in videos:
            print(f"\nID: {video['id']}")
            print(f"Título: {video['titulo']}")
            print(f"Canal: {video['canal']}")
            print(f"URL: {video['url']}")
    except Exception as e:
        print(f"Error en búsqueda: {e}")
