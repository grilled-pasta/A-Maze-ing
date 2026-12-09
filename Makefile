
.PHONY: roman
roman:
	uv run python roman.py

.PHONY: ascii
ascii:
	uv run -m interface.ascii

.PHONY: TEST
test:
	uv run python -m unittest discover --pattern "*_test.py" --catch
