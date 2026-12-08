"""CLI: python main.py "pregunta de investigacion" [--competidores archivo]"""
import argparse
import asyncio
import os
import sys

from dotenv import load_dotenv  # pip install python-dotenv
from agents import Runner  # SDK de OpenAI Agents

from equipo import build_team
from tools import fetch_page, web_search


async def correr(pregunta: str, competidores: list[str]) -> str:
    contexto = ""
    if competidores:
        contexto = "Competidores a vigilar: " + ", ".join(competidores)
    orquestador = build_team([web_search, fetch_page])
    resultado = await Runner.run(orquestador, f"{contexto}\n\n{pregunta}".strip())
    return resultado.final_output


def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Agente de monitoreo de competidores")
    parser.add_argument("pregunta", help="Que investigar esta semana")
    parser.add_argument(
        "--competidores", default="competidores.txt",
        help="Archivo con un dominio o nombre por linea",
    )
    args = parser.parse_args()
    if not os.getenv("OPENAI_API_KEY"):
        sys.exit("Falta OPENAI_API_KEY (copia .env.example a .env)")
    lista = []
    if os.path.exists(args.competidores):
        lista = [l.strip() for l in open(args.competidores) if l.strip()]
    informe = asyncio.run(correr(args.pregunta, lista))
    with open("informe.md", "w", encoding="utf-8") as f:
        f.write(informe)
    print("Listo: informe.md")


if __name__ == "__main__":
    main()
