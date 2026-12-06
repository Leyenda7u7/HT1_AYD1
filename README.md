# HT1 - Análisis y Diseño de Sistemas 1

Versión 1.0.1 de una API REST sencilla desarrollada con Python y Flask para consultar el nombre y el álbum favorito.

## Requisitos

- Python 3
- `pip`

## Instalación

Desde la carpeta del proyecto, crea y activa un entorno virtual e instala las dependencias:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

```bash
python app.py
```

La API estará disponible en `http://127.0.0.1:5000`. Consulta `GET /api/favorito` para recibir:

```json
{
  "album_favorito": "Strarboy",
  "nombre": "Brandon Eduardo Pablo Garcia"
}
```

## Archivos

- `app.py`: crea la aplicación Flask versión 1.0.1 y define el endpoint `GET /api/favorito`.
- `requirements.txt`: lista Flask como dependencia para instalar.
- `.gitignore`: excluye entornos virtuales, archivos compilados de Python, temporales, registros y variables locales.
- `README.md`: documenta cómo instalar y ejecutar la API.
