import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from log_stmt import LogStmt
from parser import Parser


def test_log_stmt_str_is_string():
    log = LogStmt("hello world", 12, True, False)
    log.map_key = "ABC123"

    value = str(log)

    assert isinstance(value, str)
    assert "hello world" in value
    assert "ABC123" in value


def test_parser_finds_log_statements_in_fixture_codebases(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    parser = Parser(str(ROOT / "tests" / "cb1"), ".py")
    parser.get_cb_files()
    assert parser.z_files

    parser.run()

    assert any(len(zfile.log_stmts) > 0 for zfile in parser.z_files)
    assert any(
        log.content == "hello from cb1"
        for zfile in parser.z_files
        for log in zfile.log_stmts
    )