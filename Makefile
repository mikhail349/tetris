format:
	uv run ruff format .

check:
	uv run ruff format --check .
	uv run ruff check . --fix --select I,F401
	uv run mypy .

test:
	uv run pytest

run:
	uv run python -m src.main

commit:
	git add .
	git commit --amend --no-edit
