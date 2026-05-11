# MeLi Data Challenge 2020 – Machine Learning Study

Projeto focado no desenvolvimento de um modelo de Machine Learning para o desafio de dados da Mercado Livre (2020).

## Estrutura do Projeto

```
├── data/
│   ├── interim/                  # Dados transformados intermediários
│   ├── processed/                # Conjuntos de dados finais para modelagem
│   └── raw/                      # Dados originais, imutáveis (CSV original)
├── docs/                         # Fonte da documentação MkDocs (.md)
│   ├── api/                      # Referência da API (gerada por mkdocstrings)
│   └── index.md                  # Página inicial da documentação
├── models/                       # Modelos treinados serializados (.pkl, .joblib)
├── notebooks/                    # Experimentos e análises (Jupyter Notebooks)
│   ├── 00_data_extraction/       # Extração e download dos dados
│   ├── 01_eda/                   # Análise Exploratória de Dados
│   ├── 02_feature_engineering/   # Engenharia de Atributos
│   └── 03_modelagem/             # Modelagem e Validação de ML
├── src/                          # Código fonte modular e reutilizável
│   ├── __init__.py
│   ├── data/                     # Scripts para baixar ou gerar dados
│   └── utils.py                  # Funções utilitárias
├── tests/                        # Testes unitários para o código em src/
├── .gitignore
├── Makefile                      # Automação de tarefas
├── mkdocs.yml                    # Configuração do MkDocs
├── requirements.txt              # Dependências do projeto
└── README.md
```

## Como Começar

1. **Crie o ambiente virtual:**
   ```powershell
   python -m venv venv
   ```

2. **Ative o ambiente virtual:**
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   > *Se receber um erro de permissão de script, execute:*
   > `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`

3. **Instale as dependências:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Execute o script de carga inicial:**
   ```powershell
   python src/data/raw.py
   ```

## Comandos Úteis (Makefile)

| Comando | Descrição |
|---------|-----------|
| `make install` | Instala as dependências |
| `make data` | Executa o download e carga dos dados |
| `make test` | Roda os testes unitários |
| `make docs-serve` | Inicia o servidor local de documentação |
| `make docs-build` | Gera o site estático de documentação |
| `make clean` | Remove caches e artefatos temporários |
