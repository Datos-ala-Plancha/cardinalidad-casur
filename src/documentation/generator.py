"""
Documentation Generator - Proyecto CARDINALIDAD
===============================================
Generador de documentación del proyecto.
"""

from pathlib import Path


class DocumentationGenerator:
    def __init__(self, output_dir: str = "docs"):
        self.output_dir = Path(output_dir)

    def generate_all(self):
        self._generate_api_docs()
        self._generate_pipeline_docs()

    def _generate_api_docs(self):
        api_content = """# API Documentation - CARDINALIDAD

## src/viz/

### TufteTemplate
```python
from src.viz import TufteTemplate

template = TufteTemplate(style='tufte')
fig = template.bar_chart({'A': 10, 'B': 20})
```

### LupiAnnotations
```python
from src.viz import LupiAnnotations

LupiAnnotations.create_human_annotation(ax, 'fragmentation', {'pct': 52})
```

### CairoComparison
```python
from src.viz import CairoComparison

fig = CairoComparison.create_before_after(before, after, benchmark=60)
```

## src/data/

### DataLoader
```python
from src.data import DataLoader

loader = DataLoader('data/raw')
df = loader.load_all()
```

### DataCleaner
```python
from src.data import DataCleaner

cleaner = DataCleaner(df)
df_clean = cleaner.run_full_clean()
```
"""
        self.output_dir.mkdir(exist_ok=True)
        with open(self.output_dir / "API.md", "w", encoding="utf-8") as f:
            f.write(api_content)

    def _generate_pipeline_docs(self):
        pipeline_content = """# Pipeline Documentation - CARDINALIDAD

## Fases del Pipeline

1. **EXTRACT**: Cargar datos desde CSV
2. **CLEAN_TRANSFORM**: Limpiar y validar datos
3. **ML_CLUSTER**: Ejecutar clustering TF-IDF
4. **VALIDATE**: Validar consolidación
5. **BUILD_VISUALIZATIONS**: Generar gráficos Tufte-Lupi-Cairo
6. **GENERATE_REPORTS**: Crear reportes ejecutivos
7. **EXPORT_OUTPUTS**: Exportar CSVs finales
8. **DOCUMENT**: Generar documentación

## Uso

```bash
# Pipeline completo
python pipeline_main.py

# Solo fases específicas
python pipeline_main.py --phases EXTRACT CLEAN_TRANSFORM
```
"""
        with open(self.output_dir / "PIPELINE.md", "w", encoding="utf-8") as f:
            f.write(pipeline_content)


if __name__ == "__main__":
    generator = DocumentationGenerator()
    generator.generate_all()
    print("Documentation generated in docs/")
