import pytest
from typer.testing import CliRunner
from src.logsentinel.cli import main

runner = CliRunner()

def test_help():
    result = runner.invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "init" in result.output
    assert "run" in result.output
    assert "tail" in result.output
    assert "test-rule" in result.output
