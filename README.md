# 🤖 Prototipo Modelo BETO - Detector de Burnout

Sistema de análisis de sentimientos basado en **BETO** (Bert Español de Tecnología) para detectar signos tempranos de burnout (síndrome del trabajador quemado) en colaboradores de PYMEs.

## 📋 Descripción

Este proyecto implementa un motor de IA que analiza el feedback de empleados para identificar:

- **Engagement y compromiso** (sentimientos positivos)
- **Fatiga emocional e insatisfacción** (sentimientos negativos)
- **Despersonalización y cinismo** (neutralidad sospechosa - alerta temprana)

El modelo utiliza el **Inventario de Burnout de Maslach (MBI-GS)** como framework conceptual para interpretar los resultados del análisis de sentimientos.

## ✨ Características Principales

- 🎯 **Análisis de Sentimientos en Español**: Utiliza el modelo BETO pre-entrenado
- 🚨 **Alerta Temprana de Cinismo**: Detecta neutralidad sospechosa (textos cortos y desapegados)
- 📊 **Salida en Formato JSONB**: Compatible con PostgreSQL para persistencia de datos
- 🔐 **Autenticación Segura**: Integración con Hugging Face Hub mediante token
- 💬 **Interfaz Interactiva**: CLI para testing y demostración

## 🛠️ Requisitos Previos

- **Python 3.8+**
- **pip** (gestor de paquetes de Python)
- Token de Hugging Face Hub (obtén uno en https://huggingface.co/settings/tokens)

## 📦 Instalación

1. **Clona o descarga el repositorio**:

```bash
cd prototipo-modelo-beto
```

2. **Crea un ambiente virtual**:

```bash
python -m venv env_burnout
```

3. **Activa el ambiente virtual**:

   **En Windows:**

   ```bash
   env_burnout\Scripts\activate
   ```

   **En macOS/Linux:**

   ```bash
   source env_burnout/bin/activate
   ```

4. **Instala las dependencias**:

```bash
pip install transformers python-dotenv torch
```

5. **Configura las variables de entorno**:
   - Copia o edita el archivo `.env` en la raíz del proyecto
   - Añade tu token de Hugging Face Hub:
   ```
   HF_TOKEN=tu_token_aqui
   HF_HUB_DISABLE_SYMLINKS_WARNING=1
   ```

## 🚀 Uso

### Modo Interactivo

Ejecuta el script principal:

```bash
python src/motor_ia_beto.py
```

**Ejemplo de uso:**

```
--- Iniciando Componente de IA (BETO) ---
Estado del Token: OK

PROTOTIPO PARA PYMES DE ASUNCIÓN 2026 - (Ingrese 'salir' o 'exit' para terminar)

Empleado (feedback) > Me siento muy motivado con el nuevo proyecto, es una gran oportunidad

[SALIDA DE IA - FORMATO JSONB]
{
    "sentimiento": "POS",
    "confianza": "0.9987",
    "alerta_temprana": false
}

[EXPLICACIÓN]
POSITIVO: Indica compromiso (Engagement) y entusiasmo. El colaborador se identifica con los objetivos de la empresa y muestra energía positiva
```

### Interpretación de Resultados

#### Sentimientos Detectados:

| Etiqueta | Significado          | Indicador MBI-GS                 |
| -------- | -------------------- | -------------------------------- |
| **POS**  | Sentimiento Positivo | Engagement y Energía             |
| **NEG**  | Sentimiento Negativo | Agotamiento Emocional            |
| **NEU**  | Sentimiento Neutral  | Despersonalización (si es corto) |

#### Alerta Temprana de Cinismo:

Se activa cuando:

- El sentimiento es **NEUTRAL**
- El texto tiene **menos de 35 caracteres**
- Patrón típico: "Ok", "Está bien", "Nada especial"

**Interpretación**: Indica posible despersonalización o cumplimiento mecánico sin compromiso emocional.

## 📁 Estructura del Proyecto

```
prototipo-modelo-beto/
├── src/
│   └── motor_ia_beto.py          # Motor principal de IA
├── env_burnout/                  # Ambiente virtual de Python
├── .env                          # Variables de entorno (no commitear)
├── .gitignore                    # Archivos a ignorar en Git
└── README.md                     # Este archivo
```

## 🔧 Estructura de Datos - Output JSONB

```json
{
  "texto_entrada": "Feedback del empleado",
  "analisis_ia": {
    "sentimiento": "POS|NEG|NEU",
    "confianza": "0.0000 - 1.0000",
    "alerta_temprana": true/false
  },
  "explicacion": "Interpretación detallada del resultado"
}
```

## 🔐 Seguridad

- **Nunca** comitees el archivo `.env` con tokens reales
- El token está incluido en `.gitignore`
- Mantén tu token de Hugging Face privado
- Para producción, usa gestión de secretos (ej: AWS Secrets Manager, HashiCorp Vault)

## 📚 Modelo Utilizado

- **Modelo**: `finiteautomata/beto-sentiment-analysis`
- **Base**: BERTO (Bert Español)
- **Tarea**: Análisis de Sentimientos
- **Fuente**: Hugging Face Hub

## 🎯 Casos de Uso

1. **Encuestas de Clima Laboral**: Analizar feedback automático
2. **Detección Temprana de Burnout**: Identificar empleados en riesgo
3. **Métricas de Engagement**: Monitorear satisfacción del personal
4. **Auditorías de Bienestar**: Recopilar datos para políticas RH

## 📊 Framework MBI-GS

Este proyecto se basa en el **Inventario de Burnout de Maslach - General Survey (MBI-GS)**, que mide:

- **Agotamiento**: Fatiga emocional y física
- **Cinismo**: Despersonalización y desapego
- **Eficacia Profesional**: Sentido de logro y competencia

## 📝 Licencia

Este proyecto está bajo licencia MIT. Ver `LICENSE` para más detalles.

---
