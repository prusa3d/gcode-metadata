# Contributing to py-gcode-metadata

Thank you for your interest in contributing. This document describes the
rules every change must follow. Most of them mirror what the CI checks, so a
change that follows them will pass the pipeline.

## Development setup

The library supports **Python 3.9 and newer**. CI runs on 3.9 and 3.11, so
do not use syntax or standard library features newer than 3.9 (for example
`match`, `X | Y` in runtime type expressions or `datetime.UTC`).

```shell
python -m venv .venv
. .venv/bin/activate
pip install -e .
pip install flake8 "ruff==0.15.*" "pylint==3.3.*" pytest \
    pytest-doctestplus pytest-mypy pytest-cov types-setuptools pre-commit

pre-commit install
```

The library uses only the Python standard library. Do not add a runtime
dependency without a good reason and without discussing it first; the
library runs on printers and other small devices.

## Code style

- Follow PEP 8. The line length limit is **79 characters**.
- Code is formatted with **yapf** (run by pre-commit). Do not reformat code
  you are not otherwise changing.
- Use UTF-8, LF line endings and 4 spaces for indentation (2 spaces in
  YAML), and end every file with a newline. No trailing whitespace.
- The package is typed (`py.typed`). Add type hints to all new public
  functions and methods and keep `mypy` clean.
- Write docstrings for public modules, classes and functions.
- Use the `logging` module (the `log` object of the module), never `print`.
- New public names must be exported from `gcode_metadata/__init__.py` and
  listed in its `__all__`.
- Prefer fixing the code over silencing a linter. If you must add `# noqa`
  or `# pylint: disable`, do it on the narrowest scope and name the specific
  rule.

## Checks

All of the following must pass before a change is merged. They are exactly
what the CI workflow (`.github/workflows/python-tests.yml`) runs on every
push.

```shell
# Linting
flake8 .
ruff check .
pylint gcode_metadata tests

# Type check and doctests
pytest -v --mypy --doctest-plus --doctest-rst gcode_metadata

# Tests
pytest -v --mypy --doctest-plus --doctest-rst tests
```

Pre-commit hooks (`.pre-commit-config.yaml`) run `yapf`, `flake8`, `ruff`
and basic checks (valid YAML, end-of-file newline, no trailing whitespace).
Run them on all files with:

```shell
pre-commit run --all-files
```

## Tests

- Tests live in `tests/` and use `pytest`. Test files are named
  `test_*.py`.
- Every new feature and every bug fix must come with a test. A bug fix
  should include a test that fails without the fix.
- Test G-code files and SLA archives belong in `tests/gcodes/`. Keep them
  as small as possible; cut the G-code part when only the metadata matters.
  The file name should say what the file tests. Files in `tests/gcodes/` are
  excluded from the pre-commit hooks and must stay byte for byte as the
  slicer produced them unless the test needs otherwise.
- When adding support for a new slicer version, printer or file type, add a
  real file exported by that slicer (shortened) together with the test.
- Tests must not access the network and must not leave files behind; use
  temporary directories for cache files.
- Tests must pass on all supported Python versions.
- The coverage of `gcode_metadata` must never go down. New and changed code
  must be fully covered by tests. The goal is at least **90 %** for every
  file; the ideal is **100 %**. Check the coverage with:

  ```shell
  pytest --cov=gcode_metadata --cov-report=term-missing tests
  ```

## Commits

- Keep commits small and focused; prefer several small commits over one big
  one. Do not mix formatting changes with functional changes.
- Write commit messages in English. The first line is a short summary
  (ideally up to 72 characters) in the imperative mood, with a
  [Conventional Commits](https://www.conventionalcommits.org/) prefix such
  as `fix:`, `feat:`, `docs:`, `chore:` or `ci:`, for example
  `fix: read PrusaSlicer 3.0 support_material names as 0/1`.
- Describe what changes in behaviour (new, fixed, changed), not how it is
  implemented. Add a body only when the reason is not obvious.

## Pull requests

- Branch from `master` and open the pull request against `master`.
- The CI workflow must be green on all Python versions.
- Describe what the change does and why. Link related issues.
- Keep the pull request focused on one topic.
- Update `README.md` when you change public behaviour or the API.

## ChangeLog and versioning

- User visible changes (new or changed metadata, newly supported slicers,
  printers, materials and file types, fixes, behaviour changes and supported
  Python version changes) are listed in `ChangeLog`. Add an entry under the
  upcoming version (at the top of the file) in the same pull request as the
  change.
- The version is defined only by `__version__` and `__date__` in
  `gcode_metadata/__init__.py`; `pyproject.toml` reads it from there.
- The installed package version is written into cache files, and a cache
  file written by a different version is ignored. Changing the version
  therefore invalidates existing caches; changing the cache format requires
  a new version.
- A release is prepared in a dedicated commit
  (`chore(release): bump version to X.Y.Z`) that sets the version and date
  in `__init__.py` and the date in `ChangeLog`.

## Repository hygiene

- Do not commit editor backups (`*~`, `*.swp`), virtual environments,
  caches (`.mypy_cache`, `.pytest_cache`, `.ruff_cache`), coverage data,
  build outputs (`build/`, `dist/`, `*.egg-info`) or other generated files.

## License

py-gcode-metadata is licensed under the GNU Lesser General Public License,
version 2.1 or later (`LGPL-2.1-or-later`); see `LICENSE`.

By submitting a contribution you agree that:

- your contribution is licensed under the same license as the project;
- you grant Prusa Research a.s. and its successors a perpetual, worldwide,
  non-exclusive, royalty-free and irrevocable license to use, copy, modify,
  distribute and sublicense your contribution, alone or as part of other
  works, also under terms other than the project license;
- you have the right to submit the contribution under these terms. If you
  created it as part of your job, your employer has allowed you to do so.
