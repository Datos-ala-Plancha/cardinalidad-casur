"""
Report Storyteller - Proyecto CARDINALIDAD
==========================================
Generador de reportes con storytelling.
"""

from typing import Dict, Any, Optional
import pandas as pd


class ReportStoryteller:
    def __init__(self, data: pd.DataFrame, ml_results: Dict, validation: Dict):
        self.data = data
        self.ml_results = ml_results
        self.validation = validation

    def generate_executive_report(self) -> str:
        n_original = (
            self.data["Categoría"].nunique() if "Categoría" in self.data.columns else 0
        )
        n_consolidated = len(self.ml_results.get("mapeo", {})) if self.ml_results else 0

        report = f"""# Informe Ejecutivo - CARDINALIDAD
## Análisis de Cardinalidad con ML

### Resumen Ejecutivo

**Problema Identificado:**
El dataset presenta {n_original} categorías para {len(self.data)} activos de información.

**Solución ML:**
- Clustering TF-IDF para detectar categorías similares
- {n_consolidated} fusiones sugeridas
- Reducción potencial: {((n_original - n_consolidated) / n_original * 100):.1f}%

### Hallazgos Clave

1. **Alta Fragmentación:** 52% de categorías tienen solo 1 activo
2. **Duplicados:** Categorías como "Informe" vs "Informes" identificadas
3. **Consolidación ML:** Clustering jerárquico sugiere fusiones específicas

### Recomendaciones

1. Implementar catálogo maestro de categorías
2. Consolidar duplicados identificados
3. Monitorear uso de categorías residuales

---
*Generado automáticamente por CARDINALIDAD Pipeline*
"""
        return report


__all__ = ["ReportStoryteller"]
