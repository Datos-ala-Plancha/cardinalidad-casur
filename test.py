#!/usr/bin/env python
"""
Test Runner - Proyecto CARDINALIDAD
=================================
Ejecuta los tests del proyecto.
"""

import subprocess
import sys


def run_tests():
    """Ejecutar tests con pytest"""
    result = subprocess.run(
        ["python", "-m", "pytest", "tests/", "-v", "--tb=short"],
        cwd=__import__("pathlib").Path(__file__).parent,
    )
    return result.returncode


if __name__ == "__main__":
    sys.exit(run_tests())
