"""
Template Base - Implementación de principios Edward Tufte
=========================================================
Template minimalista con máximo data-ink ratio.
"""

import matplotlib.pyplot as plt
from typing import Optional, List, Dict, Any
from .palette import COLORS, apply_semantic_style


class TufteTemplate:
    def __init__(self, figsize=(10, 6), style="tufte"):
        self.figsize = figsize
        self.style = style

    def create_figure(self, n_rows=1, n_cols=1, **kwargs):
        height_ratio = 0.618 if n_rows == 1 else 1.0
        width = self.figsize[0] * n_cols
        height = self.figsize[1] * height_ratio * n_rows
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(width, height), **kwargs)
        if hasattr(axes, "__iter__"):
            for ax in axes.flat:
                apply_semantic_style(ax, self.style)
        else:
            apply_semantic_style(axes, self.style)
        return fig, axes

    def bar_chart(
        self,
        data: Dict[str, float],
        title: str = "",
        xlabel: str = "",
        ylabel: str = "",
        annotations: Optional[List[Dict]] = None,
        horizontal: bool = True,
        figsize: Optional[tuple] = None,
    ) -> plt.Figure:
        fig, ax = self.create_figure(figsize=figsize or self.figsize)
        labels = list(data.keys())
        values = list(data.values())

        if horizontal:
            y_pos = range(len(labels))
            bars = ax.barh(
                y_pos, values, color=COLORS["primary"], alpha=0.85, height=0.7
            )
            ax.set_yticks(y_pos)
            ax.set_yticklabels(labels, fontsize=9)
            ax.invert_yaxis()
        else:
            x_pos = range(len(labels))
            bars = ax.bar(x_pos, values, color=COLORS["primary"], alpha=0.85, width=0.7)
            ax.set_xticks(x_pos)
            ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=9)

        apply_semantic_style(ax, self.style)

        if xlabel:
            ax.set_xlabel(xlabel, fontsize=10, color=COLORS["annotation"])
        if ylabel:
            ax.set_ylabel(ylabel, fontsize=10, color=COLORS["annotation"])

        if title:
            ax.set_title(
                title, fontsize=13, pad=15, color=COLORS["primary"], fontweight="bold"
            )

        if annotations:
            self._add_annotations(ax, annotations, values, labels)

        self._add_value_labels(ax, horizontal, values, bars)
        plt.tight_layout()
        return fig

    def _add_value_labels(self, ax, horizontal: bool, values: List, bars):
        max_val = max(values)
        for i, (val, bar) in enumerate(zip(values, bars)):
            if horizontal:
                ax.text(
                    val + max_val * 0.02,
                    bar.get_y() + bar.get_height() / 2,
                    f"{val}",
                    va="center",
                    fontsize=8,
                    color=COLORS["annotation"],
                )
            else:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    val + max_val * 0.02,
                    f"{val}",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                    color=COLORS["annotation"],
                )

    def _add_annotations(self, ax, annotations: List[Dict], values: List, labels: List):
        for ann in annotations:
            x = ann.get("x", 0)
            y = ann.get("y", 0)
            text = ann.get("text", "")
            color = (
                COLORS["danger"] if ann.get("type") == "alert" else COLORS["annotation"]
            )
            if ann.get("type") == "success":
                color = COLORS["success"]
            ax.annotate(
                text,
                xy=(x, y),
                xytext=(x + 0.1, y + 0.1),
                fontsize=9,
                color=color,
                bbox=dict(
                    boxstyle="round,pad=0.3",
                    facecolor="white",
                    alpha=0.9,
                    edgecolor=COLORS["muted"],
                ),
                arrowprops=dict(arrowstyle="->", color=color, lw=0.8)
                if ann.get("arrow", True)
                else None,
            )

    def small_multiples(
        self,
        data: Dict[str, Dict],
        subplot_titles: List[str],
        plot_type: str = "bar",
        **kwargs,
    ) -> plt.Figure:
        n = len(subplot_titles)
        n_cols = min(n, 3)
        n_rows = (n + n_cols - 1) // n_cols
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(12, 4 * n_rows))
        axes_flat = axes.flat if hasattr(axes, "__iter__") else [axes]

        for idx, ax in enumerate(axes_flat):
            if idx < len(subplot_titles):
                sub_data = data.get(subplot_titles[idx], {})
                if plot_type == "bar":
                    ax.bar(
                        sub_data.keys(),
                        sub_data.values(),
                        color=COLORS["primary"],
                        alpha=0.85,
                    )
                elif plot_type == "line":
                    ax.plot(
                        sub_data.keys(),
                        sub_data.values(),
                        color=COLORS["primary"],
                        marker="o",
                        markersize=4,
                    )
                apply_semantic_style(ax, self.style)
                ax.set_title(subplot_titles[idx], fontsize=10, pad=10)

        for idx in range(n, len(axes_flat)):
            axes_flat[idx].set_visible(False)

        plt.tight_layout()
        return fig


__all__ = ["TufteTemplate"]
