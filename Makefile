.PHONY: install lint typecheck test verify

install:
	pip install -e '.[dev]'

lint:
	ruff check .

typecheck:
	mypy src

test:
	pytest --cov=harness_sdk --cov-report=term-missing

verify: lint typecheck test

