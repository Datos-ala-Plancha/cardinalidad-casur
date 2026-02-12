"""
Annotations Humanas - Implementación de principios Georgia Lupi
=============================================================
Conectar datos con impacto organizacional real.
"""

from typing import Optional, List, Dict, Tuple
import matplotlib.pyplot as plt
from .palette import COLORS


class LupiAnnotations:
    HUMAN_ANNOTATION_TEMPLATES = {
        "fragmentation": {
            "template": "{pct}% de categorías tienen ≤{threshold} activos. "
            "Esto significa que {description}",
        },
        "duplication": {
            "template": "{count} duplicados encontrados. "
            "La consolidación podría reducir {pct}% la cardinalidad.",
        },
        "concentration": {
            "template": "Las top {n} categorías contienen {pct}% de todos los activos. "
            "El resto está disperso en {count} categorías.",
        },
        "risk": {
            "template": "⚠️ {count} activos en categorías críticas. "
            "Riesgo: {description}",
        },
    }

    @classmethod
    def create_human_annotation(
        cls,
        ax: plt.Axes,
        annotation_type: str,
        data: Dict[str, Any],
        position: Tuple[float, float] = (0.5, 0.95),
    ):
        template_info = cls.HUMAN_ANNOTATION_TEMPLATES.get(annotation_type)
        if not template_info:
            raise ValueError(f"Tipo de annotation desconocido: {annotation_type}")

        text = template_info["template"].format(**data)
        color = COLORS["annotation"]
        if annotation_type == "risk":
            color = COLORS["danger"]
        elif annotation_type == "fragmentation":
            color = COLORS["danger_light"]

        ax.annotate(
            text,
            xy=position,
            xycoords="axes fraction",
            fontsize=10,
            color=color,
            bbox=dict(
                boxstyle="round,pad=0.5",
                facecolor="#fafafa",
                alpha=0.95,
                edgecolor=color,
            ),
            ha="center",
            va="top",
            wrap=True,
        )

    @classmethod
    def create_story_panel(cls, ax: plt.Axes, story_data: List[Dict]):
        ax.axis("off")
        y_position = 0.95
        line_height = 0.12

        for item in story_data:
            icon = item.get("icon", "📊")
            title = item.get("title", "")
            insight = item.get("insight", "")
            metric = item.get("metric", "")

            ax.text(
                0.02,
                y_position,
                f"{icon} {title}",
                fontsize=11,
                fontweight="bold",
                color=COLORS["primary"],
                transform=ax.transAxes,
            )
            y_position -= line_height * 0.7

            ax.text(
                0.05,
                y_position,
                insight,
                fontsize=9,
                color=COLORS["annotation"],
                style="italic",
                transform=ax.transAxes,
            )
            y_position -= line_height * 0.5

            if metric:
                ax.text(
                    0.05,
                    y_position,
                    f"→ {metric}",
                    fontsize=9,
                    color=COLORS["success"],
                    fontweight="bold",
                    transform=ax.transAxes,
                )
            y_position -= line_height * 1.2

        return ax


__all__ = ["LupiAnnotations"]
