import requests
import json
import time


class OpenRouterClient:
    """Cliente para OpenRouter que simula la interfaz de Google Gemini"""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        
    def generate_content(self, prompt, model="google/gemini-2.0-flash-exp:free", retry=3):
        """
        Genera contenido usando OpenRouter con reintentos
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5001",
            "X-Title": "EMPROSERVIS Credit Extractor"
        }
        
        # Truncar prompt si es muy largo
        max_prompt_length = 25000  # Límite de seguridad
        if len(prompt) > max_prompt_length:
            print(f"⚠ Prompt muy largo ({len(prompt)} chars), truncando a {max_prompt_length}")
            prompt = prompt[:max_prompt_length] + "\n\n[Texto truncado por límite de tamaño]"
        
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 4000,  # Reducido para evitar límites
            "temperature": 0.7
        }
        
        for intento in range(retry):
            try:
                print(f"  Enviando request a OpenRouter (intento {intento + 1}/{retry})...")
                print(f"  Tamaño del prompt: {len(prompt)} caracteres")
                
                response = requests.post(
                    self.base_url, 
                    headers=headers, 
                    json=data, 
                    timeout=180
                )
                
                # Imprimir detalles de error si falla
                if response.status_code != 200:
                    print(f"  ✗ Error HTTP {response.status_code}")
                    print(f"  Response: {response.text[:500]}")
                    
                    # Si es error de rate limit, esperar más
                    if response.status_code == 429:
                        wait_time = (intento + 1) * 10
                        print(f"  Rate limit alcanzado. Esperando {wait_time}s...")
                        time.sleep(wait_time)
                        continue
                    
                    # Si es error del proveedor, reintentar
                    if "provider" in response.text.lower():
                        wait_time = (intento + 1) * 5
                        print(f"  Error del proveedor. Esperando {wait_time}s...")
                        time.sleep(wait_time)
                        continue
                
                response.raise_for_status()
                result = response.json()
                
                # Verificar que tiene contenido
                if 'choices' not in result or len(result['choices']) == 0:
                    raise Exception(f"Respuesta sin contenido: {result}")
                
                # Crear objeto similar a la respuesta de Gemini
                class Response:
                    def __init__(self, text):
                        self.text = text
                
                content = result['choices'][0]['message']['content']
                print(f"  ✓ Respuesta recibida: {len(content)} caracteres")
                return Response(content)
                
            except requests.exceptions.Timeout:
                print(f"  ✗ Timeout en intento {intento + 1}")
                if intento < retry - 1:
                    time.sleep(5)
                    continue
                raise Exception("Timeout: La solicitud tardó demasiado. Intenta con menos archivos.")
                
            except requests.exceptions.RequestException as e:
                error_msg = str(e)
                if hasattr(e, 'response') and e.response is not None:
                    try:
                        error_detail = e.response.json()
                        error_msg = error_detail.get('error', {}).get('message', error_msg)
                        print(f"  ✗ Error detallado: {error_msg}")
                    except:
                        print(f"  ✗ Error: {e.response.text[:200]}")
                
                if intento < retry - 1:
                    wait_time = (intento + 1) * 5
                    print(f"  Reintentando en {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                    
                raise Exception(f"Error en OpenRouter API después de {retry} intentos: {error_msg}")
        
        raise Exception(f"Error en OpenRouter: Máximo de reintentos alcanzado")


class OpenRouterModel:
    """Simula GenerativeModel de Gemini para compatibilidad total"""
    
    def __init__(self, model_name, api_key):
        self.model_name = model_name
        self.client = OpenRouterClient(api_key)
    
    def generate_content(self, content):
        """Wrapper para mantener compatibilidad con código existente"""
        return self.client.generate_content(content, model=self.model_name)


def list_available_models():
    """Lista los modelos gratuitos disponibles en OpenRouter"""
    return [
        'google/gemini-2.0-flash-exp:free',
        'google/gemini-flash-1.5:free',
        'meta-llama/llama-3.1-8b-instruct:free',
    ]