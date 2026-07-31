import os
import json
from rich.console import Console

console = Console()

class ConfigManager:
    """
    Singleton for loading and caching configuration from config.json.
    """
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigManager, cls).__new__(cls)
            cls._instance._config = cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            # Silently fallback if it doesn't exist
            return {"use_openai": False}

    def get(self, key, default=None):
        return self._config.get(key, default)

    def get_all(self):
        return self._config

# Global singleton instance
config = ConfigManager()
