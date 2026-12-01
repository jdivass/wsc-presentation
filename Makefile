.PHONY: build check serve

build:
	python3 scripts/build.py

check:
	python3 scripts/build.py --check
	node --check assets/js/presentation.js

serve: build
	python3 -m http.server 8000
