#!/usr/bin/env python
"""
Entry Point - Proyecto CARDINALIDAD
=================================
Punto de entrada unificado para el pipeline.
Uso: python run.py [--phase PHASE]
"""

import argparse
import sys
from pathlib import Path

# Añadir src al path
sys.path.insert(0, str(Path(__file__).parent))

from src import get_config, CardinalidadPipeline


def main():
    parser = argparse.ArgumentParser(description="CARDINALIDAD Pipeline")
    parser.add_argument("--phase", type=str, help="Fase específica a ejecutar")
    parser.add_argument("--config", type=str, help="Ruta a config.yaml")
    args = parser.parse_args()

    phases = [args.phase.upper()] if args.phase else None

    pipeline = CardinalidadPipeline(config_path=args.config)
    pipeline.run(phases=phases)


if __name__ == "__main__":
    main()
