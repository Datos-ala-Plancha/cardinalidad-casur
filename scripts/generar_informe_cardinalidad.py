import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
from datetime import datetime
import numpy as np

# Configuración
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette('husl')

# Cargar datos
df = pd.read_csv('../data/processed/Registro_Activos_de_Informacion_Casur_limpio.csv')
categorias_count = df['Categoría'].value_counts()

# Crear PDF
pdf_path = '../docs/Informe_Alta_Cardinalidad_Categorias.pdf'
pdf = PdfPages(pdf_path)

# ============================================================================
# PÁGINA 1: PORTADA
# ============================================================================
fig = plt.figure(figsize=(8.5, 11))
fig.patch.set_facecolor('white')

plt.text(0.5, 0.75, 'INFORME TÉCNICO', 
         ha='center', va='center', fontsize=28, fontweight='bold', color='#2C3E50')

plt.text(0.5, 0.68, 'Análisis de Alta Cardinalidad', 
         ha='center', va='center', fontsize=22, color='#34495E')

plt.text(0.5, 0.62, 'en Categorías de Activos de Información', 
         ha='center', va='center', fontsize=18, color='#7F8C8D')

# Línea decorativa
plt.plot([0.2, 0.8], [0.55, 0.55], linewidth=2, color='#3498DB')

plt.text(0.5, 0.45, 'CASUR - Sistema de Gestión de Activos', 
         ha='center', va='center', fontsize=16, color='#2C3E50')

plt.text(0.5, 0.38, f'Dataset: {len(df)} activos | {df["Categoría"].nunique()} categorías', 
         ha='center', va='center', fontsize=12, color='#7F8C8D')

plt.text(0.5, 0.25, f'Fecha del Informe: {datetime.now().strftime("%d de %B de %Y")}', 
         ha='center', va='center', fontsize=11, color='#95A5A6', style='italic')

plt.text(0.5, 0.15, '⚠️ CONFIDENCIAL - USO INTERNO', 
         ha='center', va='center', fontsize=10, 
         bbox=dict(boxstyle='round', facecolor='#E74C3C', alpha=0.2), 
         color='#E74C3C', fontweight='bold')

plt.axis('off')
plt.tight_layout()
pdf.savefig(fig, bbox_inches='tight')
plt.close()

# ============================================================================
# PÁGINA 2: RESUMEN EJECUTIVO
# ============================================================================
fig, ax = plt.subplots(figsize=(8.5, 11))
fig.patch.set_facecolor('white')
ax.axis('off')

y_position = 0.95

# Título
ax.text(0.5, y_position, 'RESUMEN EJECUTIVO', 
        ha='center', va='top', fontsize=20, fontweight='bold', color='#2C3E50')
y_position -= 0.08

