import PyPDF2
from io import BytesIO


def extraer_texto_pdf(archivo_pdf):
    try:
        pdf_reader = PyPDF2.PdfReader(BytesIO(archivo_pdf.read()))
        texto_completo = ""

        for numero_pagina, pagina in enumerate(pdf_reader.pages, 1):
            texto_pagina = pagina.extract_text()
            if texto_pagina.strip():
                texto_completo += f"\n--- PÁGINA {numero_pagina} ---\n"
                texto_completo += texto_pagina + "\n"

        texto_completo = texto_completo.strip()

        if not texto_completo:
            return "Error: El PDF parece estar vacío o contener solo imágenes."

        return texto_completo

    except Exception as e:
        return f"Error al procesar el archivo PDF: {str(e)}"


def extraer_texto_archivo(archivo):
    try:
        nombre = archivo.name.lower()

        if nombre.endswith(".pdf"):
            return extraer_texto_pdf(archivo)

        if nombre.endswith((".txt", ".md", ".markdown", ".text")):
            bytes_data = archivo.read()
            for encoding in ("utf-8", "utf-8-sig", "latin-1"):
                try:
                    return bytes_data.decode(encoding).strip()
                except UnicodeDecodeError:
                    continue
            return bytes_data.decode("utf-8", errors="ignore").strip()

        return f"Error: Formato de archivo no soportado ({archivo.name}). Use .txt, .md o .pdf."

    except Exception as e:
        return f"Error al procesar el archivo: {str(e)}"
