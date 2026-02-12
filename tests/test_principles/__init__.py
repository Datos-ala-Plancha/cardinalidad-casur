"""
Test Principles Package - Proyecto CARDINALIDAD
=============================================
Tests para verificar principios de dataviz.
"""

from .test_data_ink_ratio import TestDataInkRatio, TestSemanticColors
from .test_lupi_annotations import TestHumanAnnotations
from .test_cairo_comparisons import TestCairoComparison

__all__ = [
    "TestDataInkRatio",
    "TestSemanticColors",
    "TestHumanAnnotations",
    "TestCairoComparison",
]
