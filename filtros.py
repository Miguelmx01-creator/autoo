# Motor Jaguar - Filtros Avanzados
# Módulo para aplicar filtros sofisticados a resultados de búsqueda

from logger import logger


class FiltroVideos:
    """
    Clase para aplicar filtros avanzados a listas de videos.
    Permite filtrar por duración, vistas, canal, fecha, etc.
    """

    def __init__(self, videos):
        """
        Inicializa el filtro con una lista de videos.

        Parámetros:
            videos (list): Lista de diccionarios con información de videos
        """
        self.videos_originales = videos.copy()
        self.videos_filtrados = videos.copy()
        logger.debug(f"Filtro creado con {len(videos)} videos")

    def por_duracion(self, minimo=None, maximo=None):
        """
        Filtra videos por duración en segundos.

        Parámetros:
            minimo (int): Duración mínima en segundos
            maximo (int): Duración máxima en segundos

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        def cumple_duracion(video):
            duracion = video.get("duracion", 0) or 0

            if minimo and duracion < minimo:
                return False
            if maximo and duracion > maximo:
                return False

            return True

        self.videos_filtrados = [v for v in self.videos_filtrados if cumple_duracion(v)]

        duracion_minima = minimo or "Sin límite"
        duracion_maxima = maximo or "Sin límite"
        logger.debug(f"Filtro duración: {len(self.videos_filtrados)} videos ({duracion_minima}s - {duracion_maxima}s)")

        return self

    def por_vistas(self, minimo=None, maximo=None):
        """
        Filtra videos por número de vistas.

        Parámetros:
            minimo (int): Número mínimo de vistas
            maximo (int): Número máximo de vistas

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        def cumple_vistas(video):
            vistas = video.get("vistas", 0) or 0

            if minimo and vistas < minimo:
                return False
            if maximo and vistas > maximo:
                return False

            return True

        self.videos_filtrados = [v for v in self.videos_filtrados if cumple_vistas(v)]

        logger.debug(f"Filtro vistas: {len(self.videos_filtrados)} videos")

        return self

    def por_canal(self, nombre_canal):
        """
        Filtra videos de un canal específico.

        Parámetros:
            nombre_canal (str): Nombre del canal a filtrar

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        nombre_canal_lower = nombre_canal.lower()

        self.videos_filtrados = [
            v for v in self.videos_filtrados 
            if nombre_canal_lower in (v.get("canal", "") or "").lower()
        ]

        logger.debug(f"Filtro canal '{nombre_canal}': {len(self.videos_filtrados)} videos")

        return self

    def por_titulo(self, palabras_clave):
        """
        Filtra videos que contengan palabras clave en el título.

        Parámetros:
            palabras_clave (str o list): Palabra(s) clave a buscar en título

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        if isinstance(palabras_clave, str):
            palabras_clave = [palabras_clave]

        palabras_clave = [p.lower() for p in palabras_clave]

        def cumple_titulo(video):
            titulo = (video.get("titulo", "") or "").lower()
            # Al menos una palabra clave debe estar en el título
            return any(palabra in titulo for palabra in palabras_clave)

        self.videos_filtrados = [v for v in self.videos_filtrados if cumple_titulo(v)]

        logger.debug(f"Filtro título: {len(self.videos_filtrados)} videos")

        return self

    def excluir_canal(self, nombre_canal):
        """
        Excluye videos de un canal específico.

        Parámetros:
            nombre_canal (str): Nombre del canal a excluir

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        nombre_canal_lower = nombre_canal.lower()

        self.videos_filtrados = [
            v for v in self.videos_filtrados 
            if nombre_canal_lower not in (v.get("canal", "") or "").lower()
        ]

        logger.debug(f"Excluido canal '{nombre_canal}': {len(self.videos_filtrados)} videos")

        return self

    def ordenar_por_vistas(self, descendente=True):
        """
        Ordena los videos por número de vistas.

        Parámetros:
            descendente (bool): Si True, orden descendente (más vistas primero)

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        self.videos_filtrados.sort(
            key=lambda v: v.get("vistas", 0) or 0,
            reverse=descendente
        )

        logger.debug(f"Ordenado por vistas: {'descendente' if descendente else 'ascendente'}")

        return self

    def ordenar_por_duracion(self, descendente=False):
        """
        Ordena los videos por duración.

        Parámetros:
            descendente (bool): Si True, orden descendente (más largo primero)

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        self.videos_filtrados.sort(
            key=lambda v: v.get("duracion", 0) or 0,
            reverse=descendente
        )

        logger.debug(f"Ordenado por duración: {'descendente' if descendente else 'ascendente'}")

        return self

    def limitar(self, cantidad):
        """
        Limita el número de resultados.

        Parámetros:
            cantidad (int): Número máximo de videos a retornar

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        self.videos_filtrados = self.videos_filtrados[:cantidad]

        logger.debug(f"Limitado a {cantidad} videos: {len(self.videos_filtrados)} resultados")

        return self

    def obtener(self):
        """
        Retorna los videos filtrados.

        Retorna:
            list: Lista de videos filtrados
        """

        cantidad_original = len(self.videos_originales)
        cantidad_final = len(self.videos_filtrados)

        logger.info(f"Filtrado completado: {cantidad_original} → {cantidad_final} videos ({100*cantidad_final/cantidad_original:.1f}%)")

        return self.videos_filtrados

    def resetear(self):
        """
        Reinicia los filtros a su estado original.

        Retorna:
            FiltroVideos: Instancia del filtro (permite encadenamiento)
        """

        self.videos_filtrados = self.videos_originales.copy()
        logger.debug("Filtros reiniciados")

        return self

    def estadisticas(self):
        """
        Retorna estadísticas sobre los videos filtrados.

        Retorna:
            dict: Diccionario con estadísticas
        """

        if not self.videos_filtrados:
            return {"total": 0}

        duraciones = [v.get("duracion", 0) or 0 for v in self.videos_filtrados]
        vistas = [v.get("vistas", 0) or 0 for v in self.videos_filtrados]

        stats = {
            "total": len(self.videos_filtrados),
            "duracion_minima": min(duraciones) if duraciones else 0,
            "duracion_maxima": max(duraciones) if duraciones else 0,
            "duracion_promedio": sum(duraciones) / len(duraciones) if duraciones else 0,
            "vistas_minima": min(vistas) if vistas else 0,
            "vistas_maxima": max(vistas) if vistas else 0,
            "vistas_promedio": sum(vistas) / len(vistas) if vistas else 0,
            "canales_unicos": len(set(v.get("canal", "Desconocido") for v in self.videos_filtrados))
        }

        return stats


if __name__ == "__main__":
    # Test de filtros
    print("✓ Módulo de filtros cargado")
