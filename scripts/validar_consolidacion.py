"""
Validación de Consolidación de Categorías - CASUR
==================================================
Script para validar la calidad de la consolidación de categorías.

Verifica:
1. Que no se pierdan activos
2. Consistencia de datos post-consolidación
3. Calidad del mapeo propuesto
"""

import pandas as pd
import numpy as np
from datetime import datetime

INPUT_FILE = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/Registro_Activos_de_Informacion_Casur_limpio.csv'
MAPPING_FILE = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/mapeo_consolidacion_ml.csv'
OUTPUT_REPORT = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/validacion_consolidacion.txt'


class ValidacionConsolidacion:
    def __init__(self, df_original, df_mapeo):
        self.df_original = df_original.copy()
        self.df_mapeo = df_mapeo
        self.errores = []
        self.advertencias = []
        self.info = []
        
    def validar_no_perdida_activos(self):
        """Verifica que todos los activos estén presentes"""
        self.info.append("=" * 60)
        self.info.append("1. VALIDACIÓN DE NO PÉRDIDA DE ACTIVOS")
        self.info.append("=" * 60)
        
        total_original = len(self.df_original)
        self.info.append(f"   Activos originales: {total_original}")
        
        mapeo_dict = dict(zip(
            self.df_mapeo['categoría_original'],
            self.df_mapeo['categoría_propuesta']
        ))
        
        df_consolidado = self.df_original.copy()
        df_consolidado['categoría_consolidada'] = df_consolidado['Categoría'].map(
            lambda x: mapeo_dict.get(x, x)
        )
        
        activos_perdidos = df_consolidado['categoría_consolidada'].isna().sum()
        
        if activos_perdidos > 0:
            self.errores.append(f"   ❌ {activos_perdidos} activos perdidos")
        else:
            self.info.append("   ✅ No se perdieron activos")
            
        self.info.append(f"   Activos después de consolidación: {len(df_consolidado)}")
        
        return df_consolidado, activos_perdidos == 0
    
    def validar_consistencia_categorias(self, df_consolidado):
        """Verifica consistencia de categorías post-consolidación"""
        self.info.append("\n" + "=" * 60)
        self.info.append("2. VALIDACIÓN DE CONSISTENCIA DE CATEGORÍAS")
        self.info.append("=" * 60)
        
        cats_originales = self.df_original['Categoría'].nunique()
        cats_consolidadas = df_consolidado['categoría_consolidada'].nunique()
        
        self.info.append(f"   Categorías originales: {cats_originales}")
        self.info.append(f"   Categorías consolidadas: {cats_consolidadas}")
        self.info.append(f"   Reducción: {cats_originales - cats_consolidadas} ({(cats_originales - cats_consolidadas)/cats_originales*100:.1f}%)")
        
        if cats_consolidadas >= cats_originales:
            self.errores.append("   ❌ No se logró reducción de categorías")
        else:
            self.info.append("   ✅ Reducción de categorías lograda")
            
        categorias_repetidas = df_consolidado['categoría_consolidada'].duplicated().sum()
        if categorias_repetidas > 0:
            self.info.append(f"   ⚠️ {categorias_repetidas} categorías repetidas (esperado)")
            
        return cats_originales, cats_consolidadas
    
    def validar_distribucion_por_proceso(self, df_consolidado):
        """Verifica que la distribución por proceso sea razonable"""
        self.info.append("\n" + "=" * 60)
        self.info.append("3. VALIDACIÓN DE DISTRIBUCIÓN POR PROCESO")
        self.info.append("=" * 60)
        
        procesos_original = self.df_original.groupby('Proceso')['Categoría'].nunique()
        procesos_consolidado = df_consolidado.groupby('Proceso')['categoría_consolidada'].nunique()
        
        self.info.append(f"   Promedio categorías/proceso (original): {procesos_original.mean():.1f}")
        self.info.append(f"   Promedio categorías/proceso (consolidado): {procesos_consolidado.mean():.1f}")
        
        if procesos_consolidado.mean() < procesos_original.mean():
            self.info.append("   ✅ Reducción de categorías por proceso lograda")
        else:
            self.advertencias.append("   ⚠️ Sin reducción significativa por proceso")
            
        return True
    
    def validar_mapeo_calidad(self):
        """Valida la calidad del mapeo propuesto"""
        self.info.append("\n" + "=" * 60)
        self.info.append("4. VALIDACIÓN DE CALIDAD DEL MAPEO")
        self.info.append("=" * 60)
        
        mapeo_dict = dict(zip(
            self.df_mapeo['categoría_original'],
            self.df_mapeo['categoría_propuesta']
        ))
        
        categorias_origen = set(mapeo_dict.keys())
        categorias_destino = set(mapeo_dict.values())
        
        self.info.append(f"   Categorías a fusionar: {len(categorias_origen)}")
        self.info.append(f"   Categorías destino únicas: {len(categorias_destino)}")
        
        duplicados_mismo_destino = {}
        for orig, dest in mapeo_dict.items():
            if dest not in duplicados_mismo_destino:
                duplicados_mismo_destino[dest] = []
            duplicados_mismo_destino[dest].append(orig)
            
        fusiones_multiples = {k: v for k, v in duplicados_mismo_destino.items() if len(v) > 1}
        
        if fusiones_multiples:
            self.info.append(f"   Fusiones múltiples detectadas: {len(fusiones_multiples)}")
            for dest, origenes in fusiones_multiples.items():
                self.info.append(f"      → {dest}: {len(origenes)} categorías")
        else:
            self.info.append("   ✅ Sin fusiones múltiples")
            
        if len(categorias_origen) == len(set(mapeo_dict.values())):
            self.info.append("   ✅ Sin categorías destino duplicadas")
        else:
            self.advertencias.append("   ⚠️ Categorías destino con múltiples fusiones")
            
        return True
    
    def validar_sin_categorias_vacias(self, df_consolidado):
        """Verifica que no hayan categorías vacías o con nombre inválido"""
        self.info.append("\n" + "=" * 60)
        self.info.append("5. VALIDACIÓN DE CATEGORÍAS VÍAS")
        self.info.append("=" * 60)
        
        categorias_vacias = df_consolidado[
            df_consolidado['categoría_consolidada'].isna() | 
            (df_consolidado['categoría_consolidada'].str.strip() == '')
        ]
        
        if len(categorias_vacias) > 0:
            self.errores.append(f"   ❌ {len(categorias_vacias)} categorías vacías")
            return False
        else:
            self.info.append("   ✅ No hay categorías vacías")
            return True
    
    def calcular_puntuacion_calidad(self, df_consolidado):
        """Calcula puntuación de calidad general"""
        self.info.append("\n" + "=" * 60)
        self.info.append("6. PUNTUACIÓN DE CALIDAD GENERAL")
        self.info.append("=" * 60)
        
        puntuacion = 100
        
        # Deducir por errores
        puntuacion -= len(self.errores) * 20
        
        # Deducir por advertencias
        puntuacion -= len(self.advertencias) * 5
        
        # Bonificar por reducción de cardinalidad
        cats_original = self.df_original['Categoría'].nunique()
        cats_nueva = df_consolidado['categoría_consolidada'].nunique()
        reduccion_pct = (cats_original - cats_nueva) / cats_original
        
        if reduccion_pct > 0.1:
            puntuacion += 10
        elif reduccion_pct > 0.05:
            puntuacion += 5
            
        puntuacion = max(0, min(100, puntuacion))
        
        if puntuacion >= 80:
            self.info.append(f"   ✅ Puntuación: {puntuacion}/100 - EXCELENTE")
        elif puntuacion >= 60:
            self.info.append(f"   ⚠️ Puntuación: {puntuacion}/100 - BUENO")
        else:
            self.info.append(f"   ❌ Puntuación: {puntuacion}/100 - NECESITA MEJORAS")
            
        return puntuacion
    
    def generar_reporte(self, df_consolidado_input):
        """Genera reporte completo de validación"""
        all_info = []
        all_info.append("=" * 80)
        all_info.append("REPORTE DE VALIDACIÓN DE CONSOLIDACIÓN - ML")
        all_info.append(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        all_info.append("=" * 80)
        
        df_consolidado = df_consolidado_input
        
        # Ejecutar todas las validaciones
        df_consolidado, ok1 = self.validar_no_perdida_activos()
        _, ok2 = self.validar_consistencia_categorias(df_consolidado)
        _ = self.validar_distribucion_por_proceso(df_consolidado)
        _ = self.validar_mapeo_calidad()
        ok3 = self.validar_sin_categorias_vacias(df_consolidado)
        puntuacion = self.calcular_puntuacion_calidad(df_consolidado)
        
        # Consolidar reporte
        all_info.extend(self.info)
        
        if self.errores:
            all_info.append("\n❌ ERRORES ENCONTRADOS:")
            for error in self.errores:
                all_info.append(f"   {error}")
                
        if self.advertencias:
            all_info.append("\n⚠️ ADVERTENCIAS:")
            for advertencia in self.advertencias:
                all_info.append(f"   {advertencia}")
        
        all_info.append("\n" + "=" * 80)
        all_info.append("RESUMEN FINAL")
        all_info.append("=" * 80)
        
        passed = ok1 and ok2 and ok3
        if passed:
            all_info.append("✅ VALIDACIÓN PASADA - Consolidación lista para aplicar")
        else:
            all_info.append("❌ VALIDACIÓN FALLIDA - Revisar errores antes de aplicar")
            
        return "\n".join(all_info), passed, df_consolidado


def main():
    print("=" * 80)
    print("VALIDACIÓN DE CONSOLIDACIÓN DE CATEGORÍAS - ML")
    print("=" * 80)
    
    print("\n📂 Cargando datos...")
    df_original = pd.read_csv(INPUT_FILE)
    df_mapeo = pd.read_csv(MAPPING_FILE)
    
    print(f"   Dataset original: {len(df_original)} activos")
    print(f"   Mapeo de consolidación: {len(df_mapeo)} fusiones")
    
    print("\n🔍 Ejecutando validaciones...")
    validator = ValidacionConsolidacion(df_original, df_mapeo)
    
    # Primero obtener df_consolidado
    mapeo_dict = dict(zip(
        df_mapeo['categoría_original'],
        df_mapeo['categoría_propuesta']
    ))
    df_consolidado = df_original.copy()
    df_consolidado['categoría_consolidada'] = df_consolidado['Categoría'].map(
        lambda x: mapeo_dict.get(x, x)
    )
    
    reporte, passed, df_validado = validator.generar_reporte(df_consolidado)
    
    print(reporte)
    
    print("\n💾 Guardando reporte...")
    with open(OUTPUT_REPORT, 'w', encoding='utf-8') as f:
        f.write(reporte)
    print(f"   Reporte guardado en: {OUTPUT_REPORT}")
    
    if passed:
        output_validado = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/dataset_consolidado_validado.csv'
        df_validado.to_csv(output_validado, index=False)
        print(f"   Dataset validado guardado en: {output_validado}")
    
    print("\n" + "=" * 80)
    if passed:
        print("✅ VALIDACIÓN COMPLETADA EXITOSAMENTE")
    else:
        print("❌ VALIDACIÓN COMPLETADA CON ERRORES")
    print("=" * 80)
    
    return passed, df_validado


if __name__ == "__main__":
    passed, df_consolidado = main()
