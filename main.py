#!/usr/bin/env python3
"""
Integración del proyecto de Radiología con Notion.
Dra. Susana Aguirre — Radiología e Imagen Diagnóstica

Uso:
    python main.py listar
    python main.py listar --modalidad "TC"
    python main.py buscar "intususcepcion"
    python main.py agregar
"""
import argparse
import os
from datetime import date
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table

from radiology_notion import RadiologyNotionClient, CasoRadiologia

load_dotenv()
console = Console()


def cmd_listar(client: RadiologyNotionClient, modalidad: str | None = None) -> None:
    casos = client.listar_casos(modalidad=modalidad)
    if not casos:
        console.print("[yellow]No se encontraron casos.[/yellow]")
        return

    tabla = Table(title="🏥 Casos de Radiología", show_lines=True)
    tabla.add_column("Caso", style="cyan", no_wrap=False, max_width=40)
    tabla.add_column("Modalidad", style="magenta")
    tabla.add_column("Edad")
    tabla.add_column("Fecha")
    tabla.add_column("Hallazgos", max_width=50)
    tabla.add_column("Red Flags", style="red", max_width=30)

    for c in casos:
        tabla.add_row(
            c.caso,
            c.modalidad,
            str(int(c.edad)) if c.edad is not None else "—",
            c.fecha.strftime("%d/%m/%Y") if c.fecha else "—",
            c.hallazgos[:100] + "…" if c.hallazgos and len(c.hallazgos) > 100 else (c.hallazgos or "—"),
            c.red_flags or "—",
        )

    console.print(tabla)
    console.print(f"\n[green]Total: {len(casos)} caso(s)[/green]")


def cmd_buscar(client: RadiologyNotionClient, termino: str) -> None:
    casos = client.buscar_casos(termino)
    if not casos:
        console.print(f"[yellow]No se encontraron casos con '{termino}'.[/yellow]")
        return

    console.print(f"\n[green]Se encontraron {len(casos)} caso(s) para '{termino}':[/green]\n")
    for c in casos:
        console.print(f"[cyan]• {c.caso}[/cyan]")
        console.print(f"  Modalidad: {c.modalidad} | Edad: {c.edad or '—'}")
        console.print(f"  Hallazgos: {c.hallazgos}")
        if c.diferenciales:
            console.print(f"  Diferenciales: {c.diferenciales}")
        if c.red_flags:
            console.print(f"  [red]Red flags: {c.red_flags}[/red]")
        console.print()


def cmd_agregar(client: RadiologyNotionClient) -> None:
    console.print("\n[bold]📋 Nuevo caso de radiología[/bold]\n")

    caso = console.input("[cyan]Título del caso:[/cyan] ").strip()
    modalidad = console.input("[cyan]Modalidad (TC, RX, RM, US, etc.):[/cyan] ").strip()
    edad_str = console.input("[cyan]Edad del paciente (Enter para omitir):[/cyan] ").strip()
    hallazgos = console.input("[cyan]Hallazgos:[/cyan] ").strip()
    diferenciales = console.input("[cyan]Diferenciales:[/cyan] ").strip()
    red_flags = console.input("[cyan]Red flags (Enter para omitir):[/cyan] ").strip()
    que_buscar = console.input("[cyan]Qué buscar (Enter para omitir):[/cyan] ").strip()
    soporte = console.input("[cyan]Soporte/referencias (Enter para omitir):[/cyan] ").strip()

    nuevo = CasoRadiologia(
        caso=caso,
        modalidad=modalidad,
        hallazgos=hallazgos,
        diferenciales=diferenciales,
        fecha=date.today(),
        edad=float(edad_str) if edad_str else None,
        red_flags=red_flags or None,
        que_buscar=que_buscar or None,
        soporte=soporte or None,
    )

    response = client.agregar_caso(nuevo)
    page_url = response.get("url", "")
    console.print(f"\n[green]✅ Caso agregado exitosamente.[/green]")
    if page_url:
        console.print(f"[blue]🔗 {page_url}[/blue]")


def main() -> None:
    parser = argparse.ArgumentParser(description="Integración Radiología ↔ Notion")
    subparsers = parser.add_subparsers(dest="comando")

    p_listar = subparsers.add_parser("listar", help="Listar casos")
    p_listar.add_argument("--modalidad", help="Filtrar por modalidad (TC, RM, etc.)")

    p_buscar = subparsers.add_parser("buscar", help="Buscar casos por término")
    p_buscar.add_argument("termino", help="Término de búsqueda")

    subparsers.add_parser("agregar", help="Agregar un nuevo caso")

    args = parser.parse_args()

    if not args.comando:
        parser.print_help()
        return

    client = RadiologyNotionClient()

    if args.comando == "listar":
        cmd_listar(client, modalidad=getattr(args, "modalidad", None))
    elif args.comando == "buscar":
        cmd_buscar(client, args.termino)
    elif args.comando == "agregar":
        cmd_agregar(client)


if __name__ == "__main__":
    main()
