# 🎬 Motor Jaguar - Sistema de Descarga de Videos Culturales

**FASE 1 + FASE 2** - Sistema completo de automatización para descargar videos culturales usando `yt-dlp`

---

## 📋 Descripción General

Motor Jaguar es un sistema modular desarrollado en Python que permite buscar y descargar videos de YouTube de forma automática. Utiliza exclusivamente **yt-dlp** (sin API de Google) para máxima compatibilidad y libertad de uso.

**Características principales:**
- ✅ Búsqueda de videos con `ytsearch:` de yt-dlp
- ✅ Descarga en máxima calidad (hasta 1080p)
- ✅ Descarga combinada de video + audio
- ✅ Sistema de logging completo
- ✅ Historial de descargas (JSON)
- ✅ Filtros avanzados (vistas, duración, canal)
- ✅ Menú interactivo con 8 opciones
- ✅ Manejo robusto de errores con reintentos
- ✅ Código 100% comentado en español
- ✅ PEP 8 compliant

---

## 📁 Estructura del Proyecto

```
autoo/
├── requirements.txt              # Dependencias (solo yt-dlp)
├── config.py                     # Configuración centralizada
├── logger.py                     # Sistema de logging
├── buscador.py                   # Motor de búsqueda
├── descargador.py                # Motor de descarga
├── filtros.py                    # Filtros avanzados
├── historial.py                  # Gestión de historial
├── main.py                       # Orquestador principal
├── descargas_temporales/         # Carpeta de descargas (se crea automáticamente)
├── logs/                         # Carpeta de logs (se crea automáticamente)
├── historial_descargas.json      # Archivo de historial (se crea automáticamente)
└── README.md                     # Este archivo
```

---

## 🚀 Instalación

### 1. **Prerequisitos**
- Python 3.8 o superior
- pip (gestor de paquetes)

### 2. **Instalación de dependencias**

```powershell
# Navegar a la carpeta del proyecto
cd autoo

# Instalar dependencias
pip install -r requirements.txt
```

---

## 📖 Uso

### **Ejecutar el programa**

```powershell
python main.py
```

Se abrirá un menú interactivo con las siguientes opciones:

```
1. Buscar y descargar usando palabras clave predefinidas
2. Buscar usando palabra clave personalizada
3. Descargar desde URL específica
4. Ver historial de descargas
5. Estadísticas de descargas
6. Buscar en historial
7. Ver configuración
8. Salir
```

---

## 📚 Módulos Detallados

### **config.py**
Configuración centralizada del sistema.

**Características:**
- Rutas automáticas del proyecto
- Creación automática de carpeta `descargas_temporales`
- Lista de palabras clave predefinidas
- Parámetros de timeout y reintentos
- Configuración de yt-dlp

**Palabras clave predefinidas:**
- Banda Sinaloense en vivo
- Guelaguetza
- Danza folklórica mexicana
- Música tradicional zapoteca
- Son jarocho vivo
- Huapango mexicano

---

### **logger.py**
Sistema completo de logging con archivo y consola.

**Funciones principales:**
- `configurar_logging()` - Configura logger global
- `log_busqueda()` - Registra búsquedas
- `log_descarga_iniciada()` - Registra inicio de descarga
- `log_descarga_exitosa()` - Registra descarga exitosa
- `log_error_general()` - Registra errores

**Archivos de log:**
- Se guardan en `logs/motor_jaguar_YYYY-MM-DD.log`
- Formato: `TIMESTAMP | NIVEL | MÓDULO | FUNCIÓN:LÍNEA | MENSAJE`

---

### **buscador.py**
Motor de búsqueda usando `ytsearch:` de yt-dlp.

**Función principal:**
```python
buscar_videos(palabra_clave: str) -> list
```

**Parámetros:**
- `palabra_clave`: Término a buscar

**Retorna:**
- Lista de videos con: `id`, `url`, `titulo`, `canal`, `duracion`, `vistas`

**Características:**
- Busca 3 videos automáticamente (configurable)
- Reintentos automáticos
- Timeout de red configurable
- Manejo completo de errores

---

### **descargador.py**
Motor de descarga con máxima calidad.

**Funciones principales:**
```python
descargar_video(url_video: str) -> dict
descargar_multiples(lista_urls: list) -> dict
```

**Descarga:**
- Formato: MP4 (video + audio combinados)
- Calidad: Hasta 1080p
- Nombre: ID del video de YouTube
- Ubicación: `descargas_temporales/`

**Características:**
- Reintentos automáticos (3 intentos por defecto)
- Validación de URL
- Cálculo automático de tamaño
- Registro en historial

---

### **filtros.py**
Sistema de filtros avanzados encadenable.

**Clase principal:**
```python
class FiltroVideos:
	def por_duracion(minimo=None, maximo=None)
	def por_vistas(minimo=None, maximo=None)
	def por_canal(nombre_canal)
	def por_titulo(palabras_clave)
	def excluir_canal(nombre_canal)
	def ordenar_por_vistas(descendente=True)
	def ordenar_por_duracion(descendente=False)
	def limitar(cantidad)
	def obtener()
	def resetear()
	def estadisticas()
```

