"""Tests for patchmate.diff_parser."""

from patchmate.diff_parser import parse_diff


def test_parse_diff_returns_list() -> None:
    assert parse_diff("") == []


def test_parse_diff_empty_string_returns_empty_list():
    # Ensure that parsing an empty diff does not raise and returns []
    result = parse_diff("")
    assert result == []


def test_parse_diff_returns_list_for_any_string() -> None:
    diff = "diff --git a/x.py b/x.py\n--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-old\n+new\n"
    result = parse_diff(diff)
    assert isinstance(result, list)
    assert result == []