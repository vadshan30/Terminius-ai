from rich.console import Console
import re

console = Console()

class AIParser:
    """
    Parses natural language commands to identify intent and parameters.
    Current implementation uses Regex (Rule-based). 
    Future versions can use LLMs (OpenAI/Gemini).
    """
    def __init__(self):
        # Define patterns for various intents
        self.patterns = [
            # Master AI Features
            (r"(create|make|generate) smart (doc|document) (.*)", "smart", "smart_doc", "topic"),
            (r"(create|make|generate) smart (sheet|spreadsheet) (.*)", "smart", "smart_sheet", "purpose"),
            (r"(send|compose) smart (email|mail)", "smart", "smart_email", None),
            (r"(build|create) (workflow|pipeline)", "smart", "build_workflow", None),
            (r"(execute|run) (smart|master) (workday|automation)", "smart", "smart_workday", None),

            # Advanced Features
            (r"(daily|morning) (briefing|summary|status)", "briefing", "daily_briefing", None),
            (r"(prepare|setup|get ready for) (next|upcoming) (meeting|event)", "briefing", "prepare_meeting", None),
            (r"(organize|cleanup|sort) (my )?emails", "briefing", "organize_emails", None),
            (r"(send|email) (daily|morning) (mail|email)? ?(summary|digest)", "briefing", "send_digest", None),
            (r"(start|begin|run) (workday|day|automation)", "workflow", "workday_automation", None),
            (r"assistant", "general", "assistant_mode", None),

            # Workflows
            (r"(prepare|setup|create).* (project|workspace) (.*)", "workflow", "project_setup", "project_name"),
            (r"(send|email).* (meeting|event) (summary|notes).* (team|everyone)", "workflow", "meeting_summary", None),

            # Schedule Planner
            (r"(plan|agenda|schedule) (my|for) (tomorrow|today|day)", "calendar", "plan", "date_ref"),

            # Daily Email Scheduler
            (r"(send|schedule).* (daily|email|summary).* at (\d{1,2}:\d{2})", "scheduler", "email_digest", "time"),

            # Calendar - List
            (r"(list|show|get|check|what is on).* (calendar|events|meetings|schedule)", "calendar", "list", None),
            
            # Calendar - Create
            (r"(schedule|set up|create|add).* (meeting|event|appointment) (.*)", "calendar", "create", "details"),
            (r"^schedule (.*)", "calendar", "create", "details"),
            
            # Drive - Files
            (r"(list|show|get).* (files|drive)", "drive", "list", None),
            (r"(upload) (.*)", "drive", "upload", "file_path"),
            
            # Drive - Folders
            (r"(create|make).* (folder|directory) (.*)", "drive", "create-folder", "folder_name"),
            
            # Sheets
            (r"(create|make).* (sheet|spreadsheet) (.*)", "sheets", "create", "title"),
            (r"(add|append).* (row|line) to (.*) (with values|values) (.*)", "sheets", "append", "details"),
            
            # Docs
            (r"(create|make).* (doc|document) (.*)", "docs", "create", "title"),
            (r"(write|append).* to (doc|document) (.*) (content|text) (.*)", "docs", "write", "details"),

            # Forms
            (r"(create|make).* (form|survey) (.*)", "forms", "create", "title"),
            
            # Gmail
            (r"(read|list|show|get).* (\d+) (emails|messages|gmail)", "gmail", "list", "quantity"),
            (r"(read|list|show|get).* (emails|messages|gmail)", "gmail", "list", None),

            # Docs
            (r"(read|show|get).* (doc|document) (.*)", "docs", "get", "document_id"),

            # Forms
            (r"(read|show|get).* (form) (.*)", "forms", "get", "form_id"),
            
            # Greeting
            (r"(hello|hi|hey)", "general", "hello", None),
        ]

    def parse(self, text):
        """
        Extracts service, action, and arguments from text.
        """
        text = text.lower().strip()
        console.print(f"[dim]Parsing: '{text}'[/dim]")

        for pattern, service, action, arg_name in self.patterns:
            match = re.search(pattern, text)
            if match:
                argument = None
                if arg_name:
                    # Extracts the group corresponding to the argument
                    # e.g., "upload file.txt" -> match.group(2) is "file.txt"
                    try:
                        argument = match.group(match.lastindex).strip()
                    except:
                        argument = None
                
                return {
                    "service": service,
                    "action": action,
                    "argument": argument,
                    "confidence": 1.0
                }

        return {"service": "unknown", "action": "unknown", "argument": None, "confidence": 0.0}
