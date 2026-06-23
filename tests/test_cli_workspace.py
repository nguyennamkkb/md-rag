import tempfile
from pathlib import Path

from cli.main import cli
from click.testing import CliRunner


class TestCliWorkspace:
    def setup_method(self):
        self.runner = CliRunner()

    def test_help(self):
        result = self.runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "MCP-Markdown-RAG" in result.output

    def test_workspace_help(self):
        result = self.runner.invoke(cli, ["workspace", "--help"])
        assert result.exit_code == 0
        assert "Manage markdown workspaces" in result.output

    def test_workspace_add(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "docs"
            src.mkdir()
            result = self.runner.invoke(cli, ["workspace", "add", "test-ws", str(src)])
            assert result.exit_code == 0
            assert "created" in result.output.lower() or "workspace" in result.output.lower()

    def test_workspace_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "docs"
            src.mkdir()
            self.runner.invoke(cli, ["workspace", "add", "list-test", str(src)])
            result = self.runner.invoke(cli, ["workspace", "list"])
            assert result.exit_code == 0
            assert "list-test" in result.output

    def test_workspace_use(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "docs"
            src.mkdir()
            self.runner.invoke(cli, ["workspace", "add", "use-test", str(src)])
            result = self.runner.invoke(cli, ["workspace", "use", "use-test"])
            assert result.exit_code == 0

    def test_workspace_info(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "docs"
            src.mkdir()
            self.runner.invoke(cli, ["workspace", "add", "info-test", str(src)])
            self.runner.invoke(cli, ["workspace", "use", "info-test"])
            result = self.runner.invoke(cli, ["workspace", "info"])
            assert result.exit_code == 0
            assert "info-test" in result.output

    def test_workspace_remove(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "docs"
            src.mkdir()
            self.runner.invoke(cli, ["workspace", "add", "remove-test", str(src)])
            result = self.runner.invoke(cli, ["workspace", "remove", "remove-test"], input="y\n")
            assert result.exit_code == 0
