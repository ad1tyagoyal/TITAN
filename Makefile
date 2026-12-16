.DEFAULT_GOAL := help

PYTHON      ?= python3
VENV        := .venv
ifeq ($(OS),Windows_NT)
VENV_PYTHON := $(VENV)/Scripts/python.exe
VENV_ACTIVATE := PowerShell: ./$(VENV)/Scripts/Activate.ps1
else
VENV_PYTHON := $(VENV)/bin/python
VENV_ACTIVATE := source $(VENV)/bin/activate (bash/zsh)
endif
REQ         ?= requirements.txt
REQ_DEV     ?= requirements-dev.txt

.PHONY: help venv install

help: ## List all available make commands
	@awk 'BEGIN {FS = ":.*##"; printf "Usage: make <target>\n\nTargets:\n"} /^[a-zA-Z0-9_-]+:.*?##/ { printf "  %-10s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

venv: $(VENV_PYTHON) ## Create a Python virtual environment in .venv
	@echo "Virtual environment ready at '$(VENV)'."
	@echo "Activate: $(VENV_ACTIVATE)"

install: $(VENV_PYTHON) $(REQ) ## Install dependencies from requirements.txt into .venv
	$(VENV_PYTHON) -m pip install -r $(REQ)

install-dev: $(VENV_PYTHON) $(REQ_DEV) ## Install dependencies from requirements-dev.txt into .venv
	$(VENV_PYTHON) -m pip install -r $(REQ_DEV)

sync:
	pip-sync requirements.txt

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV)
