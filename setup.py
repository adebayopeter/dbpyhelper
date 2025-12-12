"""
Setup configuration for dbpyhelper
"""
from setuptools import setup

# Read version from __version__.py
with open("dbpyhelper/__version__.py") as f:
    exec(f.read())

setup(
    name="dbpyhelper",
    version=__version__,  # noqa: F821
)
