import typer
from invincible.io import DatasetReader, DatasetWriter
from invincible.cleaner import Cleaner
from invincible.report import ConsoleReporter

clean_app = typer.Typer(help="Data cleaning tools")

@clean_app.command()
def run(input: str, output: str):
    df = DatasetReader.read(input)

    result, report = (
        Cleaner(df)
        .drop_duplicates()
        .strip_strings()
        .clean()
    )

    DatasetWriter.write(result, output)

    reporter = ConsoleReporter(report)
    reporter.print()