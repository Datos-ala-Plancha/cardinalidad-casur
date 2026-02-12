"""
ML Clustering de Categorías - CASUR
====================================
Script para detectar categorías similares automáticamente usando Machine Learning.

Aplicaciones:
1. Detectar categorías duplicadas o similares
2. Sugerir consolidaciones automáticas
3. Generar propuesta de catálogo maestro
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

# ============================================
# CONFIGURACIÓN (RUTAS ABSOLUTAS)
# ============================================
INPUT_FILE = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/Registro_Activos_de_Informacion_Casur_limpio.csv'
OUTPUT_MAPPING = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/mapeo_consolidacion_ml.csv'
OUTPUT_REPORT = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/informe_consolidacion_ml.txt'

# ============================================
# CLASE PRINCIPAL
# ============================================
class CategoryClusteringML:
    def __init__(self, df):
        self.df = df.copy()
        self.categorias_count = df['Categoría'].value_counts()
        self.vectorizer = TfidfVectorizer(
            max_features=500,
            ngram_range=(1, 2),
            stop_words=None
        )
        self.embeddings = None
        self.sugerencias_consolidacion = {}
        
    def generar_embeddings(self):
        """Genera vectores TF-IDF para cada categoría única"""
        categorias_unicas = self.categorias_count.index.tolist()
        self.embeddings = self.vectorizer.fit_transform(categorias_unicas)
        print(f"✅ Embeddings generados: {self.embeddings.shape}")
        return self.embeddings
    
    def encontrar_numero_optimo_clusters(self, max_clusters=30):
        """Encuentra el número óptimo de clusters usando silhouette score"""
        if self.embeddings is None:
            self.generar_embeddings()
            
        silhouette_scores = []
        range_n_clusters = range(5, min(max_clusters, len(self.categorias_count)))
        
        for n_clusters in range_n_clusters:
            clustering = AgglomerativeClustering(n_clusters=n_clusters)
            labels = clustering.fit_predict(self.embeddings.toarray())
            score = silhouette_score(self.embeddings.toarray(), labels)
            silhouette_scores.append(score)
            
        mejor_idx = np.argmax(silhouette_scores)
        mejor_n_clusters = list(range_n_clusters)[mejor_idx]
        
        print(f"📊 Mejor número de clusters: {mejor_n_clusters} (silhouette: {silhouette_scores[mejor_idx]:.3f})")
        return mejor_n_clusters
    
    def clustering_jerarquico(self, n_clusters=15):
        """Aplica clustering jerárquico a las categorías"""
        if self.embeddings is None:
            self.generar_embeddings()
            
        clustering = AgglomerativeClustering(n_clusters=n_clusters)
        labels = clustering.fit_predict(self.embeddings.toarray())
        
        categorias = self.categorias_count.index.tolist()
        resultado = {}
        
        for cat, label in zip(categorias, labels):
            if label not in resultado:
                resultado[label] = []
            resultado[label].append(cat)
            
        return resultado
    
    def detectar_similitud_por_palabras(self, umbral=0.3):
        """
        Detecta categorías similares basadas en palabras clave comunes.
        Retorna pares de categorías que podrían fusionarse.
        """
        if self.embeddings is None:
            self.generar_embeddings()
            
        categorias = self.categorias_count.index.tolist()
        similitudes = []
        
        for i, cat1 in enumerate(categorias):
            for j, cat2 in enumerate(categorias):
                if i < j:
                    # Calcular similaridad por palabras comunes
                    palabras1 = set(cat1.lower().split())
                    palabras2 = set(cat2.lower().split())
                    
                    if palabras1 & palabras2:
                        interseccion = len(palabras1 & palabras2)
                        union = len(palabras1 | palabras2)
                        jaccard = interseccion / union if union > 0 else 0
                        
                        if jaccard >= umbral:
                            similitudes.append({
                                'categoria_1': cat1,
                                'categoria_2': cat2,
                                'jaccard': jaccard,
                                'activos_1': self.categorias_count[cat1],
                                'activos_2': self.categorias_count[cat2]
                            })
        
        return sorted(similitudes, key=lambda x: x['jaccard'], reverse=True)
    
    def detectar_duplicados_exactos(self):
        """Detecta categorías que son duplicados exactos (singular/plural)"""
        categorias = self.categorias_count.index.tolist()
        duplicados = []
        
        for i, cat1 in enumerate(categorias):
            for cat2 in categorias[i+1:]:
                # Normalizar: lowercase, sin acentos, singular vs plural
                norm1 = cat1.lower().strip()
                norm2 = cat2.lower().strip()
                
                # Verificar si son iguales sin plural
                if norm1.rstrip('s') == norm2.rstrip('s') or \
                   norm1.rstrip('es') == norm2.rstrip('es'):
                    duplicados.append({
                        'categoria_1': cat1,
                        'categoria_2': cat2,
                        'activos_1': self.categorias_count[cat1],
                        'activos_2': self.categorias_count[cat2],
                        'total_activos': self.categorias_count[cat1] + self.categorias_count[cat2]
                    })
        
        return sorted(duplicados, key=lambda x: x['total_activos'], reverse=True)
    
    def generar_propuesta_consolidacion(self, modo='combinado'):
        """
        Genera propuesta de consolidación basada en:
        - modo='duplicados': Solo detecta duplicados exactos
        - modo='similitud': Usa similaridad de palabras
        - modo='combinado': Combina ambos métodos
        """
        mapeo = {}
        
        if modo in ['duplicados', 'combinado']:
            duplicados = self.detectar_duplicados_exactos()
            for dup in duplicados:
                # Conservar la categoría con más activos
                if dup['activos_1'] >= dup['activos_2']:
                    mapeo[dup['categoria_2']] = dup['categoria_1']
                else:
                    mapeo[dup['categoria_1']] = dup['categoria_2']
        
        if modo in ['similitud', 'combinado']:
            similitudes = self.detectar_similitud_por_palabras(umbral=0.2)
            # Tomar solo las más significativas
            for sim in similitudes[:20]:  # Top 20
                if sim['categoria_1'] not in mapeo and sim['categoria_2'] not in mapeo:
                    # Sugerir fusión a la categoría con más activos
                    if sim['activos_1'] >= sim['activos_2']:
                        mapeo[sim['categoria_2']] = sim['categoria_1']
                    else:
                        mapeo[sim['categoria_1']] = sim['categoria_2']
        
        self.sugerencias_consolidacion = mapeo
        return mapeo
    
    def aplicar_consolidacion(self, mapeo=None):
        """Aplica la consolidación propuesta al dataset"""
        if mapeo is None:
            mapeo = self.sugerencias_consolidacion
            
        df_consolidado = self.df.copy()
        df_consolidado['Categoría_Consolidada'] = df_consolidado['Categoría'].map(
            lambda x: mapeo.get(x, x)
        )
        
        return df_consolidado
    
    def generar_reporte_consolidacion(self, mapeo=None):
        """Genera reporte detallado de la consolidación"""
        if mapeo is None:
            mapeo = self.sugerencias_consolidacion
            
        df_consolidado = self.aplicar_consolidacion(mapeo)
        
        categorias_originales = self.df['Categoría'].nunique()
        categorias_nuevas = df_consolidado['Categoría_Consolidada'].nunique()
        
        reporte = []
        reporte.append("=" * 80)
        reporte.append("REPORTE DE CONSOLIDACIÓN DE CATEGORÍAS - ML")
        reporte.append("=" * 80)
        reporte.append(f"\n📊 RESUMEN:")
        reporte.append(f"   Categorías originales: {categorias_originales}")
        reporte.append(f"   Categorías nuevas: {categorias_nuevas}")
        reporte.append(f"   Reducción: {categorias_originales - categorias_nuevas} ({((categorias_originales - categorias_nuevas)/categorias_originales)*100:.1f}%)")
        
        reporte.append(f"\n📋 SUGERENCIAS DE CONSOLIDACIÓN ({len(mapeo)} categorías a fusionar):")
        reporte.append("-" * 80)
        
        for cat_origen, cat_destino in sorted(mapeo.items()):
            activos_origen = self.categorias_count.get(cat_origen, 0)
            reporte.append(f"   • {cat_origen} → {cat_destino} ({activos_origen} activos)")
        
        # Top 15 categorías después de consolidación
        reporte.append(f"\n📈 TOP 15 CATEGORÍAS DESPUÉS DE CONSOLIDACIÓN:")
        reporte.append("-" * 80)
        categorias_consolidadas = df_consolidado['Categoría_Consolidada'].value_counts()
        for i, (cat, count) in enumerate(categorias_consolidadas.head(15).items(), 1):
            pct = count / len(df_consolidado) * 100
            reporte.append(f"   {i:2d}. {cat}: {count} ({pct:.1f}%)")
        
        return "\n".join(reporte)
    
    def guardar_mapeo_csv(self, mapeo=None, filepath=None):
        """Guarda el mapeo de consolidación en CSV"""
        if mapeo is None:
            mapeo = self.sugerencias_consolidacion
            
        data = [
            {'categoría_original': orig, 'categoría_propuesta': dest}
            for orig, dest in mapeo.items()
        ]
        
        df_mapeo = pd.DataFrame(data)
        df_mapeo = df_mapeo.sort_values('categoría_propuesta')
        
        filepath = filepath or OUTPUT_MAPPING
        df_mapeo.to_csv(filepath, index=False)
        
        print(f"✅ Mapeo guardado en: {filepath}")
        return df_mapeo
    
    def guardar_reporte_txt(self, reporte, filepath=None):
        """Guarda el reporte en archivo de texto"""
        filepath = filepath or OUTPUT_REPORT
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(reporte)
        print(f"✅ Reporte guardado en: {filepath}")


# ============================================
# FUNCIÓN PRINCIPAL
# ============================================
def main():
    print("=" * 80)
    print("ML CLUSTERING DE CATEGORÍAS - CASUR")
    print("=" * 80)
    
    # Cargar datos
    print("\n📂 Cargando datos...")
    df = pd.read_csv(INPUT_FILE)
    print(f"   Dataset: {len(df)} activos, {df['Categoría'].nunique()} categorías")
    
    # Inicializar ML
    ml = CategoryClusteringML(df)
    
    # Generar embeddings
    print("\n🔤 Generando embeddings TF-IDF...")
    ml.generar_embeddings()
    
    # Encontrar número óptimo de clusters
    print("\n🎯 Buscando número óptimo de clusters...")
    mejor_n = ml.encontrar_numero_optimo_clusters()
    
    # Generar propuesta de consolidación
    print("\n📋 Generando propuesta de consolidación...")
    mapeo = ml.generar_propuesta_consolidacion(modo='combinado')
    print(f"   Sugerencias generadas: {len(mapeo)} fusiones")
    
    # Generar reporte
    reporte = ml.generar_reporte_consolidacion(mapeo)
    print(reporte)
    
    # Guardar resultados
    print("\n💾 Guardando resultados...")
    ml.guardar_mapeo_csv(mapeo)
    ml.guardar_reporte_txt(reporte)
    
    # Guardar dataset consolidado
    df_consolidado = ml.aplicar_consolidacion(mapeo)
    output_consolidado = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/dataset_consolidado_ml.csv'
    df_consolidado.to_csv(output_consolidado, index=False)
    print(f"✅ Dataset consolidado guardado en: {output_consolidado}")
    
    print("\n" + "=" * 80)
    print("✅ PROCESO COMPLETADO")
    print("=" * 80)
    
    return ml, mapeo, df_consolidado


if __name__ == "__main__":
    ml, mapeo, df_consolidado = main()