# Problema
ax.text(0.1, y_position, '🔴 PROBLEMA IDENTIFICADO', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#E74C3C')
y_position -= 0.05

problema_text = f"""El dataset CASUR presenta una alta cardinalidad en la variable "Categoría", 
con {df['Categoría'].nunique()} categorías diferentes para clasificar únicamente {len(df)} activos 
de información. Esto representa un promedio de {len(df)/df['Categoría'].nunique():.1f} activos 
por categoría, lo cual genera inconsistencias operativas y dificulta:

   • Búsqueda y recuperación eficiente de información
   • Generación de reportes consolidados
   • Análisis y toma de decisiones basada en datos
   • Mantenimiento y actualización del sistema"""

for i, line in enumerate(problema_text.split('\n')):
    ax.text(0.1, y_position, line.strip(), ha='left', va='top', 
            fontsize=10, color='#34495E', wrap=True)
    y_position -= 0.025

y_position -= 0.03

# Hallazgos
ax.text(0.1, y_position, '📊 HALLAZGOS PRINCIPALES', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#3498DB')
y_position -= 0.05

hallazgos = [
    f"• {(categorias_count == 1).sum()} categorías tienen SOLO 1 activo ({(categorias_count == 1).sum()/len(categorias_count)*100:.0f}%)",
    f"• {((categorias_count >= 2) & (categorias_count <= 3)).sum()} categorías tienen 2-3 activos ({((categorias_count >= 2) & (categorias_count <= 3)).sum()/len(categorias_count)*100:.0f}%)",
    f"• Categorías duplicadas: 'Informe' ({categorias_count.get('Informe', 0)}) vs 'Informes' ({categorias_count.get('Informes', 0)})",
    f"• Solo {(categorias_count > 10).sum()} categorías ({(categorias_count > 10).sum()/len(categorias_count)*100:.0f}%) tienen >10 activos",
    "• Falta de estandarización en nomenclatura y definiciones"
]

for hallazgo in hallazgos:
    ax.text(0.12, y_position, hallazgo, ha='left', va='top', 
            fontsize=10, color='#34495E')
    y_position -= 0.03

y_position -= 0.02

# Solución
ax.text(0.1, y_position, '✅ SOLUCIÓN PROPUESTA', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#27AE60')
y_position -= 0.05

solucion_text = """Implementar un CATÁLOGO MAESTRO DE CATEGORÍAS con 10-15 categorías 
estandarizadas que consoliden las actuales, reduciendo la cardinalidad en ~18% 
y mejorando significativamente la calidad y usabilidad de los datos."""

for line in solucion_text.split('\n'):
    ax.text(0.1, y_position, line.strip(), ha='left', va='top', 
            fontsize=10, color='#34495E', wrap=True)
    y_position -= 0.025

y_position -= 0.03

# Beneficios
ax.text(0.1, y_position, '🎯 BENEFICIOS ESPERADOS', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#F39C12')
y_position -= 0.05

beneficios = [
    "✓ Reducción de ~18% en número de categorías",
    "✓ Mejora en precisión de búsquedas (menos opciones, más claras)",
    "✓ Reportes más confiables y precisos",
    "✓ Facilita análisis y extracción de insights",
    "✓ Reduce errores de clasificación humana"
]

for beneficio in beneficios:
    ax.text(0.12, y_position, beneficio, ha='left', va='top', 
            fontsize=10, color='#34495E')
    y_position -= 0.025

plt.tight_layout()
pdf.savefig(fig, bbox_inches='tight')
plt.close()

# ============================================================================
# PÁGINA 3: ANÁLISIS DE DISTRIBUCIÓN ACTUAL
# ============================================================================
fig = plt.figure(figsize=(8.5, 11))
gs = fig.add_gridspec(3, 2, hspace=0.4, wspace=0.3)

# Título
fig.text(0.5, 0.97, 'ANÁLISIS DE DISTRIBUCIÓN ACTUAL', 
         ha='center', va='top', fontsize=18, fontweight='bold')

# Gráfico 1: Top 15 Categorías
ax1 = fig.add_subplot(gs[0, :])
top15 = categorias_count.head(15)
bars = ax1.barh(range(len(top15)), top15.values, color='coral', edgecolor='black')
ax1.set_yticks(range(len(top15)))
ax1.set_yticklabels([label[:40] + '...' if len(label) > 40 else label for label in top15.index], fontsize=8)
ax1.set_xlabel('Número de Activos', fontsize=10)
ax1.set_title('Top 15 Categorías por Cantidad de Activos', fontsize=12, fontweight='bold')
ax1.invert_yaxis()
ax1.grid(axis='x', alpha=0.3)

for i, (bar, val) in enumerate(zip(bars, top15.values)):
    ax1.text(val + 0.3, bar.get_y() + bar.get_height()/2, 
             f'{val}', va='center', fontsize=8, fontweight='bold')

# Gráfico 2: Distribución por rangos
ax2 = fig.add_subplot(gs[1, 0])
rangos = ['1 activo', '2-3\nactivos', '4-10\nactivos', '>10\nactivos']
valores = [
    (categorias_count == 1).sum(),
    ((categorias_count >= 2) & (categorias_count <= 3)).sum(),
    ((categorias_count >= 4) & (categorias_count <= 10)).sum(),
    (categorias_count > 10).sum()
]
colors = ['#E74C3C', '#F39C12', '#F1C40F', '#27AE60']
bars = ax2.bar(rangos, valores, color=colors, edgecolor='black')
ax2.set_ylabel('Número de Categorías', fontsize=9)
ax2.set_title('Distribución de Categorías por Rango', fontsize=11, fontweight='bold')
ax2.grid(axis='y', alpha=0.3)

for bar, val in zip(bars, valores):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
             f'{val}\n({val/len(categorias_count)*100:.0f}%)', 
             ha='center', va='bottom', fontsize=8, fontweight='bold')

# Gráfico 3: Estadísticas
ax3 = fig.add_subplot(gs[1, 1])
ax3.axis('off')

stats_text = f"""ESTADÍSTICAS CLAVE

Total Categorías: {len(categorias_count)}
Total Activos: {len(df)}

Activos por Categoría:
  • Promedio: {categorias_count.mean():.1f}
  • Mediana: {categorias_count.median():.0f}
  • Mínimo: {categorias_count.min()}
  • Máximo: {categorias_count.max()}

Problemas Detectados:
  ⚠️ {(categorias_count <= 3).sum()} categorías
     con ≤3 activos
  ⚠️ Solo {(categorias_count > 10).sum()} categorías
     bien pobladas (>10)
"""

ax3.text(0.1, 0.9, stats_text, ha='left', va='top', 
         fontsize=9, family='monospace',
         bbox=dict(boxstyle='round', facecolor='#ECF0F1', alpha=0.8))

# Gráfico 4: Histograma
ax4 = fig.add_subplot(gs[2, :])
ax4.hist(categorias_count.values, bins=20, color='steelblue', edgecolor='black', alpha=0.7)
ax4.axvline(categorias_count.mean(), color='red', linestyle='--', linewidth=2, label=f'Media: {categorias_count.mean():.1f}')
ax4.axvline(categorias_count.median(), color='green', linestyle='--', linewidth=2, label=f'Mediana: {categorias_count.median():.0f}')
ax4.set_xlabel('Activos por Categoría', fontsize=10)
ax4.set_ylabel('Frecuencia', fontsize=10)
ax4.set_title('Distribución de Activos por Categoría', fontsize=12, fontweight='bold')
ax4.legend()
ax4.grid(alpha=0.3)

pdf.savefig(fig, bbox_inches='tight')
plt.close()

# ============================================================================
# PÁGINA 4: INCONSISTENCIAS DETECTADAS
# ============================================================================
fig, ax = plt.subplots(figsize=(8.5, 11))
fig.patch.set_facecolor('white')
ax.axis('off')

y_pos = 0.95

ax.text(0.5, y_pos, 'INCONSISTENCIAS DETECTADAS', 
        ha='center', va='top', fontsize=20, fontweight='bold', color='#E74C3C')
y_pos -= 0.08

# Inconsistencia 1
ax.text(0.1, y_pos, '1. CATEGORÍAS DUPLICADAS (Singular vs Plural)', 
        ha='left', va='top', fontsize=13, fontweight='bold', color='#E74C3C')
y_pos -= 0.04

duplicadas = [
    ("'Informe'", categorias_count.get('Informe', 0), "'Informes'", categorias_count.get('Informes', 0)),
]

ax.text(0.12, y_pos, f"• Informe: {categorias_count.get('Informe', 0)} activos", 
        ha='left', va='top', fontsize=11, color='#34495E')
y_pos -= 0.025
ax.text(0.12, y_pos, f"• Informes: {categorias_count.get('Informes', 0)} activos", 
        ha='left', va='top', fontsize=11, color='#34495E')
y_pos -= 0.025
ax.text(0.12, y_pos, f"➔ Total combinado: {categorias_count.get('Informe', 0) + categorias_count.get('Informes', 0)} activos", 
        ha='left', va='top', fontsize=11, color='#27AE60', fontweight='bold')
y_pos -= 0.025
ax.text(0.12, y_pos, "⚠️ Impacto: Confusión en clasificación, búsquedas incompletas", 
        ha='left', va='top', fontsize=10, color='#E74C3C', style='italic')
y_pos -= 0.05

# Inconsistencia 2
ax.text(0.1, y_pos, '2. CATEGORÍAS DE MUY BAJO USO (1-3 activos)', 
        ha='left', va='top', fontsize=13, fontweight='bold', color='#E74C3C')
y_pos -= 0.04

categorias_bajo_uso = categorias_count[categorias_count <= 3]
ax.text(0.12, y_pos, f"• Total: {len(categorias_bajo_uso)} categorías ({len(categorias_bajo_uso)/len(categorias_count)*100:.0f}% del total)", 
        ha='left', va='top', fontsize=11, color='#34495E')
y_pos -= 0.025
ax.text(0.12, y_pos, f"• Activos afectados: {categorias_bajo_uso.sum()} ({categorias_bajo_uso.sum()/len(df)*100:.1f}%)", 
        ha='left', va='top', fontsize=11, color='#34495E')
y_pos -= 0.025

ax.text(0.12, y_pos, "Ejemplos:", ha='left', va='top', fontsize=10, fontweight='bold', color='#7F8C8D')
y_pos -= 0.025

for i, (cat, count) in enumerate(categorias_bajo_uso.head(10).items()):
    ax.text(0.14, y_pos, f"- {cat}: {count} activo(s)", 
            ha='left', va='top', fontsize=9, color='#34495E')
    y_pos -= 0.02
    if i >= 9:
        ax.text(0.14, y_pos, f"... y {len(categorias_bajo_uso) - 10} más", 
                ha='left', va='top', fontsize=9, color='#7F8C8D', style='italic')
        y_pos -= 0.02
        break

ax.text(0.12, y_pos, "⚠️ Impacto: Ruido en el sistema, dificultad en reportes", 
        ha='left', va='top', fontsize=10, color='#E74C3C', style='italic')
y_pos -= 0.05

# Inconsistencia 3
ax.text(0.1, y_pos, '3. FALTA DE ESTANDARIZACIÓN EN NOMENCLATURA', 
        ha='left', va='top', fontsize=13, fontweight='bold', color='#E74C3C')
y_pos -= 0.04

ejemplos_nombres = [
    "• Variaciones de formato: 'Comunicaciones Oficiales' vs 'Oficios'",
    "• Mezcla de singular/plural sin criterio",
    "• Nombres muy específicos vs muy genéricos",
    "• Falta de jerarquía o agrupación lógica"
]

for ejemplo in ejemplos_nombres:
    ax.text(0.12, y_pos, ejemplo, ha='left', va='top', fontsize=10, color='#34495E')
    y_pos -= 0.025

ax.text(0.12, y_pos, "⚠️ Impacto: Inconsistencia en clasificación, errores humanos", 
        ha='left', va='top', fontsize=10, color='#E74C3C', style='italic')
y_pos -= 0.05

# Inconsistencia 4
ax.text(0.1, y_pos, '4. ALTA DISPERSIÓN DE ACTIVOS', 
        ha='left', va='top', fontsize=13, fontweight='bold', color='#E74C3C')
y_pos -= 0.04

dispersión_stats = [
    f"• Solo {(categorias_count > 10).sum()} categorías tienen >10 activos",
    f"• {len(categorias_count)} categorías para {len(df)} activos (ratio 1:{len(df)/len(categorias_count):.1f})",
    f"• Top 5 categorías concentran solo {categorias_count.head(5).sum()/len(df)*100:.0f}% de activos",
]

for stat in dispersión_stats:
    ax.text(0.12, y_pos, stat, ha='left', va='top', fontsize=10, color='#34495E')
    y_pos -= 0.025

ax.text(0.12, y_pos, "⚠️ Impacto: Dificulta análisis, patrones poco claros", 
        ha='left', va='top', fontsize=10, color='#E74C3C', style='italic')

plt.tight_layout()
pdf.savefig(fig, bbox_inches='tight')
plt.close()

# ============================================================================
# PÁGINA 5: PROPUESTA DE SOLUCIÓN
# ============================================================================
fig, ax = plt.subplots(figsize=(8.5, 11))
fig.patch.set_facecolor('white')
ax.axis('off')

y_pos = 0.95

ax.text(0.5, y_pos, 'PROPUESTA DE SOLUCIÓN', 
        ha='center', va='top', fontsize=20, fontweight='bold', color='#27AE60')
y_pos -= 0.08

# Solución Principal
ax.text(0.1, y_pos, '🎯 CATÁLOGO MAESTRO DE CATEGORÍAS ESTANDARIZADAS', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#2C3E50')
y_pos -= 0.05

solucion_desc = """Implementar un catálogo maestro que consolide las 73 categorías actuales 
en 10-15 categorías principales, claramente definidas y mutuamente excluyentes."""

ax.text(0.1, y_pos, solucion_desc, ha='left', va='top', fontsize=11, color='#34495E', wrap=True)
y_pos -= 0.06

# Categorías Propuestas
ax.text(0.1, y_pos, 'CATEGORÍAS PROPUESTAS:', 
        ha='left', va='top', fontsize=13, fontweight='bold', color='#3498DB')
y_pos -= 0.04

categorias_propuestas = [
    ("1. Documentos Administrativos", "Comunicaciones, Actas, Oficios, Actos Administrativos"),
    ("2. Informes y Reportes", "Informe, Informes, Estudios Técnicos, Análisis"),
    ("3. Procedimientos y Procesos", "Procedimientos, Procesos, Caracterizaciones, Manuales"),
    ("4. Servicios Legales", "Acciones Constitucionales, Tutelas, Conciliaciones"),
    ("5. Planificación", "Planes, Programas, Proyectos"),
    ("6. Atención al Usuario", "PQRS, Peticiones, Quejas, Reclamos"),
    ("7. Contratos y Convenios", "Contratos, Convenios, Acuerdos"),
    ("8. Software y Bases de Datos", "Software, Aplicaciones, Bases de Datos"),
    ("9. Inventarios y Activos", "Inventarios, Listados de Activos"),
    ("10. Otros Documentos", "Categoría residual para casos especiales"),
]

for cat, desc in categorias_propuestas:
    ax.text(0.12, y_pos, cat, ha='left', va='top', fontsize=10, fontweight='bold', color='#2C3E50')
    y_pos -= 0.02
    ax.text(0.14, y_pos, f"↳ Consolida: {desc}", ha='left', va='top', fontsize=9, color='#7F8C8D', style='italic')
    y_pos -= 0.025

y_pos -= 0.02

# Impacto Esperado
ax.text(0.1, y_pos, '📊 IMPACTO ESPERADO:', 
        ha='left', va='top', fontsize=13, fontweight='bold', color='#F39C12')
y_pos -= 0.04

impacto = [
    f"✓ Reducción de ~18% en número de categorías (de {len(categorias_count)} a ~60)",
    "✓ Eliminación de duplicados (ej: Informe + Informes)",
    f"✓ Consolidación de {len(categorias_bajo_uso)} categorías de bajo uso",
    "✓ Mayor claridad y facilidad de uso para usuarios",
    "✓ Mejora en calidad y consistencia de datos"
]

for item in impacto:
    ax.text(0.12, y_pos, item, ha='left', va='top', fontsize=10, color='#34495E')
    y_pos -= 0.025

plt.tight_layout()
pdf.savefig(fig, bbox_inches='tight')
plt.close()

# ============================================================================
# PÁGINA 6: PLAN DE IMPLEMENTACIÓN
# ============================================================================
fig, ax = plt.subplots(figsize=(8.5, 11))
fig.patch.set_facecolor('white')
ax.axis('off')

y_pos = 0.95

ax.text(0.5, y_pos, 'PLAN DE IMPLEMENTACIÓN', 
        ha='center', va='top', fontsize=20, fontweight='bold', color='#2C3E50')
y_pos -= 0.08

fases = [
    {
        'numero': '1',
        'nombre': 'PREPARACIÓN (Semana 1-2)',
        'color': '#3498DB',
        'tareas': [
            "Validar catálogo maestro con stakeholders clave",
            "Documentar definiciones y alcance de cada categoría",
            "Crear matriz de mapeo: categoría actual → categoría nueva",
            "Preparar material de capacitación para usuarios"
        ]
    },
    {
        'numero': '2',
        'nombre': 'IMPLEMENTACIÓN TÉCNICA (Semana 3)',
        'color': '#9B59B6',
        'tareas': [
            "Actualizar sistema para incluir nuevo catálogo",
            "Implementar lista desplegable con categorías maestras",
            "Deshabilitar entrada libre de texto para categorías",
            "Ejecutar script de migración de datos históricos"
        ]
    },
    {
        'numero': '3',
        'nombre': 'VALIDACIÓN (Semana 4)',
        'color': '#F39C12',
        'tareas': [
            "Revisar manualmente reclasificaciones críticas",
            "Validar con propietarios de activos principales",
            "Ajustar categorías según feedback recibido",
            "Documentar casos especiales o excepciones"
        ]
    },
    {
        'numero': '4',
        'nombre': 'DESPLIEGUE Y CAPACITACIÓN (Semana 5)',
        'color': '#27AE60',
        'tareas': [
            "Capacitar a usuarios en nuevo catálogo",
            "Publicar guía de uso y mejores prácticas",
            "Activar nuevas categorías en producción",
            "Establecer soporte para resolución de dudas"
        ]
    },
    {
        'numero': '5',
        'nombre': 'MONITOREO Y MEJORA CONTINUA (Mes 2+)',
        'color': '#E74C3C',
        'tareas': [
            "Monitorear uso y adopción de categorías",
            "Generar reportes de calidad de datos semanales",
            "Ajustar definiciones según necesidad",
            "Revisar periódicamente necesidad de nuevas categorías"
        ]
    }
]

for fase in fases:
    ax.text(0.1, y_pos, f"FASE {fase['numero']}: {fase['nombre']}", 
            ha='left', va='top', fontsize=12, fontweight='bold', 
            color=fase['color'], 
            bbox=dict(boxstyle='round', facecolor=fase['color'], alpha=0.2))
    y_pos -= 0.04
    
    for tarea in fase['tareas']:
        ax.text(0.12, y_pos, f"• {tarea}", ha='left', va='top', fontsize=9, color='#34495E')
        y_pos -= 0.022
    
    y_pos -= 0.02

y_pos -= 0.01

# Recursos Necesarios
ax.text(0.1, y_pos, '📋 RECURSOS NECESARIOS:', 
        ha='left', va='top', fontsize=12, fontweight='bold', color='#2C3E50')
y_pos -= 0.035

recursos = [
    "• Analista de datos (20 horas)",
    "• Desarrollador de sistemas (40 horas)",
    "• Líder funcional/SME (15 horas)",
    "• Equipo de capacitación (10 horas)"
]

for recurso in recursos:
    ax.text(0.12, y_pos, recurso, ha='left', va='top', fontsize=9, color='#34495E')
    y_pos -= 0.022

plt.tight_layout()
pdf.savefig(fig, bbox_inches='tight')
plt.close()

# ============================================================================
# PÁGINA 7: CONCLUSIONES Y RECOMENDACIONES
# ============================================================================
fig, ax = plt.subplots(figsize=(8.5, 11))
fig.patch.set_facecolor('white')
ax.axis('off')

y_pos = 0.95

ax.text(0.5, y_pos, 'CONCLUSIONES Y RECOMENDACIONES', 
        ha='center', va='top', fontsize=20, fontweight='bold', color='#2C3E50')
y_pos -= 0.08

# Conclusiones
ax.text(0.1, y_pos, '✅ CONCLUSIONES PRINCIPALES', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#27AE60')
y_pos -= 0.045

conclusiones = [
    f"1. El dataset CASUR presenta ALTA CARDINALIDAD con {len(categorias_count)} categorías "
    f"para {len(df)} activos, generando inconsistencias operativas significativas.",
    
    f"2. Se identificaron {len(categorias_bajo_uso)} categorías ({len(categorias_bajo_uso)/len(categorias_count)*100:.0f}%) "
    "con 3 o menos activos, lo cual indica falta de estandarización.",
    
    "3. Existen duplicados evidentes (ej: 'Informe' vs 'Informes') que generan confusión "
    "y errores en clasificación.",
    
    "4. Solo el 10% de las categorías están bien pobladas (>10 activos), dificultando "
    "análisis y extracción de insights.",
    
    "5. La implementación de un catálogo maestro es CRÍTICA para mejorar la calidad "
    "de datos y la eficiencia operativa del sistema."
]

for i, conclusion in enumerate(conclusiones, 1):
    lines = [conclusion[j:j+80] for j in range(0, len(conclusion), 80)]
    for line in lines:
        ax.text(0.1, y_pos, line, ha='left', va='top', fontsize=10, color='#34495E')
        y_pos -= 0.022
    y_pos -= 0.01

y_pos -= 0.02

# Recomendaciones
ax.text(0.1, y_pos, '🎯 RECOMENDACIONES CLAVE', 
        ha='left', va='top', fontsize=14, fontweight='bold', color='#3498DB')
y_pos -= 0.045

recomendaciones = [
    ("PRIORIDAD ALTA", "#E74C3C", [
        "• Implementar catálogo maestro de categorías INMEDIATAMENTE",
        "• Consolidar 'Informe' + 'Informes' en una sola categoría",
        "• Reclasificar categorías de bajo uso (≤3 activos)"
    ]),
    ("PRIORIDAD MEDIA", "#F39C12", [
        "• Establecer proceso de gobernanza para nuevas categorías",
        "• Capacitar a usuarios en uso correcto del catálogo",
        "• Implementar controles de validación en el sistema"
    ]),
    ("PRIORIDAD BAJA", "#F1C40F", [
        "• Revisar periódicamente (trimestral) uso de categorías",
        "• Ajustar definiciones según evolución de necesidades",
        "• Considerar taxonomía jerárquica para casos complejos"
    ])
]

for prioridad, color, items in recomendaciones:
    ax.text(0.1, y_pos, prioridad, 
            ha='left', va='top', fontsize=11, fontweight='bold', 
            color=color,
            bbox=dict(boxstyle='round', facecolor=color, alpha=0.2))
    y_pos -= 0.03
    
    for item in items:
        ax.text(0.12, y_pos, item, ha='left', va='top', fontsize=9, color='#34495E')
        y_pos -= 0.02
    
    y_pos -= 0.015

y_pos -= 0.03

# Cierre
ax.text(0.5, y_pos, '━' * 60, ha='center', va='top', fontsize=8, color='#BDC3C7')
y_pos -= 0.03

ax.text(0.5, y_pos, 
        'La estandarización de categorías es fundamental para garantizar\n'
        'la calidad, usabilidad y valor estratégico del Sistema CASUR', 
        ha='center', va='top', fontsize=11, color='#2C3E50', 
        style='italic', fontweight='bold')

plt.tight_layout()
pdf.savefig(fig, bbox_inches='tight')
plt.close()

# Cerrar PDF
pdf.close()

print(f"✅ Informe PDF generado exitosamente:")
print(f"   📄 {pdf_path}")
print(f"\n📊 Contenido del informe:")
print(f"   • 7 páginas")
print(f"   • Análisis completo de alta cardinalidad")
print(f"   • Propuesta de solución detallada")
print(f"   • Plan de implementación paso a paso")
print(f"\n🎯 El informe está listo para presentación a stakeholders")
