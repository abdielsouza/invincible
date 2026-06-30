from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from invincible.cleaner.models import CleaningReport, Severity, AnomalyStatus

console = Console()

class ConsoleReporter:
    def __init__(self, report: CleaningReport):
        self._report = report

    def print(self):
        self._print_header()
        self._print_operations()
        self._print_anomalies()
        self._print_summary()

    def _print_header(self):
        console.print(
            Panel.fit("[bold cyan]Invincible cleaning report[/bold cyan]")
        )
    
    def _print_operations(self):
        table = Table(title="operations")

        table.add_column("Operation")
        table.add_column("Duration", justify="right")
        table.add_column("Rows Delta", justify="right")
        table.add_column("Columns Delta", justify="right")

        for operation in self._report.operations:
            table.add_row(
                operation.name,
                f"{operation.duration_ms:.2f} ms",
                str(operation.rows_after - operation.rows_before),
                str(operation.cols_after - operation.cols_before),
            )
        
        console.print(table)

    def _print_anomalies(self):
        if not self._report.anomalies:
            console.print("[green] No anomalies detected.[/green]")
            return
        
        table = Table(title="Anomalies")

        table.add_column("Severity")
        table.add_column("Type")
        table.add_column("Column")
        table.add_column("Occurrences")
        table.add_column("Status")

        for anomaly in self._report.anomalies:
            color = {
                Severity.LOW: "green",
                Severity.MEDIUM: "yellow",
                Severity.HIGH: "red",
            }[anomaly.severity]

            table.add_row(f"[{color}]{anomaly.severity.value}[/{color}]")

        console.print(table)
    
    def _print_summary(self):
        fixed = sum(
            1 for anomaly in self._report.anomalies if anomaly.status == AnomalyStatus.FIXED
        )

        console.print("\n[bold]Summary[/bold]")
        console.print(f"Operations executed: {len(self._report.operations)}")
        console.print(f"Anomalies detected: {len(self._report.anomalies)}")
        console.print(f"Anomalies fixed: {fixed}")