# Meli Data Challenge 2020 - Machine Learning Study

Projeto focado no desenvolvimento de um modelo de Machine Learning para o desafio da Mercado Livre (2020).

## Estrutura do Projeto

- `data/`: Armazena os datasets.
    - `raw/`: Dados originais sem modificações.
    - `processed/`: Dados limpos e transformados prontos para modelagem.
- `notebooks/`: Jupyter notebooks para experimentação e EDA.
- `src/`: Código fonte modularizado.
    - `data/`: Scripts para download e processamento de dados.
    - `features/`: Scripts para engenharia de atributos.
    - `models/`: Scripts para treinamento e avaliação de modelos.
- `requirements.txt`: Lista de dependências.

## Como começar

1. **Crie o ambiente virtual:**
   ```powershell
   python -m venv venv
   ```

2. **Ative o ambiente virtual:**
   No Windows (PowerShell):
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   *Nota: Se receber um erro de permissão de script, execute:* `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`

3. **Instale as dependências:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Execute o script de carga inicial:**
   ```powershell
   python src/data/load_data.py
   ```
