"""
DBPyHelper - Your AI-powered database assistant

A comprehensive toolkit for database analysis, migration, optimization,
and monitoring powered by large language models.
"""

from dbpyhelper.__version__ import __version__
from dbpyhelper.core.agent import DBPyHelper, connect, quick_analyze

__all__ = [
    "__version__",
    "DBPyHelper",
    "connect",
    "quick_analyze",
]
