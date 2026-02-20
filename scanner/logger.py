from rich.console import Console

console = Console()


def info(message: str):

    console.print(
        f"[bold cyan][INFO][/bold cyan] {message}"
    )


def test(message: str):

    console.print(
        f"[yellow][TEST][/yellow] {message}"
    )


def success(message: str):

    console.print(
        f"[bold green][VULNERABLE][/bold green] {message}"
    )


def warning(message: str):

    console.print(
        f"[bold red][WARNING][/bold red] {message}"
    )

