"""
Test version information
"""
import dbpyhelper


def test_version_exists():
    """Test that version is defined"""
    assert hasattr(dbpyhelper, "__version__")
    assert isinstance(dbpyhelper.__version__, str)


def test_version_format():
    """Test version follows semantic versioning"""
    version = dbpyhelper.__version__
    parts = version.split(".")

    assert len(parts) >= 2, "Version should have at least major.minor"
    assert all(part.isdigit() or part.replace("a", "").replace("b", "").replace("rc", "").isdigit()
               for part in parts), "Version parts should be numeric or alpha/beta/rc"
    