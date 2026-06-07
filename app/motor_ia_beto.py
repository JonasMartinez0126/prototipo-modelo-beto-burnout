import os
import json
from dotenv import load_dotenv
from transformers import pipeline

# 1. Cargar variables de entorno desde el archivo .env
load_dotenv()

# Recuperar el token y configurar el entorno de Windows
token_hf = os.getenv("HF_TOKEN")

print("--- Iniciando Componente de IA (BETO) ---")
print("Estado del Token: OK" if token_hf else "Aviso: Token no detectado en .env")

# 2. Configuración del modelo con autenticación
model_path = "finiteautomata/beto-sentiment-analysis"

# Cargamos el pipeline pasando el token para habilitar descargas rápidas
beto_analyzer = pipeline(
    "sentiment-analysis", 
    model=model_path, 
    tokenizer=model_path,
    use_auth_token=token_hf
)

def interpretar_resultado(label, alerta_temprana):
    """
    Traduce las etiquetas técnicas de BETO a conceptos MBI-GS.
    """
    diccionario = {
        "POS": "POSITIVO: Indica compromiso (Engagement) y entusiasmo. El colaborador se identifica con los objetivos de la empresa y muestra energía positiva",
        "NEG": "NEGATIVO: Indica agotamiento o insatisfacción explícita. Es un marcador directo de fatiga emocional y posible desmotivación.",
        "NEU": "NEUTRAL: Tono informativo y seco. No hay carga emocional evidente."
    }
    
    explicacion = diccionario.get(label, "Etiqueta desconocida")
    
    if alerta_temprana:
        explicacion += ("\n>>> ALERTA DE CINISMO DETECTADA: El mensaje es corto y neutral. "
                        "Este patrón de 'Neutralidad como Alerta' sugiere despersonalización: "
                        "el colaborador cumple mecánicamente pero con desapego emocional")
    
    return explicacion

def test_sentimiento(texto):
    """
    Procesa el texto mediante BETO para extraer la carga emocional.
    Implementa la lógica de 'Neutralidad como Alerta'.
    """
    # El pipeline devuelve una lista: [{'label': '...', 'score': ...}]
    prediccion = beto_analyzer(texto)
    
    resultado = prediccion[0] 
    
    # Extraemos los valores del diccionario
    label_ia = resultado['label']
    score_ia = resultado['score']
    
    # Lógica de 'Neutralidad como Alerta'
    # Se dispara si es NEUTRAL y el texto es corto (posible cinismo)
    alerta_temprana = (label_ia == "NEU" and len(texto) < 35)
    
    # Formateo de salida para persistencia en PostgreSQL (JSONB)
    return {
        "texto_entrada": texto,
        "analisis_ia": {
            "sentimiento": label_ia,
            "confianza": f"{score_ia:.4f}",
            "alerta_temprana": alerta_temprana
        },
        "explicacion": interpretar_resultado(label_ia, alerta_temprana)
    }

if __name__ == "__main__":
    print("\nPROTOTIPO PARA PYMES DE ASUNCIÓN 2026 - (Ingrese 'salir' o 'exit' para terminar)")
    while True:
        user_input = input("\nEmpleado (feedback) > ")
        if user_input.lower() in ['salir', 'exit']: break
            
        diagnostico = test_sentimiento(user_input)
        print("\n[SALIDA DE IA - FORMATO JSONB]")
        print(json.dumps(diagnostico["analisis_ia"], indent=4, ensure_ascii=False))

        # Salida explicacion
        print("\n[EXPLICACIÓN]")
        print(diagnostico["explicacion"])