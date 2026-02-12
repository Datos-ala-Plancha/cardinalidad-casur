"""
Configuración Centralizada - Proyecto CARDINALIDAD
================================================
Lector de configuración que unifica acceso a todos los parámetros.
"""

import os
from pathlib import Path
from typing import Any, Dict, Optional
import yaml


class Config:
    _instance = None
    _config: Dict[str, Any] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, config_path: Optional[str] = None):
        if not self._config:
            self.load(config_path)

    def load(self, config_path: Optional[str] = None):
        if config_path is None:
            config_path = Path(__file__).parent.parent / "config.yaml"

        with open(config_path, "r", encoding="utf-8") as f:
            self._config = yaml.safe_load(f)

        self._resolve_paths()

    def _resolve_paths(self):
        base_path = Path(__file__).parent.parent

        for key in ["data", "processed", "raw", "models", "scripts", "app"]:
            if key in self._config.get("paths", {}):
                self._config["paths"][key] = str(base_path / self._config["paths"][key])

    def get(self, key: str, default: Any = None) -> Any:
        keys = key.split(".")
        value = self._config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default

        return value if value is not None else default

    @property
    def paths(self) -> Dict[str, str]:
        return self._config.get("paths", {})

    @property
    def ml(self) -> Dict[str, Any]:
        return self._config.get("ml", {})

    @property
    def app(self) -> Dict[str, Any]:
        return self._config.get("app", {})

    @property
    def logging(self) -> Dict[str, Any]:
        return self._config.get("logging", {})


def get_config(config_path: Optional[str] = None) -> Config:
    return Config(config_path)


__all__ = ["Config", "get_config"]
