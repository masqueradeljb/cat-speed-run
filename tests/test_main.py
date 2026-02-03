"""Tests for main CLI module."""

import sys
from io import StringIO

import pytest

from cat_speed_test.main import list_breeds, show_breed_info


def test_list_breeds(capsys):
    """Test that list_breeds shows all cats."""
    list_breeds()
    captured = capsys.readouterr()
    assert "Egyptian Mau" in captured.out
    assert "Persian" in captured.out
    assert "30.0 mph" in captured.out


def test_show_breed_info_valid(capsys):
    """Test showing info for a valid breed."""
    show_breed_info("bengal")
    captured = capsys.readouterr()
    assert "Bengal" in captured.out
    assert "28.5 mph" in captured.out
    assert "leopard" in captured.out.lower()


def test_show_breed_info_invalid(capsys):
    """Test showing info for an invalid breed."""
    show_breed_info("unicorn_cat")
    captured = capsys.readouterr()
    assert "Unknown breed" in captured.out
