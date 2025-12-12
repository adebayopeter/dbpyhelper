"""
Test that all main modules can be imported
"""
import pytest


def test_main_package_import():
    """Test main package imports"""
    import dbpyhelper
    assert dbpyhelper is not None


def test_submodule_imports():
    """Test that submodules exist"""
    import dbpyhelper.ai
    import dbpyhelper.analysis
    import dbpyhelper.migration
    import dbpyhelper.query
    import dbpyhelper.database
    import dbpyhelper.cli
    import dbpyhelper.utils

    # All should import without error
    assert True
