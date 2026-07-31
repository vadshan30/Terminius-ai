#!/usr/bin/env python
import sys
sys.path.insert(0, '.')

from ai.parser import AIParser
from rich.console import Console

console = Console()
parser = AIParser()

test_cases = [
    # Command, Expected Service, Expected Action
    ("create a detailed hackathon project proposal for an AI workspace assistant", "docs", "smart_create"),
    ("write meeting minutes for today's project discussion", "docs", "smart_create"),
    ("create annual budget spreadsheet", "sheets", "smart_create"),
    ("create internship feedback form", "forms", "smart_create"),
    ("send interview invitation to Rahul tomorrow", "gmail", "draft"),
    ("reply to latest unread email", "gmail", "reply"),
    ("find free time tomorrow", "calendar", "find_free_time"),
    ("schedule weekly standup every Monday", "calendar", "create_recurring"),
    ("cancel tomorrow's meeting", "calendar", "cancel"),
    ("prepare client meeting", "workflow", "orchestrate"),
    ("summarize all my work today", "briefing", "productivity"),
    ("show my meetings", "calendar", "list"),
    ("list drive files", "drive", "list"),
]

console.print("[bold cyan]Running Parser Test Suite...[/bold cyan]\n")

passed = 0
for cmd, exp_service, exp_action in test_cases:
    # Temporarily disable openai for deterministic regex testing
    parser.openai_parser.openai_available = False
    result = parser.parse(cmd)
    
    match = result['service'] == exp_service and result['action'] == exp_action
    if match:
        passed += 1
        console.print(f"[green]✔ '{cmd}'[/green] -> {result['service']}:{result['action']}")
    else:
        console.print(f"[red]✘ '{cmd}'[/red] Expected {exp_service}:{exp_action}, Got {result['service']}:{result['action']}")

console.print(f"\n[bold]Passed: {passed}/{len(test_cases)}[/bold]")
