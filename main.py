# Motor Jaguar - Orquestador Principal FASE 1 + FASE 2
# Script principal que coordina la búsqueda y descarga de videos culturales
# Integra logging, historial, y filtros avanzados

import sys
from buscador import buscar_videos
from descargador import descargar_multiples
from config import PALABRAS_CLAVE, RUTA_DESCARGAS
from logger import logger
from historial import mostrar_historial, estadisticas_historial, buscar_en_historial
from filtros import FiltroVideos


def mostrar_menu():
    """
    Muestra el menú principal de opciones del Motor Jaguar.
    """
    print("\n" + "="*70)
    print(" "*15 + "🎬 MOTOR JAGUAR - FASE 1 + 2 🎬")
    print(" "*10 + "Sistema de Descarga de Videos Culturales")
    print("="*70)
    print("\n¿Qué deseas hacer?")
    print("\n1. Buscar y descargar usando palabras clave predefinidas")
    print("2. Buscar usando palabra clave personalizada")
    print("3. Descargar desde URL específica")
    print("4. Ver historial de descargas")
    print("5. Estadísticas de descargas")
    print("6. Buscar en historial")
    print("7. Ver configuración")
    print("8. Salir")
    print("\n" + "-"*70)

    opcion = input("Selecciona una opción (1-8): ").strip()
    return opcion


def opcion_palabras_clave():
    """
    Opción 1: Busca y descarga usando palabras clave predefinidas.
    """
    print("\n📋 Palabras clave disponibles:")
    for idx, palabra in enumerate(PALABRAS_CLAVE, 1):
        print(f"   {idx}. {palabra}")

    try:
        seleccion = int(input("\nSelecciona una palabra clave (número): ")) - 1
        if seleccion < 0 or seleccion >= len(PALABRAS_CLAVE):
            print("✗ Selección inválida")
            return

        palabra_seleccionada = PALABRAS_CLAVE[seleccion]
        print(f"\n🔎 Buscando: '{palabra_seleccionada}'")

        # Buscar videos
        videos = buscar_videos(palabra_seleccionada)

        if not videos:
            print("✗ No se encontraron videos")
            return

        # Mostrar opciones de filtrado
        print("\n🔍 ¿Deseas aplicar filtros avanzados? (s/n): ", end="")
        aplicar_filtros = input().strip().lower() == "s"

        if aplicar_filtros:
            filtro = FiltroVideos(videos)

            # Preguntar qué filtro aplicar
            print("\n📊 Opciones de filtrado:")
            print("1. Por número de vistas (mínimo)")
            print("2. Por duración (máximo)")
            print("3. Ordenar por vistas")
            print("4. Cancelar filtros")

            opcion_filtro = input("Selecciona (1-4): ").strip()

            if opcion_filtro == "1":
                try:
                    vistas_min = int(input("Vistas mínimas (ej: 100000): "))
                    filtro.por_vistas(minimo=vistas_min)
                except ValueError:
                    print("⚠ Valor inválido, se omite filtro")

            elif opcion_filtro == "2":
                try:
                    duracion_max = int(input("Duración máxima en minutos (ej: 30): ")) * 60
                    filtro.por_duracion(maximo=duracion_max)
                except ValueError:
                    print("⚠ Valor inválido, se omite filtro")

            elif opcion_filtro == "3":
                filtro.ordenar_por_vistas(descendente=True)

            videos = filtro.obtener()

        # Extraer URLs
        urls = [video["url"] for video in videos]

        # Preguntar si descargar
        confirmacion = input("\n¿Descargar estos videos? (s/n): ").strip().lower()
        if confirmacion == "s":
            resultado = descargar_multiples(urls)
            print(f"\n✓ Proceso completado: {resultado['exitosas']} descargados, {resultado['fallidas']} errores")

    except ValueError:
        print("✗ Por favor ingresa un número válido")
    except Exception as e:
        print(f"✗ Error: {e}")
        logger.error(f"Error en opción 1: {e}")


def opcion_palabra_personalizada():
    """
    Opción 2: Busca usando palabra clave personalizada.
    """
    palabra = input("\n🔍 Ingresa la palabra clave a buscar: ").strip()

    if not palabra:
        print("✗ La palabra clave no puede estar vacía")
        return

    try:
        # Buscar videos
        videos = buscar_videos(palabra)

        if not videos:
            print("✗ No se encontraron videos")
            return

        # Mostrar resultados
        print("\n📊 Resultados encontrados:")
        for idx, video in enumerate(videos, 1):
            print(f"\n{idx}. {video['titulo']}")
            print(f"   Canal: {video['canal']}")
            print(f"   URL: {video['url']}")

        # Preguntar si descargar
        confirmacion = input("\n¿Descargar todos estos videos? (s/n): ").strip().lower()
        if confirmacion == "s":
            urls = [video["url"] for video in videos]
            resultado = descargar_multiples(urls)
            print(f"\n✓ Proceso completado: {resultado['exitosas']} descargados, {resultado['fallidas']} errores")

    except Exception as e:
        print(f"✗ Error: {e}")
        logger.error(f"Error en opción 2: {e}")


