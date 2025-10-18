# 🖼️ Descargador y Procesador de Imágenes

Scripts para descargar imágenes de Google y remover fondos automáticamente.

## 📋 Instalación

### 1. Instalar Python
- Descarga Python desde [python.org](https://python.org)
- ✅ Marca "Add Python to PATH" durante la instalación

### 2. Instalar dependencias
```bash
pip install requests selenium pillow rembg webdriver-manager
```

### 3. Instalar Chrome
- Descarga Chrome desde [google.com/chrome](https://google.com/chrome)
- El script lo detectará automáticamente

## 🚀 Uso

### Paso 1: Descargar imágenes
```bash
python obtener_imagenes_scrap.py
```
- Descarga 20 imágenes de Google Images
- Las guarda en `imagenes_descargadas/`

### Paso 2: Remover fondos
```bash
python remover_fondo.py
```
- Procesa todas las imágenes automáticamente
- Las guarda en `imagenes_sin_fondo/`

## 📁 Estructura de carpetas
```
📦 proyecto/
├── 📁 imagenes_descargadas/     # Imágenes originales
│   └── 📁 ketchup_alacena/
├── 📁 imagenes_sin_fondo/       # Imágenes sin fondo
│   └── 📁 ketchup_alacena/
├── 📄 obtener_imagenes_scrap.py # Script descarga
└── 📄 remover_fondo.py          # Script remover fondo
```

## ⚡ Comandos rápidos
```bash
# Instalar todo de una vez
pip install requests selenium pillow rembg webdriver-manager

# Ejecutar todo el proceso
python obtener_imagenes_scrap.py && python remover_fondo.py
```

## 🔧 Solución de problemas

**Error de Chrome**: Instala Chrome y reinicia el terminal
**Error de dependencias**: Ejecuta `pip install --upgrade pip` primero
**Imágenes no se descargan**: Verifica tu conexión a internet

---
💡 **Tip**: Los scripts procesan automáticamente todas las carpetas que encuentren
