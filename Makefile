.PHONY: help install data test docs clean

help: ## Exibe os comandos disponíveis
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Instala as dependências do projeto
	pip install -r requirements.txt

data: ## Executa o script de carga dos dados brutos
	python src/data/load_data.py

test: ## Executa os testes unitários com pytest
	pytest tests/ -v

docs-serve: ## Inicia o servidor local de documentação (MkDocs)
	mkdocs serve

docs-build: ## Gera o site estático da documentação
	mkdocs build

clean: ## Remove artefatos temporários e caches
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} + 2>/dev/null || true
	rm -rf site/ .pytest_cache/
