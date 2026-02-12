"""
Comparaciones Honestas - Implementación de principios Alberto Cairo
==================================================================
Contextualizar datos con benchmarks y comparaciones significativas.
"""

from typing import Optional, List, Dict, Tuple
import matplotlib.pyplot as plt
import numpy as np
from .palette import COLORS, apply_semantic_style


class CairoComparison:
    SECTOR_BENCHMARKS = {
        "avg_categories_per_process": 5,
        "min_assets_per_category": 10,
        "max_concentration_top_20": 0.60,
        "max_fragmentation": 0.30,
    }

    @classmethod
    def create_before_after(
        cls,
        data_before: Dict[str, float],
        data_after: Dict[str, float],
        metric_name: str,
        title_before: str = "Antes",
        title_after: str = "Después",
        benchmark: Optional[float] = None,
        figsize: Tuple = (14, 5),
    ) -> plt.Figure:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)

        cls._plot_comparison(
            ax1, data_before, title_before, color=COLORS["danger_light"], is_before=True
        )
        cls._plot_comparison(
            ax2, data_after, title_after, color=COLORS["success"], is_before=False
        )

        if benchmark:
            ax2.axhline(
                y=benchmark,
                color=COLORS["context"],
                linestyle="--",
                linewidth=1.5,
                alpha=0.7,
            )
            ax2.annotate(
                f"Best practice: {benchmark}",
                xy=(0.02, benchmark),
                xycoords="axes fraction",
                fontsize=9,
                color=COLORS["context"],
                style="italic",
            )

        for ax in [ax1, ax2]:
            apply_semantic_style(ax, "cairo")
            ax.set_ylabel(metric_name, fontsize=10, color=COLORS["annotation"])

        plt.tight_layout()
        return fig

    @classmethod
    def _plot_comparison(
        cls,
        ax: plt.Axes,
        data: Dict[str, float],
        title: str,
        color: str,
        is_before: bool,
    ):
        labels = list(data.keys())
        values = list(data.values())
        x_pos = np.arange(len(labels))
        bars = ax.bar(x_pos, values, color=color, alpha=0.85, width=0.6)

        ax.set_xticks(x_pos)
        ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=9)
        ax.set_title(
            title,
            fontsize=12,
            pad=10,
            color=COLORS["primary"] if not is_before else COLORS["annotation"],
        )

        if is_before:
            ax.text(
                0.98,
                0.95,
                "Estado inicial",
                transform=ax.transAxes,
                fontsize=9,
                color=COLORS["context"],
                style="italic",
                ha="right",
                va="top",
            )

    @classmethod
    def create_metric_card(
        cls,
        title: str,
        value: str,
        subtitle: str = "",
        status: str = "neutral",
        figsize: Tuple = (3, 2),
    ) -> plt.Figure:
        fig, ax = plt.subplots(figsize=figsize)
        ax.axis("off")

        status_colors = {
            "good": COLORS["success"],
            "warning": COLORS["danger_light"],
            "bad": COLORS["danger"],
            "neutral": COLORS["primary"],
        }
        color = status_colors.get(status, COLORS["primary"])

        ax.text(
            0.5,
            0.7,
            value,
            fontsize=28,
            fontweight="bold",
            ha="center",
            va="center",
            color=color,
            transform=ax.transAxes,
        )
        ax.text(
            0.5,
            0.35,
            title,
            fontsize=11,
            fontweight="bold",
            ha="center",
            va="center",
            color=COLORS["annotation"],
            transform=ax.transAxes,
        )

        if subtitle:
            ax.text(
                0.5,
                0.15,
                subtitle,
                fontsize=8,
                ha="center",
                va="center",
                color=COLORS["muted"],
                transform=ax.transAxes,
                style="italic",
            )

        return fig


__all__ = ["CairoComparison"]
