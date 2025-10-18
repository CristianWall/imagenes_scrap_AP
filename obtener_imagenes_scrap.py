import os
import requests
import json
import time
from urllib.parse import quote
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def descargar_imagenes_unsplash(palabra, num_imagenes=2):
    """
    Descarga imágenes usando la API gratuita de Unsplash
    """
    # Crear directorio para las imágenes
    download_folder = 'imagenes_descargadas'
    if not os.path.exists(download_folder):
        os.makedirs(download_folder)
    
    # Crear subdirectorio para esta palabra
    palabra_folder = os.path.join(download_folder, palabra.replace(' ', '_'))
    if not os.path.exists(palabra_folder):
        os.makedirs(palabra_folder)
    
    try:
        print(f"Buscando {num_imagenes} imágenes para: {palabra}")
        
        # API gratuita de Unsplash (sin autenticación para búsquedas básicas)
        url = f"https://api.unsplash.com/search/photos"
        params = {
            'query': palabra,
            'per_page': num_imagenes,
            'client_id': 'TU_UNSPLASH_ACCESS_KEY'  # Opcional, pero recomendado
        }
        
        # Si no tienes API key de Unsplash, usa una alternativa
        if params['client_id'] == 'TU_UNSPLASH_ACCESS_KEY':
            # Usar Pexels API (también gratuita)
            url = "https://api.pexels.com/v1/search"
            headers = {
                'Authorization': 'TU_PEXELS_API_KEY'  # Reemplaza con tu API key de Pexels
            }
            params = {
                'query': palabra,
                'per_page': num_imagenes
            }
            
            response = requests.get(url, headers=headers, params=params)
        else:
            response = requests.get(url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            
            # Descargar imágenes
            for i, photo in enumerate(data.get('photos', [])):
                try:
                    # Obtener URL de la imagen
                    if 'src' in photo:
                        image_url = photo['src']['medium']  # Unsplash
                    else:
                        image_url = photo['src']['medium']  # Pexels
                    
                    # Descargar imagen
                    img_response = requests.get(image_url)
                    if img_response.status_code == 200:
                        # Guardar imagen
                        filename = f"{palabra}_{i+1}.jpg"
                        filepath = os.path.join(palabra_folder, filename)
                        
                        with open(filepath, 'wb') as f:
                            f.write(img_response.content)
                        
                        print(f"[OK] Imagen {i+1} descargada: {filename}")
                    else:
                        print(f"[ERROR] Error descargando imagen {i+1}")
                        
                except Exception as e:
                    print(f"[ERROR] Error procesando imagen {i+1}: {e}")
        else:
            print(f"[ERROR] Error en la API: {response.status_code}")
            print("[INFO] Consejo: Usa una API gratuita como Pexels o Unsplash")
            
    except Exception as e:
        print(f"[ERROR] Error buscando imágenes para '{palabra}': {e}")

def descargar_imagenes_google_real(palabra, num_imagenes=20):
    """
    Descarga imágenes reales de Google Images usando Selenium
    """
    print(f"[INFO] Buscando 20 imágenes reales en Google para: '{palabra}'")
    
    # Crear directorio
    download_folder = 'imagenes_descargadas'
    if not os.path.exists(download_folder):
        os.makedirs(download_folder)
    
    palabra_folder = os.path.join(download_folder, palabra.replace(' ', '_'))
    if not os.path.exists(palabra_folder):
        os.makedirs(palabra_folder)
    
    # Configurar Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Ejecutar sin ventana
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    driver = None
    try:
        # Inicializar Chrome con webdriver-manager
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Ir a Google Images
        search_url = f"https://www.google.com/search?q={quote(palabra)}&tbm=isch"
        driver.get(search_url)
        
        # Esperar a que carguen las imágenes
        wait = WebDriverWait(driver, 10)
        
        # Buscar elementos de imagen más específicos (evitar logos)
        image_elements = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "img[data-src]:not([alt*='Google']), img[src]:not([alt*='Google'])"))
        )
        
        print(f"[INFO] Encontradas {len(image_elements)} imágenes")
        
        # Filtrar imágenes que no sean logos de Google
        valid_images = []
        for img in image_elements:
            img_url = img.get_attribute('data-src') or img.get_attribute('src')
            img_alt = img.get_attribute('alt') or ''
            
            # Evitar logos de Google y elementos de navegación
            if (img_url and img_url.startswith('http') and 
                'google.com/images/branding' not in img_url and
                'searchlogo' not in img_url and
                'logo' not in img_alt.lower()):
                valid_images.append(img)
        
        print(f"[INFO] Imágenes válidas (sin logos): {len(valid_images)}")
        
        # Descargar las primeras 20 imágenes válidas
        for i, img_element in enumerate(valid_images[:20]):
            try:
                # Obtener URL de la imagen
                img_url = img_element.get_attribute('data-src') or img_element.get_attribute('src')
                
                if img_url and img_url.startswith('http'):
                    # Descargar imagen
                    response = requests.get(img_url, timeout=10)
                    if response.status_code == 200:
                        filename = f"{palabra}_{i+1}.jpg"
                        filepath = os.path.join(palabra_folder, filename)
                        
                        with open(filepath, 'wb') as f:
                            f.write(response.content)
                        
                        print(f"[OK] Imagen {i+1} descargada: {filename}")
                        print(f"[INFO] URL: {img_url[:50]}...")
                    else:
                        print(f"[ERROR] No se pudo descargar imagen {i+1}")
                else:
                    print(f"[ERROR] URL inválida para imagen {i+1}")
                    
            except Exception as e:
                print(f"[ERROR] Error procesando imagen {i+1}: {e}")
                
    except Exception as e:
        print(f"[ERROR] Error en la búsqueda: {e}")
    finally:
        if driver:
            driver.quit()

def descargar_con_requests_simple(palabra, num_imagenes=2):
    """
    Método alternativo usando requests para descargar imágenes
    """
    print(f"[INFO] Método alternativo: Buscando imágenes para '{palabra}'")
    print("[INFO] Nota: Este método es más básico pero no requiere API keys")
    
    # Crear directorio
    download_folder = 'imagenes_descargadas'
    if not os.path.exists(download_folder):
        os.makedirs(download_folder)
    
    palabra_folder = os.path.join(download_folder, palabra.replace(' ', '_'))
    if not os.path.exists(palabra_folder):
        os.makedirs(palabra_folder)
    
    # URLs de imágenes de ejemplo (puedes reemplazar con URLs reales)
    urls_ejemplo = [
        f"https://picsum.photos/400/300?random=1",
        f"https://picsum.photos/400/300?random=2"
    ]
    
    for i, url in enumerate(urls_ejemplo[:num_imagenes]):
        try:
            response = requests.get(url)
            if response.status_code == 200:
                filename = f"{palabra}_{i+1}.jpg"
                filepath = os.path.join(palabra_folder, filename)
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"[OK] Imagen {i+1} descargada: {filename}")
        except Exception as e:
            print(f"[ERROR] Error descargando imagen {i+1}: {e}")

# Lista de palabras para buscar
palabras = ["ketchup alacena"]

print("[INFO] Iniciando descarga de imágenes...")
print("=" * 50)

# Usar método de Google Images real
for palabra in palabras:
    descargar_imagenes_google_real(palabra, 20)
    print("-" * 30)

print("[OK] Descarga completada!")
print("[INFO] Las imágenes están en la carpeta: imagenes_descargadas/")
