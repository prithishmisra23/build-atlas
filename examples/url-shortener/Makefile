PYTHON ?= python3

.PHONY: run test clean
run:
	$(PYTHON) app.py

test:
	$(PYTHON) -m unittest -v

clean:
	rm -f atlas-links.sqlite3 atlas-links.sqlite3-shm atlas-links.sqlite3-wal
