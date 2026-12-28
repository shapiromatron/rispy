set positional-arguments
set dotenv-load

[private]
list:
    @just --list --unsorted

# Install packages
install:
	uv sync

# Check for formatting issues
lint:
	uv run ruff format . --check
	uv run ruff check .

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

# Generate test coverage report
coverage *extra:
	uv run pytest --benchmark-skip --cov=rispy --cov-report html "$@"
	@echo "Coverage HTML report written to ./htmlcov/index.html"

[private]
ci-coverage:
    uv run pytest --benchmark-skip --cov=rispy --cov-report=markdown-append:"$GITHUB_STEP_SUMMARY"

# Build wheel package
build:
	uv build
