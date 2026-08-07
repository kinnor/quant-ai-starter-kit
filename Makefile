.PHONY: test run lint clean

test:
	pytest tests/

run-signals:
	python scripts/run_live_bot.py

run-backtest:
	python scripts/run_backtest.py

run-scanner:
	python scripts/run_multi_scanner.py

lint:
	python -m ruff check .

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache .ruff_cache portfolio.json live_signals.json
