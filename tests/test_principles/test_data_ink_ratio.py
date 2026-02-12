"""
Tests para principios de Edward Tufte - Data Ink Ratio
====================================================
"""

import pytest
import matplotlib.pyplot as plt
from src.viz.base import TufteTemplate
from src.viz.palette import COLORS


class TestDataInkRatio:
    @pytest.fixture
    def sample_data(self):
        return {"A": 45, "B": 32, "C": 28, "D": 22}

    def test_no_chartjunk_borders(self, sample_data):
        template = TufteTemplate()
        fig = template.bar_chart(sample_data)
        ax = fig.axes[0]

        assert not ax.spines["top"].get_visible()
        assert not ax.spines["right"].get_visible()
        assert ax.spines["left"].get_linewidth() <= 0.5
        assert ax.spines["bottom"].get_linewidth() <= 0.5

        plt.close(fig)

    def test_primary_color_usage(self, sample_data):
        template = TufteTemplate()
        fig = template.bar_chart(sample_data)
        ax = fig.axes[0]

        bars = [p for p in ax.patches if hasattr(p, "get_facecolor")]
        if bars:
            bar_color = bars[0].get_facecolor()
            assert bar_color[0] == pytest.approx(0.172, abs=0.01)

        plt.close(fig)


class TestSemanticColors:
    def test_colors_defined(self):
        required = ["primary", "danger", "success", "context", "annotation"]
        for color in required:
            assert color in COLORS

    def test_color_format_hex(self):
        for key, value in COLORS.items():
            assert value.startswith("#")
            assert len(value) == 7


__all__ = ["TestDataInkRatio", "TestSemanticColors"]
