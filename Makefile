.PHONY: install test lint serve web doctor

install:
	pip install -e .

test:
	pytest -q

lint:
	python -m compileall -q memoria

doctor:
	memoria doctor

serve:
	memoria serve --host 0.0.0.0 --port 8000

web:
	cd web && npm install && npm run dev
