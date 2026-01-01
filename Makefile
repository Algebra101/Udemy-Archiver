.PHONY: install lint format test clean build run

install:
	pip install -r requirements.txt
	pip install pytest black flake8 isort

lint:
	flake8 src tests main.py --max-line-length=100 --ignore=E203,W503

format:
	black src tests main.py
	isort src tests main.py

test:
	pytest -v --maxfail=1 --disable-warnings

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache dist build *.egg-info

build:
	python -m build

run:
	python main.py --help
