# Proyecto CARDINALIDAD
## Análisis de Datos con Principios de Expertos en Dataviz

Este proyecto implementa análisis de cardinalidad de activos de información siguiendo los principios de tres expertos en visualización de datos:

### Edward Tufte
> "Above all else show the data"

- **Data-Ink Ratio**: Maximizamos la tinta que representa datos
- **Chartjunk Eliminado**: Sin decoración innecesaria
- **Small Multiples**: Comparaciones paralelas eficientes

### Georgia Lupi
> "Data is human"

- **Annotations Humanizadas**: Conectamos números con impacto organizacional
- **Storytelling Visual**: Narrativa en cada visualización
- **Color Semántico**: Cada color tiene significado

### Alberto Cairo
> "Visualizations should be honest teachers"

- **Escalas Honestas**: Sin distorsiones
- **Contexto Comparativo**: Benchmarks incluidos
- **Guía para el Lector**: Annotations explicativas

## Uso Rápido

```bash
# Ejecutar pipeline completo
python run.py

# Ejecutar fase específica
python run.py --phase extract

# Ejecutar tests
python test.py

# Ver dashboard Streamlit
streamlit run app/streamlit_app.py
```

## Paquete src/

```python
from src import TufteTemplate, LupiAnnotations, CairoComparison

# Visualización minimalista (Tufte)
template = TufteTemplate()
fig = template.bar_chart({'A': 10, 'B': 20}, title="¿Cómo está distribuida?")

# Annotations humanas (Lupi)
LupiAnnotations.create_human_annotation(ax, 'fragmentation', {'pct': 52})

# Comparaciones honestas (Cairo)
fig = CairoComparison.create_before_after(before, after, benchmark=60)
```

## Paleta Semántica

| Color | Significado | Hex |
|-------|-------------|-----|
| Primary | Datos principales | `#2c3e50` |
| Danger | Alertas | `#e74c3c` |
| Success | Consolidación | `#27ae60` |
| Context | Benchmarks | `#7f8c8d` |

## Estructura

```
CARDINALIDAD/
├── src/                    # Paquete principal
│   ├── viz/               # Templates Tufte-Lupi-Cairo
│   ├── data/              # Carga y limpieza
│   ├── reports/           # Storytelling
│   └── documentation/     # Documentación
├── scripts/               # Scripts ML legacy
├── app/                   # Dashboard Streamlit
├── tests/test_principles/ # Tests de dataviz
├── run.py                 # Entry point del pipeline
├── test.py                # Runner de tests
├── config.yaml            # Configuración
└── requirements.txt        # Dependencias
```

## Requerimientos

```bash
pip install -r requirements.txt
```
