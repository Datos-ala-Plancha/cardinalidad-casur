"""
Data Loaders - Proyecto CARDINALIDAD
====================================
Funciones de carga reusable para datos.
"""

from pathlib import Path
from typing import Optional, List
import pandas as pd
import logging

logger = logging.getLogger(__name__)


class DataLoader:
    def __init__(self, data_path: str):
        self.data_path = Path(data_path)

    def load_csv(self, filename: str) -> pd.DataFrame:
        filepath = self.data_path / filename
        if filepath.exists():
            df = pd.read_csv(filepath)
            logger.info(f"📂 Loaded: {filename} ({len(df)} rows)")
            return df
        else:
            logger.warning(f"⚠️ File not found: {filename}")
            return pd.DataFrame()

    def load_all(self) -> pd.DataFrame:
        csv_files = list(self.data_path.glob("*.csv"))
        if not csv_files:
            logger.warning(f"⚠️ No CSV files found in {self.data_path}")
            return pd.DataFrame()

        if len(csv_files) == 1:
            return self.load_csv(csv_files[0].name)

        all_data = []
        for csv_file in csv_files:
            df = self.load_csv(csv_file.name)
            if not df.empty:
                df["_source_file"] = csv_file.name
                all_data.append(df)

        if all_data:
            return pd.concat(all_data, ignore_index=True)
        return pd.DataFrame()

    def list_files(self) -> List[str]:
        return [f.name for f in self.data_path.glob("*.csv")]


__all__ = ["DataLoader"]
