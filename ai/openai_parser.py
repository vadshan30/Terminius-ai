import json
import os
import threading
from rich.console import Console
from core.config import config
from core.state import state

console = Console()

class OpenAIParser:
    """
    Optimized parser using OpenAI API for natural language understanding.
    Features: Intent caching, client reuse, prompt optimization.
    """
    _cache_file = ".intent_cache.json"
    _intent_cache = None

    def __init__(self):
        self.use_openai = config.get("use_openai", False)
        self.client = state.get_openai_client()
        self.openai_available = self.client is not None
        self.model = config.get("openai_model", "gpt-3.5-turbo")
        self._load_cache()

    def _load_cache(self):
        if OpenAIParser._intent_cache is None:
            try:
                if os.path.exists(self._cache_file):
                    with open(self._cache_file, 'r') as f:
                        OpenAIParser._intent_cache = json.load(f)
                else:
                    OpenAIParser._intent_cache = {}
            except Exception:
                OpenAIParser._intent_cache = {}

    def _save_cache_bg(self):
        """Saves cache in a background thread to avoid blocking execution."""
        def save():
            try:
                with open(self._cache_file, 'w') as f:
                    json.dump(OpenAIParser._intent_cache, f)
            except Exception:
                pass
        threading.Thread(target=save, daemon=True).start()

    def parse(self, user_input):
        """
        Parse user input using OpenAI API.
        Returns structured intent: {service, action, argument, confidence}
        """
        if not self.openai_available:
            return None  # Will fall back to regex parser
            
        # 1. Check Intent Cache
        cache_key = user_input.strip().lower()
        if cache_key in self._intent_cache:
            return self._intent_cache[cache_key]
        
        try:
            # 2. Optimized concise prompt
            system_prompt = (
                "You are an intent classifier. Return ONLY JSON:\n"
                '{"service": "calendar|drive|gmail|docs|sheets|forms|smart|briefing|workflow|scheduler|general", '
                '"action": "list|create|upload|plan|smart_create|draft|reply|archive|find|find_free_time|cancel|reschedule|create_recurring|orchestrate|productivity", '
                '"argument": "extracted query or null", "confidence": 1.0}\n'
                'Example: "tomorrow meeting" -> {"service":"calendar","action":"list","argument":null,"confidence":1.0}'
            )

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_input}
                ],
                temperature=0.1, # lower temp for faster, deterministic classification
                max_tokens=100
            )
            
            result_text = response.choices[0].message.content.strip()
            
            # Robust JSON parsing: remove markdown code block backticks if present
            result_text = result_text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            
            # Parse JSON response
            result = json.loads(result_text)
            
            # Validate result
            if all(k in result for k in ["service", "action", "confidence"]):
                # 3. Cache the intent
                self._intent_cache[cache_key] = result
                self._save_cache_bg()
                
                return result
            else:
                console.print("[yellow]⚠ Invalid OpenAI response format[/yellow]")
                return None
                
        except json.JSONDecodeError:
            console.print(f"[yellow]⚠ OpenAI returned invalid JSON: {result_text}[/yellow]")
            return None
        except Exception as e:
            console.print(f"[yellow]⚠ OpenAI API error: {e}[/yellow]")
            return None
