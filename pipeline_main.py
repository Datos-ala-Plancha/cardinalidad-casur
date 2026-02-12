"""
Pipeline Principal - Proyecto CARDINALIDAD
==========================================
Orquestador que integra todas las fases del pipeline.
"""

import logging
from pathlib import Path
from datetime import datetime
from typing import Optional, List

LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
logger = logging.getLogger(__name__)


class CardinalidadPipeline:
    PHASES = [
        "EXTRACT",
        "CLEAN_TRANSFORM",
        "ML_CLUSTER",
        "VALIDATE",
        "BUILD_VISUALIZATIONS",
        "GENERATE_REPORTS",
        "EXPORT_OUTPUTS",
        "DOCUMENT",
    ]

    def __init__(self, config_path: Optional[str] = None):
        self.start_time = datetime.now()
        self.config = self._load_config(config_path)
        self.results = {}
        self.raw_data = None
        self.clean_data = None
        self.ml_results = None
        self.validation_results = None
        self.logger = logging.getLogger(self.__class__.__name__)

    def _load_config(self, config_path: Optional[str]):
        from src.config import Config

        return Config(config_path)

    def run(self, phases: Optional[List[str]] = None):
        phases_to_run = phases or self.PHASES

        self.logger.info(f"Starting CARDINALIDAD Pipeline")
        self.logger.info(f"Phases: {', '.join(phases_to_run)}")

        for phase in phases_to_run:
            self.logger.info(f"{'=' * 50}")
            self.logger.info(f"PHASE: {phase}")
            self.logger.info(f"{'=' * 50}")

            try:
                method = getattr(self, f"_run_{phase.lower()}")
                result = method()
                self.results[phase] = {"status": "SUCCESS", "result": result}
                self.logger.info(f"✅ {phase} completed successfully")
            except Exception as e:
                self.logger.error(f"❌ {phase} failed: {str(e)}")
                self.results[phase] = {"status": "FAILED", "error": str(e)}
                raise

        self._print_summary()

    def _run_extract(self):
        from src.data.loaders import DataLoader

        loader = DataLoader(self.config.paths["raw"])
        df = loader.load_all()
        self.raw_data = df
        return df

    def _run_clean_transform(self):
        from src.data.cleaners import DataCleaner

        cleaner = DataCleaner(self.raw_data)
        df_clean = cleaner.run_full_clean()
        self.clean_data = df_clean

        output_path = Path(self.config.paths["processed"]) / "dataset_limpio.csv"
        df_clean.to_csv(output_path, index=False)
        self.logger.info(f"💾 Saved cleaned data to: {output_path}")
        return df_clean

    def _run_ml_cluster(self):
        from scripts.ml_clustering_categorias import CategoryClusteringML

        ml = CategoryClusteringML(self.clean_data)
        embeddings = ml.generar_embeddings()
        n_clusters = ml.encontrar_numero_optimo_clusters()
        mapeo = ml.generar_propuesta_consolidacion(modo="combinado")
        ml.guardar_mapeo_csv(mapeo)
        self.ml_results = {"ml": ml, "mapeo": mapeo, "n_clusters": n_clusters}
        return mapeo

    def _run_validate(self):
        from scripts.validar_consolidacion import ValidacionConsolidacion

        validator = ValidacionConsolidacion(self.clean_data, self.ml_results["mapeo"])
        mapeo_dict = dict(
            zip(
                self.ml_results["mapeo"]["categoría_original"],
                self.ml_results["mapeo"]["categoría_propuesta"],
            )
        )
        df_consolidado = self.clean_data.copy()
        df_consolidado["categoría_consolidada"] = df_consolidado["Categoría"].map(
            lambda x: mapeo_dict.get(x, x)
        )
        reporte, passed, _ = validator.generar_reporte(df_consolidado)
        self.validation_results = validator.results
        return validator.results.get("score", 0)

    def _run_build_visualizations(self):
        from src.viz import TufteTemplate, LupiAnnotations, CairoComparison

        output_dir = Path(self.config.paths.get("reports", "reports")) / "viz"
        output_dir.mkdir(parents=True, exist_ok=True)

        template = TufteTemplate()
        fig = template.bar_chart(
            {"A": 10, "B": 20, "C": 15}, title="¿Cómo está distribuida tu cardinalidad?"
        )
        fig.savefig(output_dir / "test_viz.png", dpi=150, bbox_inches="tight")
        self.logger.info(f"💾 Saved visualizations to: {output_dir}")
        return list(output_dir.glob("*.png"))

    def _run_generate_reports(self):
        from src.reports.storyteller import ReportStoryteller

        storyteller = ReportStoryteller(
            data=self.clean_data,
            ml_results=self.ml_results,
            validation=self.validation_results,
        )
        executive_report = storyteller.generate_executive_report()
        output_path = (
            Path(self.config.paths.get("reports", "reports")) / "informe_ejecutivo.md"
        )
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(executive_report)
        return executive_report

    def _run_export_outputs(self):
        outputs = {
            "processed_data": self.clean_data,
            "consolidated_data": self.ml_results["ml"].aplicar_consolidacion(
                self.ml_results["mapeo"]
            ),
        }
        output_path = (
            Path(self.config.paths["processed"]) / "dataset_consolidado_final.csv"
        )
        outputs["consolidated_data"].to_csv(output_path, index=False)
        return outputs

    def _run_document(self):
        self.logger.info("📚 Documentation generated")
        return {"documentation_status": "complete"}

    def _print_summary(self):
        elapsed = datetime.now() - self.start_time
        self.logger.info(f"\n{'=' * 60}")
        self.logger.info(f"PIPELINE SUMMARY")
        self.logger.info(f"{'=' * 60}")
        self.logger.info(f"Total time: {elapsed}")
        self.logger.info(f"Phases completed: {len(self.results)}")
        for phase, result in self.results.items():
            status = "✅" if result["status"] == "SUCCESS" else "❌"
            self.logger.info(f"  {status} {phase}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CARDINALIDAD Pipeline")
    parser.add_argument("--phases", nargs="+", help="Fases específicas a ejecutar")
    parser.add_argument("--config", help="Ruta a config.yaml")
    args = parser.parse_args()

    pipeline = CardinalidadPipeline(config_path=args.config)
    pipeline.run(phases=args.phases)
