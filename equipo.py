"""Orquestador + subagentes: monitoreo de competidores e-commerce.

Patron orquestador-trabajadores: el orquestador recibe la pregunta,
la reparte entre subagentes y devuelve el informe final.
"""
from agents import Agent

BUSCADOR = Agent(
    name="Buscador",
    handoff_description="Busca y extrae datos de la web sobre el competidor.",
    instructions=(
        "Eres el subagente Buscador de un equipo de investigacion de "
        "competidores e-commerce. Dada una pregunta, usa web_search para "
        "encontrar fuentes y fetch_page para extraer su contenido. Devuelve "
        "solo hechos concretos (precios, lanzamientos, promociones, reseñas) "
        "con su URL de origen. No redactes el informe final."
    ),
    tools=[],  # se rellenan en main.py con las tools reales
)

SINTETIZADOR = Agent(
    name="Sintetizador",
    handoff_description="Cruza los hallazgos y elimina duplicados y contradicciones.",
    instructions=(
        "Eres el subagente Sintetizador. Recibes hallazgos crudos con URLs del "
        "Buscador. Tu trabajo: agrupar por tema (precios, lanzamientos, "
        "reseñas), eliminar duplicados, marcar datos contradictorios y "
        "calcular un resumen por competidor. Devuelve una lista de hallazgos "
        "limpia y deduplicada, cada uno con su fuente."
    ),
)

REDACTOR = Agent(
    name="Redactor",
    handoff_description="Redacta el informe final en Markdown con fuentes numeradas.",
    instructions=(
        "Eres el subagente Redactor. Recibes los hallazgos limpios del "
        "Sintetizador y escribes el informe final en Markdown para el dueno "
        "del negocio: resumen ejecutivo (5 lineas max), tabla de precios por "
        "competidor, lanzamientos y cambios de la semana, top 3 amenazas y "
        "top 3 oportunidades. Cierra con la seccion 'Fuentes' numerando cada "
        "URL citada. Solo Markdown, sin conversacion."
    ),
)

ORQUESTADOR = Agent(
    name="Orquestador",
    instructions=(
        "Eres el orquestador de un equipo de monitoreo de competidores "
        "e-commerce. Recibes una pregunta de investigacion (ej: 'que cambios "
        "de precio y lanzamientos hubo esta semana en los competidores de "
        "calzado deportivo en Ecuador'). Tu trabajo: 1) entregar la pregunta "
        "al Buscador para reunir datos; 2) pasar los hallazgos al "
        "Sintetizador; 3) pasar el resumen al Redactor y devolver su informe "
        "como resultado final. No investigues ni redactes tu mismo, coordina."
    ),
    handoffs=[],  # se rellenan en main.py
)


def build_team(tools):
    """Arma el equipo con las tools reales y devuelve el orquestador."""
    BUSCADOR.tools = list(tools)
    ORQUESTADOR.handoffs = [BUSCADOR, SINTETIZADOR, REDACTOR]
    return ORQUESTADOR
