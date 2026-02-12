"""
Tests para principios de Alberto Cairo - Comparaciones Honestas
==============================================================
"""

import pytest
from src.viz.comparisons import CairoComparison


class TestCairoComparison:
    def test_benchmarks_defined(self):
        benchmarks = CairoComparison.SECTOR_BENCHMARKS
        assert "avg_categories_per_process" in benchmarks
        assert "min_assets_per_category" in benchmarks
        assert 0 < benchmarks["max_fragmentation"] <= 1

    def test_before_after_comparison_structure(self):
        data_before = {"antes": 73}
        data_after = {"después": 61}

        fig = CairoComparison.create_before_after(
            data_before, data_after, metric_name="Categorías"
        )

        assert fig is not None
        import matplotlib.pyplot as plt

        plt.close(fig)

    def test_benchmark_line_added(self):
        data_before = {"antes": 73}
        data_after = {"después": 61}

        fig = CairoComparison.create_before_after(
            data_before, data_after, metric_name="Categorías", benchmark=60
        )

        assert fig is not None
        import matplotlib.pyplot as plt

        plt.close(fig)


__all__ = ["TestCairoComparison"]
