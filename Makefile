.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara154 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara154 demo

grafico:
	./bin/ara154 grafico assets/grafico.svg

serve:
	./bin/ara154 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara154 grafico .grafico-check.svg
	diff assets/grafico.svg .grafico-check.svg
	rm -f .grafico-check.svg
	./bin/ara154 demo > /dev/null
	./bin/ara154 quiz exemplo/quiz-exemplo.json > /dev/null
	./bin/ara154 frases --categoria aeroporto > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
