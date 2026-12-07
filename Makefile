.PHONY: setup check test fmt

setup:
	uv sync

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run pytest

test:
	uv run pytest

fmt:
	uv run ruff format .
