set positional-arguments
set dotenv-load

[private]
list:
    @just --list --unsorted

# Install packages
install:
	uv sync

# Check for formatting, linting, and type issues
check:
	uv run ruff format . --check
	uv run ruff check .
	uv run ty check

# Fix formatting issues (where possible)
format:
	uv run ruff format .
	uv run ruff check . --fix --show-fixes

# Run tests
test *extra:
	uv run pytest --benchmark-skip "$@"

# Run benchmark tests
bench *extra:
	uv run pytest --benchmark-only "$@"

# Generate HTML coverage report
coverage *extra:
	uv run pytest --benchmark-skip --cov=rispy --cov-report html "$@"
	@echo "Coverage HTML report written to ./htmlcov/index.html"

# Generate Markdown coverage report
coverage-agent *extra:
	@uv run pytest -q --benchmark-skip --cov=rispy --cov-report= --cov-fail-under=0 "$@" >&2
	@uv run coverage report --format=markdown --show-missing

[private]
ci-coverage:
    uv run pytest --benchmark-skip --cov=rispy --cov-report=markdown-append:"$GITHUB_STEP_SUMMARY"

# Build packages
build:
	uv build
