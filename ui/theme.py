from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box
from rich.console import Group
from rich.align import Align

console = Console()

class Theme:
    """
    Centralized theme management matching the user's preferred Blue/Green/Magenta aesthetic.
    """
    # Colors validating the user's screenshot
    COLOR_BORDER = "bright_blue"
    COLOR_TITLE_ACTIVE = "bold green"
    COLOR_TABLE_HEADER = "magenta"
    COLOR_COMMAND = "green"
    COLOR_SERVICE = "cyan"
    COLOR_TIP = "italic yellow"

    @staticmethod
    def print_welcome():
        """
        Prints the dashboard in the specific visual style requested.
        """
        ascii_art = """[bold cyan]╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║   ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗██╗   ██╗███████╗         ║
║   ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██║   ██║██╔════╝         ║
║      ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║██║   ██║███████╗         ║
║      ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██║   ██║╚════██║         ║
║      ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║╚██████╔╝███████║         ║
║      ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝         ║
║                                                                              ║
║                         TERMINUS AI                                          ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝[/bold cyan]

[bold white]AI-powered Google Workspace Command Line Assistant[/bold white]

Automate Gmail, Google Calendar, Drive, Docs, Sheets and Forms
using Natural Language powered by OpenAI GPT and Google APIs.

[bold green]✔[/bold green] Gmail Automation
[bold green]✔[/bold green] Calendar Management
[bold green]✔[/bold green] Google Docs AI Generation
[bold green]✔[/bold green] Smart Spreadsheet Creation
[bold green]✔[/bold green] Google Forms Builder
[bold green]✔[/bold green] Drive File Management
[bold green]✔[/bold green] Multi-Service Workflows
[bold green]✔[/bold green] OAuth 2.0 Secure Authentication

[bold blue]Version :[/bold blue] 2.0
[bold blue]Status  :[/bold blue] [bold green]Ready[/bold green]

[dim]──────────────────────────────────────────────────────────────────────────────[/dim]
Type one of the following:

  [bold green]terminus run "<instruction>"[/bold green]      Execute an AI command
  [bold cyan]terminus help[/bold cyan]                     Show all supported commands
  [bold cyan]terminus examples[/bold cyan]                 View example workflows
  [bold cyan]terminus version[/bold cyan]                  Show version information
  [bold cyan]terminus about[/bold cyan]                    About Terminus AI

[bold]Example:[/bold]
  terminus run "plan my tomorrow"

[dim]──────────────────────────────────────────────────────────────────────────────[/dim]
"""
        console.print(ascii_art)

    @staticmethod
    def print_help():
        help_text = """[bold cyan]==========================
      TERMINUS AI HELP
==========================[/bold cyan]

[bold]Available Services[/bold]

1. Gmail
2. Calendar
3. Google Docs
4. Google Sheets
5. Google Forms
6. Google Drive
7. AI Productivity
8. Workflow Automation

Run

[bold green]terminus examples[/bold green]

to view sample commands.
"""
        console.print(help_text)

    @staticmethod
    def print_examples():
        examples_text = """[bold cyan]==========================
    TERMINUS AI EXAMPLES
==========================[/bold cyan]

[bold]GMAIL[/bold]

[green]terminus run "read my emails"[/green]
[green]terminus run "draft apology email"[/green]
[green]terminus run "reply to latest email"[/green]

[dim]-------------------------------------[/dim]

[bold]CALENDAR[/bold]

[green]terminus run "show my meetings"[/green]
[green]terminus run "schedule project review tomorrow at 2 PM"[/green]

[dim]-------------------------------------[/dim]

[bold]GOOGLE DOCS[/bold]

[green]terminus run "create software design document"[/green]
[green]terminus run "generate meeting minutes"[/green]

[dim]-------------------------------------[/dim]

[bold]GOOGLE SHEETS[/bold]

[green]terminus run "create expense tracker"[/green]
[green]terminus run "create internship tracker"[/green]

[dim]-------------------------------------[/dim]

[bold]GOOGLE FORMS[/bold]

[green]terminus run "create customer feedback form"[/green]
[green]terminus run "create hackathon registration form"[/green]

[dim]-------------------------------------[/dim]

[bold]WORKFLOW[/bold]

[green]terminus run "prepare project workspace Terminus AI"[/green]
[green]terminus run "plan my tomorrow"[/green]
[green]terminus run "prepare weekly review"[/green]

[dim]-------------------------------------[/dim]
"""
        console.print(examples_text)

    @staticmethod
    def print_mini_welcome():
        """
        Prints a smaller banner for sub-commands.
        """
        console.print(Panel(
            "[bold white]Google Workspace Automation Service[/bold white]",
            title="[bold cyan]🚀 TERMINUS AI[/bold cyan]",
            border_style="bright_blue",
            padding=(0, 2),
            expand=False
        ))
        console.print("")

    @staticmethod
    def print_chatbot_welcome():
        """
        Prints the chatbot mode welcome panel.
        """
        chat_panel = Panel(
            "[bold cyan]🤖 AI CHATBOT MODE[/bold cyan]\n\n"
            "[white]I understand natural language! Just talk to me like you would a human assistant.[/white]\n\n"
            "[bold yellow]Try asking:[/bold yellow]\n"
            '  💬 "When is my next meeting?"\n'
            '  💬 "Explain tomorrow\'s meetings"\n'
            '  💬 "Summarize my last 5 emails"\n'
            '  💬 "Create a sheet called Q1 Revenue"\n'
            '  💬 "What files did I upload last week?"\n'
            '  💬 "Send the summary to my manager"\n\n'
            "[bold green]Commands:[/bold green]\n"
            "  • Type [bold]clear[/bold] to reset conversation history\n"
            "  • Type [bold]exit[/bold] or [bold]quit[/bold] to leave\n",
            title="[bold green]CHAT[/bold green]",
            border_style="bright_blue",
            padding=(1, 2)
        )
        console.print(chat_panel)

    @staticmethod
    def print_briefing(calendar_events, emails):
        """
        Prints the Daily Briefing panel.
        """
        # Calendar Section
        cal_text = Text()
        if calendar_events:
            for e in calendar_events:
                cal_text.append(f"• {e['Time']}: {e['Event']}\n", style="cyan")
        else:
            cal_text.append("• No meetings today.\n", style="dim italic")

        # Email Section
        email_text = Text()
        if emails:
            for m in emails:
                email_text.append(f"• {m['Subject']} (From: {m['From']})\n", style="white")
        else:
            email_text.append("• Inbox is clear.\n", style="dim italic")
        
        # Suggested Actions
        actions_text = Text("• Review meeting notes\n• Clear Drive clutter\n", style="green")

        # Layout
        grid = Table.grid(expand=True)
        grid.add_column()
        grid.add_row(Panel(cal_text, title="📅 Meetings Today", border_style="cyan"))
        grid.add_row(Panel(email_text, title="📧 Important Emails", border_style="yellow"))
        grid.add_row(Panel(actions_text, title="⚡ Suggested Actions", border_style="green"))

        console.print(Panel(
            grid,
            title="[bold magenta]TODAY'S AI BRIEFING[/bold magenta]",
            border_style="magenta",
            padding=(1, 2)
        ))
