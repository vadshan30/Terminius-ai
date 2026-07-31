import json
from rich.console import Console
from core.config import config
from core.state import state

console = Console()

class AIGenerator:
    """
    Centralized utility to call OpenAI (or fallback templates) specifically designed 
    to generate structured outputs for Workspace services.
    """
    def __init__(self):
        self.use_openai = config.get("use_openai", False)
        self.client = state.get_openai_client()
        self.openai_available = self.client is not None
        self.model = config.get("openai_model", "gpt-3.5-turbo")

    def _call_openai(self, system_prompt, user_prompt, max_tokens=1000):
        if not self.openai_available:
            return None
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=max_tokens
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            console.print(f"[yellow]⚠ OpenAI Generation Error: {e}[/yellow]")
            return None

    def generate_doc_content(self, topic):
        """Returns structured text/markdown for a Google Doc."""
        if self.openai_available:
            system_prompt = "You are an expert technical writer and business analyst. Write a professional, highly detailed document based on the user's prompt. Do not use markdown syntax like # or ** as this will be inserted as raw text, but structure it clearly with uppercase headers and clear bullet points."
            result = self._call_openai(system_prompt, f"Generate a document for: {topic}")
            if result:
                return result
        
        # Fallback
        return f"DOCUMENT: {topic.upper()}\n\n1. EXECUTIVE SUMMARY\nThis document outlines the details for {topic}.\n\n2. GOALS\n- Ensure smooth execution.\n- Track progress accurately.\n\n3. ACTION ITEMS\n- Define scope.\n- Allocate resources."

    def generate_sheet_data(self, topic):
        """Returns a 2D array representing rows and columns for a Google Sheet."""
        if self.openai_available:
            system_prompt = "You are a spreadsheet expert. The user will give a topic. Generate a realistic 2D JSON array representing a spreadsheet. The first row should be headers. Include 3-5 rows of sample data. You can include basic spreadsheet formulas in the cells (e.g., =SUM(B2:B5)). Return ONLY the raw JSON array (e.g. [[\"Header1\", \"Header2\"], [\"Val1\", \"Val2\"]]), no markdown blocks."
            result = self._call_openai(system_prompt, f"Generate a spreadsheet for: {topic}")
            if result:
                try:
                    # Strip markdown block if model didn't listen
                    result = result.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
                    
                    data = json.loads(result)
                    if isinstance(data, list) and len(data) > 0 and isinstance(data[0], list):
                        return data
                except Exception as e:
                    console.print(f"[yellow]⚠ Failed to parse OpenAI sheet data: {e}[/yellow]")
        
        # Fallback
        return [
            ["ID", "Name", "Category", "Status", "Notes"],
            ["1", f"Sample Item 1 for {topic}", "General", "Pending", ""],
            ["2", f"Sample Item 2 for {topic}", "General", "Active", ""]
        ]

    def generate_form_schema(self, topic):
        """Returns a JSON representation of questions for Google Forms."""
        if self.openai_available:
            system_prompt = "You are an expert survey designer. The user gives a topic. Generate a JSON array of questions. Each question must be an object with 'title' (string) and 'type' (string: 'text', 'scale', 'multiple_choice'). If multiple_choice, provide 'options' (array of strings). Return ONLY the raw JSON array."
            result = self._call_openai(system_prompt, f"Generate form questions for: {topic}")
            if result:
                try:
                    result = result.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
                        
                    data = json.loads(result)
                    if isinstance(data, list):
                        return data
                except Exception as e:
                    console.print(f"[yellow]⚠ Failed to parse OpenAI form schema: {e}[/yellow]")
        
        # Fallback
        return [
            {"title": "What is your name?", "type": "text"},
            {"title": f"How relevant is {topic} to you?", "type": "scale"},
            {"title": "Any additional feedback?", "type": "text"}
        ]

    def generate_email_draft(self, topic):
        """Returns subject and body for an email."""
        if self.openai_available:
            system_prompt = "You are a professional email assistant. The user provides a topic. Generate a JSON object with 'subject' (string) and 'body' (string). The body should be ready to send. Return ONLY the raw JSON object."
            result = self._call_openai(system_prompt, f"Generate an email for: {topic}")
            if result:
                try:
                    result = result.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
                        
                    data = json.loads(result)
                    if "subject" in data and "body" in data:
                        return data
                except Exception:
                    pass
        
        # Fallback
        return {
            "subject": f"Regarding: {topic}",
            "body": f"Hello,\n\nI am reaching out regarding {topic}.\n\nPlease let me know if you need any further information.\n\nBest regards,\nTerminus AI"
        }
