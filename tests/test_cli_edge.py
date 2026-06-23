"""Integration tests for CLI workspace commands with real filesystem."""

import pytest
from cli.main import cli
from click.testing import CliRunner


@pytest.fixture
def runner():
    return CliRunner()


@pytest.fixture
def docs_dir(tmp_path):
    d = tmp_path / "docs"
    d.mkdir()
    (d / "readme.md").write_text("# Readme\n\nThis is a test document.\n\n## Section One\n\nContent here.")
    (d / "guide.md").write_text("# Guide\n\n## Installation\n\nInstall via pip.\n\n## Usage\n\nRun the tool.")
    return d


class TestCliIndexCommands:
    def test_index_help(self, runner):
        result = runner.invoke(cli, ["index", "--help"])
        assert result.exit_code == 0

    def test_index_all_requires_workspace(self, runner):
        result = runner.invoke(cli, ["index", "all"])
        # Should fail gracefully when no workspace specified
        assert result.exit_code == 0  # Click handles with console output
        assert "No workspace" in result.output

    def test_index_file_requires_workspace(self, runner):
        result = runner.invoke(cli, ["index", "file", "/tmp/test.md"])
        assert result.exit_code == 0
        assert "No workspace" in result.output

    def test_index_file_requires_workspace_second(self, runner):
        result = runner.invoke(cli, ["index", "file", "/nonexistent/test.md"])
        assert "No workspace" in result.output
