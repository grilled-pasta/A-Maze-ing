
.PHONY: roman
roman:
	python roman.py

.PHONY: TEST
test:
	python -m unittest discover --pattern "*_test.py" --catch