**Ejemplo de uso:**
```python
# Crear filtro con videos
filtro = FiltroVideos(videos_encontrados)

# Aplicar filtros (encadenables)
videos_filtrados = (filtro
	.por_vistas(minimo=100000)
	.por_duracion(maximo=1800)
	.ordenar_por_vistas(descendente=True)
	.limitar(5)
	.obtener())

# Ver estadísticas
stats = filtro.estadisticas()
```

---

### **historial.py**
Gestión de historial de descargas en JSON.

**Funciones principales:**
```python
obtener_historial() -> dict
guardar_historial(historial: dict) -> None
registrar_descarga(...) -> None
registrar_error_descarga(...) -> None
mostrar_historial(limite=10) -> None
estadisticas_historial() -> None
buscar_en_historial(termino: str) -> list
```

**Almacenamiento:**
- Archivo: `historial_descargas.json`
- Formato: JSON estructurado
- Campos: timestamp, fecha, URL, ID, título, canal, archivo, tamaño, duración

---

### **main.py**
Orquestador principal con menú interactivo.

**Opciones del menú:**

| Opción | Descripción |
|--------|-------------|
| 1 | Buscar con palabras clave predefinidas + filtros |
| 2 | Búsqueda personalizada |
| 3 | Descargar desde URL específica |
| 4 | Ver historial (últimas descargas) |
| 5 | Estadísticas (total, tamaño, canales) |
| 6 | Buscar en historial por término |
| 7 | Ver configuración actual |
| 8 | Salir |

---

## ⚙️ Configuración Avanzada

### **Modificar palabras clave**
Editar `config.py`:
```python
PALABRAS_CLAVE = [
	"Tu palabra clave aquí",
	"Otra palabra clave",
]
```

### **Cambiar camaño máximo de descarga**
Editar `config.py`:
```python
CALIDAD_MAXIMA_VIDEO = 1080  # Cambiar a 720 o menor si prefieres
```

### **Ajustar reintentos**
Editar `config.py`:
```python
REINTENTOS_MAXIMOS = 5  # Aumentar o disminuir según necesidad
DELAY_REINTENTO = 3  # Segundos de espera entre reintentos
```

---

## 📊 Ejemplo de Uso Completo

```powershell
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Ejecutar el programa
python main.py

# 3. Seleccionar opción 1 (palabras clave predefinidas)
# 4. Elegir "Banda Sinaloense en vivo"
# 5. Aplicar filtros (opcional)
# 6. Confirmar descarga
# 7. Esperar a que se descargue
# 8. Ver historial (opción 4)
# 9. Ver estadísticas (opción 5)
```

---

## 📝 Archivos Generados Automáticamente

### **logs/motor_jaguar_YYYY-MM-DD.log**
Archivo de registro detallado de todas las operaciones.

### **descargas_temporales/**
Carpeta donde se guardan todos los videos descargados con nombre de ID del video.

### **historial_descargas.json**
Archivo JSON con historial completo de descargas exitosas y errores.

**Ejemplo de contenido:**
```json
{
  "total": 2,
  "descargas": [
	{
	  "timestamp": "2024-01-15T14:30:00",
	  "fecha": "2024-01-15 14:30:00",
	  "url": "https://youtube.com/watch?v=...",
	  "id_video": "dQw4w9WgXcQ",
	  "titulo": "Video Title",
	  "canal": "Channel Name",
	  "archivo": "dQw4w9WgXcQ.mp4",
	  "tamaño_mb": 45.67,
	  "duracion_segundos": 215.3
	}
  ]
}
```

---

## 🛠️ Troubleshooting

### **Error: yt-dlp no encontrado**
```powershell
pip install --upgrade yt-dlp
```

### **Error: Descarga muy lenta**
Verificar conexión a internet o aumentar `TIMEOUT_RED` en `config.py`

### **Error: Video no encontrado**
La palabra clave puede estar mal escrita o el video fue eliminado.

### **Error: Carpeta de descargas no existe**
Se crea automáticamente al ejecutar `config.py`

---

## 📞 Soporte

Para reportar problemas o sugerencias, revisa los logs en `logs/` para más información detallada.

---

## ✨ FASE 1 vs FASE 2

### **FASE 1 - Funcionalidad Básica**
- Búsqueda de videos
- Descarga con máxima calidad
- Menú básico (5 opciones)

### **FASE 2 - Mejoras Avanzadas**
- Sistema de logging completo
- Historial de descargas (JSON)
- Filtros avanzados y encadenables
- Menú expandido (8 opciones)
- Búsqueda en historial
- Estadísticas detalladas

---

## 📄 Licencia

Este proyecto se proporciona tal cual, para uso educativo y personal.

---

**Motor Jaguar © 2024 - Sistema de Descarga de Videos Culturales**
