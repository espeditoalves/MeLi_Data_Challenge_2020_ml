"""Funções utilitárias compartilhadas pelo projeto."""

import os
import logging

# Configuração de logging padrão do projeto
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# --- Caminhos do Projeto ---
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")
DATA_INTERIM_DIR = os.path.join(PROJECT_ROOT, "data", "interim")
DATA_PROCESSED_DIR = os.path.join(PROJECT_ROOT, "data", "processed")
MODELS_DIR = os.path.join(PROJECT_ROOT, "models")


def ensure_dirs_exist():
    """Cria os diretórios de dados e modelos caso não existam."""
    for d in [DATA_RAW_DIR, DATA_INTERIM_DIR, DATA_PROCESSED_DIR, MODELS_DIR]:
        os.makedirs(d, exist_ok=True)
        logger.debug(f"Diretório garantido: {d}")
