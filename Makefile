.PHONY: help install dev up down test lint fmt check run clean

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	 awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

install:  ## Install runtime dependencies
	pip install -e .

dev:  ## Install dev + runtime dependencies
	pip install -e ".[dev]"

up:  ## Start the local stack (firewall + db + cache)
	docker compose up --build

down:  ## Stop the local stack
	docker compose down

run:  ## Run the API locally with reload
	uvicorn warden.main:app --reload --port 8080

test:  ## Run the test suite
	pytest -q

lint:  ## Lint with ruff
	ruff check warden tests

fmt:  ## Auto-format with ruff
	ruff check --fix warden tests

check:  ## Run a sample decision through the CLI
	python -m warden.cli check --tool transfer_funds --args '{"amount": 250, "account": "acct_88"}'

clean:  ## Remove caches
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache .ruff_cache
