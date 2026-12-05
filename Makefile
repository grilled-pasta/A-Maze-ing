
.PHONY: roman
roman:
	uv run python roman.py

.PHONY: TEST
test:
	uv run python -m unittest discover --pattern "*_test.py" --catch
