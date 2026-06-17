"""CLI smoke tests for the non-rendering subcommands."""
from src import cli


def test_info(capsys):
    assert cli.main(["info"]) == 0
    out = capsys.readouterr().out
    assert "noamayar" in out
    assert "Runtime" in out


def test_cost(capsys):
    assert cli.main(["cost"]) == 0
    assert "Grand total" in capsys.readouterr().out


def test_security(capsys):
    assert cli.main(["security"]) == 0
    out = capsys.readouterr().out
    assert "safe =" in out
    assert "<DATA>" in out


def test_audio_stems(capsys):
    assert cli.main(["audio"]) == 0
    assert "SFX stems" in capsys.readouterr().out
