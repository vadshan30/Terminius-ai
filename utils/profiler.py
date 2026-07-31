import time
from rich.console import Console
from rich.table import Table
from rich import box

console = Console()

class Profiler:
    """
    A simple execution timer to profile CLI performance.
    """
    def __init__(self):
        self.events = []
        self.start_time = time.time()
        self.last_time = self.start_time

    def mark(self, event_name):
        """Records the time taken since the last mark or start."""
        current_time = time.time()
        duration_ms = (current_time - self.last_time) * 1000
        self.events.append((event_name, duration_ms))
        self.last_time = current_time

    def total_time_sec(self):
        return time.time() - self.start_time

    def print_summary(self):
        """Prints a rich table summary of execution times."""
        table = Table(box=box.MINIMAL, show_header=False, padding=(0, 2))
        table.add_column("Step", style="cyan")
        table.add_column("Time", justify="right", style="green")

        for name, duration in self.events:
            table.add_row(f"{name}.............", f"{int(duration)} ms")

        table.add_row("", "")
        table.add_row("[bold white]Total Time[/bold white].................", f"[bold white]{self.total_time_sec():.2f} sec[/bold white]")

        console.print("\n")
        console.print(table)
