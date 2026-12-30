.PHONY: help lint template test validate clean

help:
	@echo "Available commands:"
	@echo "  make lint      - Lint YAML files and Helm chart"
	@echo "  make template  - Render Helm templates with default and production values"
	@echo "  make test      - Run pytest validation suite"
	@echo "  make validate  - Run lint, template, and test checks"
	@echo "  make clean     - Remove Python cache artifacts"

lint:
	yamllint -d "{extends: relaxed, rules: {line-length: disable}}" Chart.yaml values.yaml values-production.yaml .github/workflows/ci.yml
	helm lint . -f values.yaml
	helm lint . -f values.yaml -f values-production.yaml

template:
	helm template test-release . -f values.yaml
	helm template prod-release . -f values.yaml -f values-production.yaml

test:
	pytest tests/test_validation.py -v

validate: lint test
	helm template test-release . -f values.yaml > /dev/null
	helm template prod-release . -f values.yaml -f values-production.yaml > /dev/null

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
