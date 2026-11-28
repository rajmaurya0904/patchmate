"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import patchmate


def test_version_is_set() -> None:
    assert patchmate.__version__ == "0.1.0"
