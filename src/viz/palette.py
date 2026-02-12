"""
Paleta Semántica Funcional - Proyecto CARDINALIDAD
==================================================
Cada color tiene un significado semántico consistente en todo el proyecto.
Principios de: Edward Tufte (minimalismo), Georgia Lupi (humanización), Alberto Cairo (honestidad).
"""

import matplotlib.pyplot as plt
import numpy as np

COLORS = {
    "primary": "#2c3e50",
    "primary_light": "#5dade2",
    "primary_faint": "#85c1e9",
    "danger": "#e74c3c",
    "danger_light": "#f1948a",
    "success": "#27ae60",
    "success_light": "#52be80",
    "context": "#7f8c8d",
    "annotation": "#34495e",
    "muted": "#95a5a6",
}


def get_primary_color(alpha=1.0):
    if alpha == 1.0:
        return COLORS["primary"]
    return (*plt.matplotlib.colors.hex2color(COLORS["primary"]), alpha)


def apply_semantic_style(ax, style="tufte"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(COLORS["context"])
    ax.spines["bottom"].set_color(COLORS["context"])
    ax.spines["linewidth"] = 0.5
    ax.tick_params(colors=COLORS["annotation"])
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_color(COLORS["annotation"])
        label.set_fontsize(9)
    if style == "cairo":
        ax.grid(True, axis="y", linestyle="--", alpha=0.3, color=COLORS["context"])
        ax.set_axisbelow(True)


__all__ = ["COLORS", "apply_semantic_style", "get_primary_color"]
