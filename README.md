# Competitor Watch

Agente de investigacion con subagentes, semana 1 del portafolio de IA de Carlos Esteban Gordon.

Dado un set de competidores e-commerce (por defecto tiendas de calzado deportivo en
Ecuador), el agente levanta precios, lanzamientos y cambios de la semana, los cruza y
redacta un informe ejecutivo en Markdown con fuentes numeradas. Costo objetivo por
corrida: menos de USD 0.50.

## Arquitectura

Patron orquestador-trabajadores con el [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
(referencia: [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents), Anthropic):

```
Orquestador
 ├── Buscador      -> web_search, fetch_page   (reunir hechos con URL)
 ├── Sintetizador  -> deduplicar, agrupar por tema, marcar contradicciones
 └── Redactor      -> informe.md final con fuentes numeradas
```

Cada subagente es un `Agent` del SDK y el orquestador delega via handoffs:
ve `equipo.py` para los prompts de cada rol y `tools.py` para las herramientas.

## Uso

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt python-dotenv
cp .env.example .env   # pon tu OPENAI_API_KEY
python main.py "que cambios de precio y lanzamientos hubo esta semana en mis competidores"
```

- `--competidores archivo.txt` cambia el set de competidores (uno por linea).
- La corrida escribe `informe.md`. Ve un resultado de ejemplo en [informe.md](informe.md).

## Demo

Video de 1-2 min: (enlace cuando este listo).

## Siguiente paso

Semana 2: exponer estas herramientas como servidor MCP (FastMCP) para usarlas
desde Claude Desktop u otro cliente MCP.
