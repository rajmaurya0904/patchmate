"""Tests for patchmate.diff_parser."""

from patchmate.diff_parser import parse_diff


def test_parse_diff_returns_list() -> None:
    assert parse_diff("") == []


def test_parse_diff_returns_list_for_any_string() -> None:
    diff = "diff --git a/x.py b/x.py\n--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-old\n+new\n"
    result = parse_diff(diff)
    assert isinstance(result, list)
    assert result == []