import requests
import json


class OpenRouterClient:
    """Cliente para OpenRouter que simula la interfaz de Google Gemini"""
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        
    def generate_content(self, prompt, model="x-ai/grok-4.1-fast:free"):
        """
        Genera contenido usando OpenRouter con Grok 4.1 Fast
        Simula la interfaz de Google Gemini para compatibilidad
        """
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5001",
            "X-Title": "EMPROSERVIS Credit Extractor"
        }
        
        data = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 8000  # Máximo para respuestas grandes
        }
        
        try:
            response = requests.post(
                self.base_url, 
                headers=headers, 
                json=data, 
                timeout=180  # 3 minutos timeout
            )
            response.raise_for_status()
            result = response.json()
            
            # Crear objeto similar a la respuesta de Gemini
            class Response:
                def __init__(self, text):
                    self.text = text
            
            content = result['choices'][0]['message']['content']
            return Response(content)
            
        except requests.exceptions.Timeout:
            raise Exception("Timeout: La solicitud tardó demasiado. Intenta con menos archivos.")
        except requests.exceptions.RequestException as e:
            error_msg = str(e)
            if hasattr(e, 'response') and e.response is not None:
                try:
                    error_detail = e.response.json()
                    error_msg = error_detail.get('error', {}).get('message', error_msg)
                except:
                    pass
            raise Exception(f"Error en OpenRouter API: {error_msg}")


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
        'x-ai/grok-4.1-fast:free',
        'google/gemini-2.0-flash-exp:free',
        'google/gemini-flash-1.5:free',
        'meta-llama/llama-3.1-8b-instruct:free',
    ]
