import os
import glob
from PIL import Image
from rembg import remove, new_session
import time

def remover_fondo_imagen(input_path, output_path):
    """
    Remueve el fondo de una imagen usando rembg
    """
    try:
        print(f"[INFO] Procesando: {os.path.basename(input_path)}")
        
        # Abrir imagen
        with open(input_path, 'rb') as input_file:
            input_data = input_file.read()
        
        # Remover fondo
        output_data = remove(input_data)
        
        # Guardar imagen sin fondo
        with open(output_path, 'wb') as output_file:
            output_file.write(output_data)
        
        print(f"[OK] Fondo removido: {os.path.basename(output_path)}")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error procesando {input_path}: {e}")
        return False

def procesar_carpeta_imagenes(carpeta_origen, carpeta_destino):
    """
    Procesa todas las imágenes de una carpeta
    """
    # Crear carpeta de destino si no existe
    if not os.path.exists(carpeta_destino):
        os.makedirs(carpeta_destino)
    
    # Buscar todas las imágenes
    extensiones = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff']
    imagenes = []
    
    for extension in extensiones:
        imagenes.extend(glob.glob(os.path.join(carpeta_origen, extension)))
        imagenes.extend(glob.glob(os.path.join(carpeta_origen, extension.upper())))
    
    print(f"[INFO] Encontradas {len(imagenes)} imágenes en {carpeta_origen}")
    
    exitosas = 0
    for imagen_path in imagenes:
        # Crear nombre de archivo de salida
        nombre_archivo = os.path.basename(imagen_path)
        nombre_sin_extension = os.path.splitext(nombre_archivo)[0]
        archivo_salida = f"{nombre_sin_extension}_sin_fondo.png"
        output_path = os.path.join(carpeta_destino, archivo_salida)
        
        # Procesar imagen
        if remover_fondo_imagen(imagen_path, output_path):
            exitosas += 1
    
    print(f"[INFO] Procesadas exitosamente: {exitosas}/{len(imagenes)} imágenes")
    return exitosas

def procesar_todas_las_carpetas():
    """
    Procesa todas las carpetas de imágenes descargadas
    """
    carpeta_base = "imagenes_descargadas"
    carpeta_salida = "imagenes_sin_fondo"
    
    if not os.path.exists(carpeta_base):
        print(f"[ERROR] No se encontró la carpeta {carpeta_base}")
        return
    
    # Crear carpeta principal de salida
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)
    
    # Buscar todas las subcarpetas
    subcarpetas = [d for d in os.listdir(carpeta_base) 
                   if os.path.isdir(os.path.join(carpeta_base, d))]
    
    print(f"[INFO] Encontradas {len(subcarpetas)} carpetas para procesar")
    print("=" * 60)
    
    total_imagenes = 0
    total_exitosas = 0
    
    for subcarpeta in subcarpetas:
        print(f"\n[INFO] Procesando carpeta: {subcarpeta}")
        print("-" * 40)
        
        carpeta_origen = os.path.join(carpeta_base, subcarpeta)
        carpeta_destino = os.path.join(carpeta_salida, subcarpeta)
        
        # Contar imágenes en la carpeta
        extensiones = ['*.jpg', '*.jpeg', '*.png', '*.bmp', '*.tiff']
        imagenes_carpeta = []
        for extension in extensiones:
            imagenes_carpeta.extend(glob.glob(os.path.join(carpeta_origen, extension)))
            imagenes_carpeta.extend(glob.glob(os.path.join(carpeta_origen, extension.upper())))
        
        total_imagenes += len(imagenes_carpeta)
        
        # Procesar carpeta
        exitosas = procesar_carpeta_imagenes(carpeta_origen, carpeta_destino)
        total_exitosas += exitosas
    
    print("\n" + "=" * 60)
    print(f"[OK] Procesamiento completado!")
    print(f"[INFO] Total de imágenes procesadas: {total_exitosas}/{total_imagenes}")
    print(f"[INFO] Imágenes sin fondo guardadas en: {carpeta_salida}/")

def remover_fondo_una_imagen(ruta_imagen):
    """
    Remueve el fondo de una imagen específica
    """
    if not os.path.exists(ruta_imagen):
        print(f"[ERROR] No se encontró la imagen: {ruta_imagen}")
        return False
    
    # Crear nombre de salida
    directorio = os.path.dirname(ruta_imagen)
    nombre_archivo = os.path.basename(ruta_imagen)
    nombre_sin_extension = os.path.splitext(nombre_archivo)[0]
    archivo_salida = f"{nombre_sin_extension}_sin_fondo.png"
    output_path = os.path.join(directorio, archivo_salida)
    
    return remover_fondo_imagen(ruta_imagen, output_path)

if __name__ == "__main__":
    print("[INFO] Iniciando remoción automática de fondos...")
    print("=" * 60)
    
    # Procesar todas las carpetas
    procesar_todas_las_carpetas()
    
    print("\n[INFO] ¡Proceso completado!")
    print("[INFO] Las imágenes sin fondo están en la carpeta 'imagenes_sin_fondo/'")

