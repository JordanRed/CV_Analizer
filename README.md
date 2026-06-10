# Sistema de Evaluación de CVs con IA

Analiza currículums en PDF y evalúa candidatos de manera objetiva usando IA (LangChain + OpenAI). Incluye interfaz web con Streamlit.

## Características

- Extracción de texto desde CVs en PDF
- Entrada de la descripción del puesto mediante texto pegado o archivo (.txt, .md, .pdf)
- Análisis estructurado con OpenAI (`gpt-4o-mini`) y salida tipada con Pydantic
- Métricas de ajuste, fortalezas, áreas de mejora y recomendación final

## Requisitos

- Python 3.11
- Una API key de OpenAI

## Instalación

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Configuración

Copia el archivo de ejemplo y agrega tu API key:

```bash
cp .env.example .env
```

Edita `.env`:

```
OPENAI_API_KEY=sk-tu-clave-aqui
```

## Uso

```bash
streamlit run app.py
```

La app se abrirá en `http://localhost:8501`.

### Flujo

1. Sube el CV del candidato (PDF).
2. Describe el puesto: pega texto directamente o adjunta un archivo (.txt/.md/.pdf).
3. Pulsa **Analizar Candidato**.
4. Revisa el porcentaje de ajuste, habilidades, fortalezas y áreas de mejora.

## Estructura del proyecto

```
cv_analizer/
├── app.py
├── requirements.txt
├── .env.example
├── models/
│   └── cv_model.py        # Modelo Pydantic del análisis
├── prompts/
│   └── cv_prompts.py      # Prompts del sistema y del análisis
├── services/
│   ├── pdf_processor.py   # Extracción de texto PDF/TXT/MD
│   └── cv_evaluator.py    # Cadena LangChain + OpenAI
└── ui/
    └── streamlit_ui.py    # Interfaz Streamlit
```

## Dependencias

- streamlit
- langchain-openai
- python-dotenv
- PyPDF2

## Notas

- Los PDFs deben contener texto seleccionable (no imágenes escaneadas).
- El límite recomendado de la descripción del puesto es 20.000 caracteres.
- El proyecto no guarda los CVs ni los análisis en disco.
