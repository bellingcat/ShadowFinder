"""Offline tests for the ShadowFinder CLI default grid filenames.

Both find and find_sun must default to the shipped timezone_grid.json so a
default invocation reuses the cached grid instead of silently regenerating
it (or failing to find a file that was never shipped).
"""
import inspect

from shadowfinder.cli import ShadowFinderCli


def test_find_and_find_sun_share_shipped_grid_default():
    assert (
        inspect.signature(ShadowFinderCli.find).parameters["grid"].default
        == "timezone_grid.json"
    )
    assert (
        inspect.signature(ShadowFinderCli.find_sun).parameters["grid"].default
        == "timezone_grid.json"
    )
