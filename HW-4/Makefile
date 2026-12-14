VENV ?= venv
PYTHON := $(VENV)/bin/python3

.PHONY: venv install_requirements run test

venv: $(PYTHON)

$(PYTHON):
	python3 -m venv $(VENV)

install_requirements: venv
	$(PYTHON) -m pip install -r requirements.txt

run: venv
	$(PYTHON) server.py

test: venv
	$(PYTHON) -m pytest -v test_controllers.py
