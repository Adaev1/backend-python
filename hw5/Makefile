PYTHON = venv/bin/python3
PIP = venv/bin/pip
MANAGE = $(PYTHON) manage.py

venv:
	python3 -m venv venv

install:
	$(PIP) install -r requirements.txt

migrate:
	$(MANAGE) migrate

makemigrations:
	$(MANAGE) makemigrations

createsuperuser:
	$(MANAGE) createsuperuser

run:
	$(MANAGE) runserver

db-up:
	docker-compose up -d

db-down:
	docker-compose down

setup:
	make venv
	make install
	make db-up
	make migrate
