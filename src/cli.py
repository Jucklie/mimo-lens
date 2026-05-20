"""CLI interface for MiMo Lens."""
import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .pipeline import process_image
from .ocr import extract_text
from .translator import translate

console = Console()


@click.group()
@click.version_option(version="0.2.1")
def main():
    """MiMo Lens — OCR and translate Chinese text from images."""
    pass


@main.command()
@click.argument("image", type=click.Path(exists=True))
@click.option("--source", "-s", default="Chinese", help="Source language")
@click.option("--target", "-t", default="English", help="Target language")
@click.option("--context", "-c", default=None, help="Context hint for better translation")
@click.option("--copy", is_flag=True, help="Copy translation to clipboard")
def scan(image: str, source: str, target: str, context: str | None, copy: bool):
    """Extract and translate text from an image."""
    console.print(f"[bold cyan]Processing {image}...[/]")

    with console.status("Extracting text with MiMo-VL..."):
        result = process_image(image, source, target, context)

    # Display results
    table = Table(show_header=False, border_style="dim")
    table.add_column("Label", style="bold")
    table.add_column("Content")
    table.add_row("Original", result["original_text"][:200])
    table.add_row("Translation", result["translated_text"])
    table.add_row("Models", f"OCR: {result['ocr_model']} | Trans: {result['translation_model']}")

    console.print(Panel(table, title="MiMo Lens Result", border_style="cyan"))

    if copy:
        try:
            import pyperclip
            pyperclip.copy(result["translated_text"])
            console.print("[green]✓ Copied to clipboard[/]")
        except Exception:
            console.print("[yellow]⚠ Could not copy to clipboard[/]")


@main.command()
@click.argument("image", type=click.Path(exists=True))
@click.option("--lang", "-l", default="Chinese", help="Language to extract")
def ocr(image: str, lang: str):
    """Extract text from image only (no translation)."""
    console.print(f"[bold cyan]Extracting text from {image}...[/]")

    with console.status("Running OCR with MiMo-VL..."):
        result = extract_text(image, lang)

    console.print(Panel(result["text"], title="Extracted Text", border_style="green"))


@main.command()
@click.argument("text")
@click.option("--source", "-s", default="Chinese", help="Source language")
@click.option("--target", "-t", default="English", help="Target language")
def trans(text: str, source: str, target: str):
    """Translate text directly (no OCR)."""
    with console.status("Translating with MiMo-Reasoning..."):
        result = translate(text, source, target)

    console.print(Panel(result["translation"], title=f"{source} → {target}", border_style="blue"))


if __name__ == "__main__":
    main()
