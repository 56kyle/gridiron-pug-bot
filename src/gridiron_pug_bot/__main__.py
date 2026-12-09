"""Command-line interface."""

import typer


app: typer.Typer = typer.Typer()


@app.command(name="gridiron-pug-bot")
def main() -> None:
    """GridIron Pug Bot."""


if __name__ == "__main__":
    app()  # pragma: no cover
