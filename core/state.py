import os
from core.config import config
from rich.console import Console

console = Console()

class StateManager:
    """
    Singleton for managing reusable API clients and global state.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(StateManager, cls).__new__(cls)
            cls._instance.openai_client = None
            cls._instance.gemini_client = None
            cls._instance.google_creds = None
            cls._instance.google_services = {} # Cache built Google Services
        return cls._instance

    def get_openai_client(self):
        if self.openai_client is None:
            use_openai = config.get("use_openai", False)
            if use_openai:
                try:
                    import openai
                    api_key = os.environ.get("OPENAI_API_KEY") or config.get("openai_api_key", "")
                    base_url = os.environ.get("OPENAI_BASE_URL") or config.get("openai_base_url")
                    if api_key:
                        if base_url:
                            self.openai_client = openai.OpenAI(api_key=api_key, base_url=base_url)
                        else:
                            self.openai_client = openai.OpenAI(api_key=api_key)
                except Exception:
                    pass
        return self.openai_client

    def get_gemini_client(self):
        if self.gemini_client is None:
            provider = config.get("provider", "openai")
            if provider == "gemini":
                try:
                    from google import genai
                    api_key = config.get("gemini_api_key", "")
                    if api_key:
                        self.gemini_client = genai.Client(api_key=api_key)
                except Exception:
                    pass
        return self.gemini_client

    def get_google_service(self, service_name, version):
        """
        Builds and caches Google API service clients to reuse Keep-Alive HTTP connections.
        """
        cache_key = f"{service_name}_{version}"
        if cache_key not in self.google_services:
            from googleapiclient.discovery import build
            if self.google_creds:
                self.google_services[cache_key] = build(service_name, version, credentials=self.google_creds)
        return self.google_services.get(cache_key)

# Global state instance
state = StateManager()
