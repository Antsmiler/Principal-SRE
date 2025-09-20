import typer
from .api.main import run_api

def main():
    app = typer.Typer()

    @app.command()
    def init():
        """Create sample configs."""
        # TODO: Implement sample config creation
        print("Sample configs created.")

    @app.command()
    def run(config: str):
        """Run logsentinel with config file."""
        run_api(config)

    @app.command()
    def tail(watcher: str, regex: str = "", since: str = "10m"):
        """Tail logs for a watcher."""
        # TODO: Implement live tail logic
        print(f"Tailing {watcher} with pattern {regex} since {since}.")

    @app.command()
    def test_rule(rule_id: str, file: str):
        """Test a rule against a log file."""
        # TODO: Implement rule testing
        print(f"Testing rule {rule_id} on {file}.")

    import uvicorn
    import os
    from src.logsentinel.config import load_config