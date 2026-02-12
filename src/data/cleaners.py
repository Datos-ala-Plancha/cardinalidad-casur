"""
Data Cleaners - Proyecto CARDINALIDAD
=====================================
Funciones de limpieza y transformación de datos.
"""

from typing import Optional
import pandas as pd
import logging

logger = logging.getLogger(__name__)


class DataCleaner:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.errors = []
        self.warnings = []

    def run_full_clean(self) -> pd.DataFrame:
        self.df = self._remove_duplicates()
        self.df = self._standardize_columns()
        self.df = self._handle_missing_values()
        self.df = self._validate_data_types()
        logger.info(f"✅ Cleaning complete: {len(self.df)} rows")
        return self.df

    def _remove_duplicates(self) -> pd.DataFrame:
        initial_len = len(self.df)
        self.df = self.df.drop_duplicates()
        removed = initial_len - len(self.df)
        if removed > 0:
            logger.info(f"🗑️ Removed {removed} duplicate rows")
        return self.df

    def _standardize_columns(self) -> pd.DataFrame:
        self.df.columns = [c.strip().lower().replace(" ", "_") for c in self.df.columns]
        return self.df

    def _handle_missing_values(self) -> pd.DataFrame:
        missing = self.df.isnull().sum()
        if missing.sum() > 0:
            logger.warning(f"⚠️ Missing values:\n{missing[missing > 0]}")
        return self.df

    def _validate_data_types(self) -> pd.DataFrame:
        return self.df


__all__ = ["DataCleaner"]
