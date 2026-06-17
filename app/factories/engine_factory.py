# factories/engine_factory.py

from app.engines.ghs_engine import GHSEngine
from app.engines.yaml_engine import YamlEngine


class EngineFactory:

    @staticmethod
    def get_ghs_engine():
        return GHSEngine()

    @staticmethod
    def get_yaml_engine():
        return YamlEngine()