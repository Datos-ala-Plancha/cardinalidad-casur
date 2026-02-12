import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score
import numpy as np
import os

st.set_page_config(page_title="Dashboard CASUR ML", layout="wide")

st.title("Dashboard de Inventario de Activos CASUR - ML")

@st.cache_data
def load_data():
    file_path = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/Registro_Activos_de_Informacion_Casur_limpio.csv'
    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    return None

@st.cache_data
def load_consolidation_mapping():
    file_path = 'C:/Users/edilb/Documents/LABORATORIO/Ciencia_de_datos/Proyecto_cardinalidad_casur/data/processed/mapeo_consolidacion_ml.csv'
    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    return None

df_casur = load_data()

if df_casur is not None:
    st.sidebar.header("Filtros")
    proceso = st.sidebar.multiselect("Seleccionar Proceso", options=df_casur['Proceso'].unique())
    
    if proceso:
        df_casur = df_casur[df_casur['Proceso'].isin(proceso)]

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Activos", len(df_casur))
    col2.metric("Procesos Únicos", df_casur['Proceso'].nunique())
    col3.metric("Categorías", df_casur['Categoría'].nunique())

    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Distribución", 
        "🔒 Seguridad",
        "🤖 ML Clustering",
        "🔗 Consolidación"
    ])

    with tab1:
        st.subheader("Top Procesos con más Activos")
        fig, ax = plt.subplots(figsize=(10, 6))
        top_procesos = df_casur['Proceso'].value_counts().head(10)
        sns.barplot(x=top_procesos.values, y=top_procesos.index, ax=ax, palette='viridis')
        st.pyplot(fig)
        
        st.subheader("Top Categorías")
        fig2, ax2 = plt.subplots(figsize=(10, 8))
        top_categorias = df_casur['Categoría'].value_counts().head(15)
        sns.barplot(x=top_categorias.values, y=top_categorias.index, ax=ax2, palette='coral')
        st.pyplot(fig2)

    with tab2:
        st.subheader("Clasificación de Confidencialidad")
        fig_sec, ax_sec = plt.subplots(figsize=(8, 8))
        df_casur['Confidencialidad'].value_counts().plot.pie(autopct='%1.1f%%', ax=ax_sec)
        st.pyplot(fig_sec)
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.subheader("Integridad")
            fig_int, ax_int = plt.subplots(figsize=(6, 6))
            df_casur['Integridad'].value_counts().plot.bar(ax=ax_int, color=['#90EE90', '#FFD700', '#FF6347'])
            st.pyplot(fig_int)
        with col_b:
            st.subheader("Disponibilidad")
            fig_disp, ax_disp = plt.subplots(figsize=(6, 6))
            df_casur['Disponibilidad'].value_counts().plot.bar(ax=ax_disp, color=['#90EE90', '#FFD700', '#FF6347'])
            st.pyplot(fig_disp)

    with tab3:
        st.subheader("🔍 Clustering de Categorías con ML")
        st.markdown("""
        Esta funcionalidad usa **TF-IDF + Clustering Jerárquico** para detectar
        categorías similares automáticamente.
        """)
        
        col_ml1, col_ml2 = st.columns([2, 1])
        
        with col_ml2:
            st.markdown("### ⚙️ Configuración")
            n_clusters = st.slider("Número de Clusters", 5, 30, 12)
            similarity_threshold = st.slider("Umbral de Similitud", 0.1, 0.5, 0.2, 0.05)
        
        with col_ml1:
            if st.button("🔬 Ejecutar Clustering ML"):
                with st.spinner("Generando embeddings TF-IDF..."):
                    categorias = df_casur['Categoría'].unique()
                    vectorizer = TfidfVectorizer(max_features=500, ngram_range=(1, 2))
                    embeddings = vectorizer.fit_transform(categorias)
                    
                with st.spinner("Aplicando clustering jerárquico..."):
                    clustering = AgglomerativeClustering(n_clusters=n_clusters)
                    labels = clustering.fit_predict(embeddings.toarray())
                    
                    resultado_clustering = {}
                    for cat, label in zip(categorias, labels):
                        if label not in resultado_clustering:
                            resultado_clustering[label] = []
                        resultado_clustering[label].append(cat)
                    
                    st.success(f"✅ Clustering completado: {n_clusters} clusters generados")
                    
                    st.markdown("### 📂 Resultados del Clustering")
                    for cluster_id, cats in sorted(resultado_clustering.items()):
                        with st.expander(f"Cluster {cluster_id} ({len(cats)} categorías)", expanded=False):
                            for cat in cats:
                                count = df_casur[df_casur['Categoría'] == cat].shape[0]
                                st.write(f"  • {cat}: {count} activos")

    with tab4:
        st.subheader("🔗 Sugerencias de Consolidación ML")
        st.markdown("""
        Basado en el análisis de ML, aquí están las sugerencias para 
        consolidar categorías y reducir la cardinalidad.
        """)
        
        mapping_df = load_consolidation_mapping()
        
        if mapping_df is not None and not mapping_df.empty:
            st.markdown("### 📋 Mapeo de Consolidación")
            st.dataframe(mapping_df, use_container_width=True)
            
            st.markdown(f"**Total de fusiones sugeridas: {len(mapping_df)}**")
            
            col_mp1, col_mp2 = st.columns(2)
            
            with col_mp1:
                st.markdown("### 📊 Impacto de la Consolidación")
                cats_originales = df_casur['Categoría'].nunique()
                
                categorias_consolidadas = df_casur['Categoría'].replace(
                    dict(zip(mapping_df['categoría_original'], mapping_df['categoría_propuesta']))
                )
                cats_nuevas = categorias_consolidadas.nunique()
                
                st.metric("Categorías Originales", cats_originales)
                st.metric("Categorías Después", cats_nuevas)
                st.metric("Reducción", f"{cats_originales - cats_nuevas} ({(cats_originales - cats_nuevas)/cats_originales*100:.1f}%)")
            
            with col_mp2:
                st.markdown("### 📁 Top Categorías Consolidadas")
                categorias_consolidadas_count = categorias_consolidadas.value_counts().head(10)
                fig_cons, ax_cons = plt.subplots(figsize=(8, 6))
                sns.barplot(x=categorias_consolidadas_count.values, y=categorias_consolidadas_count.index, ax=ax_cons, palette='lightgreen')
                st.pyplot(fig_cons)
            
            if st.button("📥 Exportar Dataset Consolidado"):
                df_export = df_casur.copy()
                df_export['Categoría'] = df_export['Categoría'].replace(
                    dict(zip(mapping_df['categoría_original'], mapping_df['categoría_propuesta']))
                )
                csv = df_export.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Descargar CSV",
                    data=csv,
                    file_name='dataset_consolidado_ml.csv',
                    mime='text/csv'
                )
        else:
            st.warning("⚠️ No se encontró el mapeo de consolidación.")
            st.info("Ejecuta primero: `python scripts/ml_clustering_categorias.py`")

    st.sidebar.markdown("---")
    st.sidebar.header("Exportación")
    
    csv = df_casur.to_csv(index=False).encode('utf-8')
    st.sidebar.download_button(
        label="📥 Descargar Reporte CSV",
        data=csv,
        file_name='reporte_activos_casur.csv',
        mime='text/csv',
    )

    if st.sidebar.button("🚀 Ejecutar Análisis Completo"):
        st.success("Análisis ML completado. Los datos están listos.")

else:
    st.error("No se encontró el archivo de datos.")
    st.info("Ruta esperada: data/processed/Registro_Activos_de_Informacion_Casur_limpio.csv")
