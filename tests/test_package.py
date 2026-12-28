from importlib.metadata import version

import rispy


def test_version():
    assert rispy.__version__ == version("rispy")
