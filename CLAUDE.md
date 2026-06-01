# CLAUDE.md

## Proyecto: Integración Radiología ↔ Notion

Herramienta Python para gestionar casos de radiología en Notion.
Autora: Dra. Susana Aguirre — Radiología e Imagen Diagnóstica

## Base de datos Notion

- **Página principal:** 🫁 RADIOLOGIA
- **Base de datos:** 🏥 CASOS INTERESANTES DE RADIOLOGIA
- **ID de base de datos:** `3541d78b-be72-807c-811e-d9709d42b158`

## Configuración

```bash
cp .env.example .env
# Editar .env con tu NOTION_API_KEY
pip install -r requirements.txt
```

## Comandos

```bash
python main.py listar                        # Listar todos los casos
python main.py listar --modalidad "TC"       # Filtrar por modalidad
python main.py buscar "intususcepcion"       # Buscar por término
python main.py agregar                       # Agregar nuevo caso (interactivo)
```

## Estructura

```
radiology_notion/
├── __init__.py
├── client.py    # RadiologyNotionClient — acceso a la API de Notion
└── models.py    # CasoRadiologia — modelo de datos
main.py          # CLI principal
```

## Campos de la base de datos

| Campo         | Tipo   | Descripción                   |
|---------------|--------|-------------------------------|
| Caso          | Título | Nombre o descripción del caso |
| Modalidad     | Texto  | TC, RM, RX, US, etc.          |
| FECHA         | Fecha  | Fecha del caso                |
| edad          | Número | Edad del paciente             |
| hallazgos     | Texto  | Hallazgos radiológicos        |
| diferenciales | Texto  | Diagnósticos diferenciales    |
| red_flags     | Texto  | Signos de alarma              |
| que_buscar    | Texto  | Puntos clave a evaluar        |
| soporte       | Texto  | Referencias y bibliografía    |
