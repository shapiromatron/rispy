"""A Python reader/writer of RIS reference files"""

from importlib.metadata import version

from .config import LIST_TYPE_TAGS, TAG_KEY_MAPPING, TYPE_OF_REFERENCE_MAPPING
from .parser import RisParser, WokParser, load, loads
from .writer import BaseWriter, RisWriter, dump, dumps

__all__ = [
    "LIST_TYPE_TAGS",
    "TAG_KEY_MAPPING",
    "TYPE_OF_REFERENCE_MAPPING",
    "BaseWriter",
    "RisParser",
    "RisWriter",
    "WokParser",
    "__version__",
    "dump",
    "dumps",
    "load",
    "loads",
]

__version__ = version("rispy")
