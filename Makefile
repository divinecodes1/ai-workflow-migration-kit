.PHONY: install run test lint typecheck format docker-up docker-down report

install:
	pip install -e ".[dev]"

run:
	uvicorn ai_migration_platform.main:create_app --factory --reload

test:
	pytest -q

lint:
	ruff check .

format:
	ruff check . --fix

typecheck:
	mypy src

docker-up:
	docker compose up --build

docker-down:
	docker compose down

report:
	ai-migrate report --vault prompt_vault/prompts.yml --workflows samples/workflows.yml --integrations samples/integrations.yml --output migration_report.md
