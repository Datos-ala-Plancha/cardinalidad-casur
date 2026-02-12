"""
Src Package - Proyecto CARDINALIDAD
==================================
Paquete principal con visualización, datos y ML.
"""

from .viz import (
    COLORS,
    TufteTemplate,
    LupiAnnotations,
    CairoComparison,
    apply_semantic_style,
)

from .data import DataLoader, DataCleaner

from .reports import ReportStoryteller

from .documentation import DocumentationGenerator

from .config import Config, get_config

__version__ = "1.0.0"
__all__ = [
    "COLORS",
    "TufteTemplate",
    "LupiAnnotations",
    "CairoComparison",
    "apply_semantic_style",
    "DataLoader",
    "DataCleaner",
    "ReportStoryteller",
    "DocumentationGenerator",
    "Config",
    "get_config",
]
