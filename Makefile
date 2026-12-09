
.PHONY: roman
roman:
	uv run python roman.py

.PHONY: ascii
ascii:
	uv run -m interface.ascii

.PHONY: TEST
test:
	uv run -m unittest discover --catch --buffer
