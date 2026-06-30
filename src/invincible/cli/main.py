import typer
from invincible.cli.clean import clean_app

app = typer.Typer(
    name="invincible",
    help="A toolkit for data science",
)

app.add_typer(clean_app, name="clean")

if __name__ == '__main__':
    app()