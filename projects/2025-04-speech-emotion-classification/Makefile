.PHONY: help sync data features train eval report test lint clean

help:
	@echo "Targets:"
	@echo "  sync      - install/update dependencies via uv"
	@echo "  data      - download / build datasets into data/"
	@echo "  features  - build features into data/processed/"
	@echo "  train     - train model(s) into models/"
	@echo "  eval      - evaluate model(s) and write reports/figures/"
	@echo "  report    - render final write-up"
	@echo "  test      - run pytest"
	@echo "  lint      - run ruff"
	@echo "  clean     - remove derived data and model artifacts"

sync:
	uv sync

data:
	uv run python -m src.data.make_dataset

features:
	uv run python -m src.features.build_features

train:
	uv run python -m src.models.train

eval:
	uv run python -m src.eval.evaluate

report:
	@echo "Render reports/ here (e.g., quarto/jupyter/nbconvert)."

test:
	uv run pytest

lint:
	uv run ruff check src tests

clean:
	rm -rf data/interim/* data/processed/* models/*
	find . -type d -name __pycache__ -exec rm -rf {} +
