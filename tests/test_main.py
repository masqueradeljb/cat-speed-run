"""Tests for main module."""

from cat_speed_test.main import main


def test_main(capsys):
    """Test that main runs without error."""
    main()
    captured = capsys.readouterr()
    assert "Cat Speed Test" in captured.out
