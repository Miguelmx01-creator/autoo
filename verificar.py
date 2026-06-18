# Motor Jaguar - Verificación de Instalación
# Script para verificar que todo esté correctamente configurado

import sys
import os
from pathlib import Path

print("\n" + "="*70)
print(" "*15 + "🎬 MOTOR JAGUAR - VERIFICACIÓN DE INSTALACIÓN")
print("="*70)

# 1. Verificar Python
print(f"\n✓ Python: {sys.version.split()[0]}")
print(f"  Ubicación: {sys.executable}")

# 2. Verificar módulos internos
print("\n📦 Módulos internos:")
modulos_internos = ["json", "subprocess", "time", "pathlib", "logging"]
for modulo in modulos_internos:
    try:
        __import__(modulo)
        print(f"  ✓ {modulo}")
    except ImportError:
        print(f"  ✗ {modulo} - NO DISPONIBLE")

# 3. Verificar yt-dlp
print("\n🎥 Verificar yt-dlp:")
try:
    import yt_dlp
    print(f"  ✓ yt-dlp instalado")
    print(f"  Versión: {yt_dlp.__version__}")
except ImportError:
    print(f"  ✗ yt-dlp NO instalado")
    print(f"  Instalar con: pip install yt-dlp")

# 4. Verificar estructura de carpetas
print("\n📁 Estructura de carpetas:")
carpetas_esperadas = {
    "descargas_temporales": "Carpetas de descargas",
    "logs": "Carpetas de logs"
}

ruta_base = Path(__file__).parent.resolve()
for carpeta, descripcion in carpetas_esperadas.items():
    ruta = ruta_base / carpeta
    if ruta.exists():
        print(f"  ✓ {carpeta}/ ({descripcion})")
    else:
        print(f"  ⚠ {carpeta}/ NO EXISTE (se creará al ejecutar)")

# 5. Verificar archivos de configuración
print("\n📄 Archivos del proyecto:")
archivos_esperados = [
    "config.py",
    "logger.py",
    "buscador.py",
    "descargador.py",
    "filtros.py",
    "historial.py",
    "main.py",
    "requirements.txt",
    "README.md"
]

for archivo in archivos_esperados:
    ruta = ruta_base / archivo
    if ruta.exists():
        tamaño = ruta.stat().st_size
        print(f"  ✓ {archivo} ({tamaño} bytes)")
    else:
        print(f"  ✗ {archivo} NO ENCONTRADO")

# 6. Validar archivos Python
print("\n🐍 Validación de sintaxis Python:")
archivos_python = [
    "config.py",
    "logger.py",
    "buscador.py",
    "descargador.py",
    "filtros.py",
    "historial.py",
    "main.py"
]

import py_compile

for archivo in archivos_python:
    ruta = ruta_base / archivo
    try:
        py_compile.compile(str(ruta), doraise=True)
        print(f"  ✓ {archivo} - Sintaxis válida")
    except py_compile.PyCompileError as e:
        print(f"  ✗ {archivo} - Error de sintaxis: {e}")

# 7. Resumen final
print("\n" + "="*70)
print("✓ VERIFICACIÓN COMPLETADA")
print("="*70)
print("\n📖 Próximos pasos:")
print("  1. pip install -r requirements.txt")
print("  2. python main.py")
print("\n" + "="*70 + "\n")
