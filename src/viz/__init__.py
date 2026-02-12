"""
Visualizaciones - Proyecto CARDINALIDAD
=======================================
Sistema de templates para visualización de datos.
Principios: Edward Tufte, Georgia Lupi, Alberto Cairo
"""

from .palette import COLORS, apply_semantic_style, get_primary_color
from .base import TufteTemplate
from .annotations import LupiAnnotations
from .comparisons import CairoComparison

__all__ = [
    "COLORS",
    "apply_semantic_style",
    "get_primary_color",
    "TufteTemplate",
    "LupiAnnotations",
    "CairoComparison",
]
