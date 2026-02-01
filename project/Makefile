PIP := venv/bin/pip
PYTHON3 := venv/bin/python3
TEST := venv/bin/pytest

clear:
	rm -rf venv

venv:
	python3 -m venv venv

requirements:
	${PIP} install -r requirements.txt

run:
	${PYTHON3} server.py

setup:
	make clear
	make venv
	make requirements

test:
	${TEST} -v ./test_controllers.py
