"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import taskloom_3


def test_version_is_set() -> None:
    assert taskloom_3.__version__
