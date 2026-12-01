"""Setup of py-gcode-metadata.

The package metadata live in pyproject.toml; this file only installs the
documentation files.
"""
from setuptools import setup  # type: ignore

setup(data_files=[(
    "share/doc/gcode-metadata",
    ["README.md", "ChangeLog", "LICENSE"],
)])
