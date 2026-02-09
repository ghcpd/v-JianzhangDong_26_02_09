from rich.console import Console

console = Console()


def show_result(result: float):
    console.print(f"[bold green]Average value:[/bold green] {result:.2f}")