def opcion_url_especifica():
    """
    Opción 3: Descarga desde URL específica.
    """
    url = input("\n🔗 Ingresa la URL del video: ").strip()

    if not url:
        print("✗ La URL no puede estar vacía")
        return

    try:
        resultado = descargar_multiples([url])
        if resultado['exitosas'] > 0:
            print("\n✓ Video descargado exitosamente")
        else:
            print("\n✗ Error en la descarga")

    except Exception as e:
        print(f"✗ Error: {e}")
        logger.error(f"Error en opción 3: {e}")


def opcion_ver_historial():
    """
    Opción 4: Ver historial de descargas.
    """
    try:
        limite = 10
        print(f"\n¿Cuántos registros deseas ver? (default: {limite}): ", end="")
        try:
            entrada = input().strip()
            if entrada:
                limite = int(entrada)
        except ValueError:
            pass

        mostrar_historial(limite)
    except Exception as e:
        print(f"✗ Error: {e}")
        logger.error(f"Error en opción 4: {e}")


def opcion_estadisticas():
    """
    Opción 5: Mostrar estadísticas del historial.
    """
    try:
        estadisticas_historial()
    except Exception as e:
        print(f"✗ Error: {e}")
        logger.error(f"Error en opción 5: {e}")


def opcion_buscar_historial():
    """
    Opción 6: Buscar en el historial.
    """
    try:
        termino = input("\n🔍 Ingresa término a buscar (título, canal, ID): ").strip()

        if not termino:
            print("✗ El término no puede estar vacío")
            return

        resultados = buscar_en_historial(termino)

        if not resultados:
            print(f"✗ No se encontraron coincidencias para '{termino}'")
            return

        print(f"\n✓ Se encontraron {len(resultados)} resultado(s):")
        for idx, resultado in enumerate(resultados, 1):
            print(f"\n{idx}. {resultado.get('titulo', 'Sin título')}")
            if "error" not in resultado:
                print(f"   Archivo: {resultado.get('archivo')}")
                print(f"   Tamaño: {resultado.get('tamaño_mb')} MB")
                print(f"   Fecha: {resultado.get('fecha')}")
            else:
                print(f"   Estado: ERROR - {resultado.get('error')}")

    except Exception as e:
        print(f"✗ Error: {e}")
        logger.error(f"Error en opción 6: {e}")


def opcion_configuracion():
    """
    Opción 7: Muestra la configuración actual del sistema.
    """
    print("\n⚙️  CONFIGURACIÓN ACTUAL DEL MOTOR JAGUAR")
    print("="*70)
    print(f"\n📁 Carpeta de descargas: {RUTA_DESCARGAS}")
    print(f"\n🔑 Palabras clave configuradas ({len(PALABRAS_CLAVE)} total):")
    for idx, palabra in enumerate(PALABRAS_CLAVE, 1):
        print(f"   {idx}. {palabra}")
    print("\n" + "="*70)


def main():
    """
    Función principal que controla el flujo de la aplicación.
    """
    logger.info("✓ Motor Jaguar FASE 1 + FASE 2 iniciado correctamente")
    print("\n✓ Motor Jaguar FASE 1 + FASE 2 iniciado correctamente")

    while True:
        try:
            opcion = mostrar_menu()

            if opcion == "1":
                opcion_palabras_clave()
            elif opcion == "2":
                opcion_palabra_personalizada()
            elif opcion == "3":
                opcion_url_especifica()
            elif opcion == "4":
                opcion_ver_historial()
            elif opcion == "5":
                opcion_estadisticas()
            elif opcion == "6":
                opcion_buscar_historial()
            elif opcion == "7":
                opcion_configuracion()
            elif opcion == "8":
                print("\n👋 ¡Hasta pronto! Motor Jaguar finalizado.\n")
                logger.info("Motor Jaguar finalizado por el usuario")
                sys.exit(0)
            else:
                print("✗ Opción no válida. Por favor selecciona 1-8")

        except KeyboardInterrupt:
            print("\n\n👋 Motor Jaguar interrumpido por el usuario.\n")
            logger.info("Motor Jaguar interrumpido por Ctrl+C")
            sys.exit(0)
        except Exception as e:
            print(f"✗ Error inesperado: {e}")
            logger.error(f"Error inesperado en main: {e}")


if __name__ == "__main__":
    main()
