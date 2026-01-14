VENV := .venv
PY := $(VENV)/bin/python
ifeq ($(OS),Windows_NT)
PY := $(VENV)/Scripts/python.exe
endif

.PHONY: help venv install generate-parsers run-query run-chat validate test clean

help:
	@echo "Makefile commands:"
	@echo "  make install           Create venv and install requirements"
	@echo "  make generate-parsers  Generate ANTLR parsers (platform-aware)"
	@echo "  make run-query         Run the interactive query CLI (mock)"
	@echo "  make run-chat          Run the chat-like assistant (mock)"
	@echo "  make validate FILE=path  Validate a DSL rule file"
	@echo "  make test              Run tests with pytest"
	@echo "  make clean             Remove .venv and generated artifacts"

venv:
	python -m venv $(VENV)

install: venv
	$(PY) -m pip install --upgrade pip
	$(PY) -m pip install -r requirements.txt

generate-parsers:
	ifeq ($(OS),Windows_NT)
		cmd /c scripts\\generate_parsers.bat
	else
		bash scripts/generate_parsers.sh
	endif

run-query:
	$(PY) -m src.app query

run-chat:
	$(PY) -m src.app chat

ifeq ($(OS),Windows_NT)
apply-rules:
	@if "$(FILE)"=="" ( echo Specify FILE=path & exit 1 )
	$(PY) -m src.app apply-rules $(FILE)
else
apply-rules:
	@if [ -z "$(FILE)" ]; then echo "Specify FILE=path"; exit 1; fi
	$(PY) -m src.app apply-rules $(FILE)
endif

ifeq ($(OS),Windows_NT)
validate:
	@if "$(FILE)"=="" ( echo Specify FILE=path & exit 1 )
	$(PY) -m src.app validate $(FILE)
else
validate:
	@if [ -z "$(FILE)" ]; then echo "Specify FILE=path"; exit 1; fi
	$(PY) -m src.app validate $(FILE)
endif

test:
	$(PY) -m pytest -q

clean:
	-rm -rf $(VENV)
	-rm -rf src/antlr_gen
	-find . -name "__pycache__" -type d -exec rm -rf {} +
