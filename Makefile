.DEFAULT_GOAL := help

PYTHON      ?= python3
VENV        := .venv
VENV_PYTHON := $(VENV)/bin/python
REQ         ?= requirements.txt

.PHONY: help venv install

help: ## List all available make commands
	@awk 'BEGIN {FS = ":.*##"; printf "Usage: make <target>\n\nTargets:\n"} /^[a-zA-Z0-9_-]+:.*?##/ { printf "  %-10s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

venv: $(VENV_PYTHON) ## Create a Python virtual environment in .venv
	@echo "Virtual environment ready at '$(VENV)'."
	@echo "Activate: source $(VENV)/bin/activate.fish (fish) | source $(VENV)/bin/activate (bash/zsh)"

install: $(VENV_PYTHON) $(REQ) ## Install dependencies from requirements.txt into .venv
	$(VENV_PYTHON) -m pip install -r $(REQ)

$(VENV_PYTHON):
	$(PYTHON) -m venv $(VENV)
