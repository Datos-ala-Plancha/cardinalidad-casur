"""
Tests para principios de Georgia Lupi - Annotations Humanas
==========================================================
"""

import pytest
from src.viz.annotations import LupiAnnotations


class TestHumanAnnotations:
    def test_annotation_templates_defined(self):
        required = ["fragmentation", "duplication", "concentration", "risk"]
        for template in required:
            assert template in LupiAnnotations.HUMAN_ANNOTATION_TEMPLATES

    def test_fragmentation_template_interpolation(self):
        template = LupiAnnotations.HUMAN_ANNOTATION_TEMPLATES["fragmentation"]
        data = {"pct": 52, "threshold": 1, "description": "más de la mitad"}
        annotation = template["template"].format(**data)

        assert "52%" in annotation
        assert "más de la mitad" in annotation

    def test_risk_template_has_alert_indicator(self):
        template = LupiAnnotations.HUMAN_ANNOTATION_TEMPLATES["risk"]
        data = {"count": 23, "description": "riesgo de pérdida"}
        annotation = template["template"].format(**data)

        assert "⚠️" in annotation


__all__ = ["TestHumanAnnotations"]
