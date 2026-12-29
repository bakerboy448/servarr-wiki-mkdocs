.PHONY: install serve build test clean

install:
	npm ci

serve:
	npm run dev

build:
	npm run build
	npm run check-links

test:
	python3 -m unittest discover tests

clean:
	rm -rf site/ .astro/ node_modules/
