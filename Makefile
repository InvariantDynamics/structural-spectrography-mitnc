.PHONY: validate validate-schemas

validate: validate-schemas

validate-schemas:
	python3 scripts/validate-schemas.py
