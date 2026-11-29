"""Baixa o dataset de imóveis da Califórnia e extrai em data/ (fora do git).

Uso:
    uv run python cap02_projeto_ponta_a_ponta/fetch_housing_data.py
"""

import tarfile
import urllib.request
from pathlib import Path

DOWNLOAD_ROOT = "https://raw.githubusercontent.com/ageron/handson-ml2/master/"
HOUSING_URL = DOWNLOAD_ROOT + "datasets/housing/housing.tgz"

# data/ fica na raiz do repositório, independentemente de onde o script roda
HOUSING_PATH = Path(__file__).resolve().parent.parent / "data"


def fetch_housing_data(housing_url: str = HOUSING_URL, housing_path: Path = HOUSING_PATH) -> None:
    housing_path.mkdir(parents=True, exist_ok=True)
    tgz_path = housing_path / "housing.tgz"
    if not tgz_path.exists():
        urllib.request.urlretrieve(housing_url, tgz_path)
    with tarfile.open(tgz_path) as housing_tgz:
        housing_tgz.extractall(path=housing_path, filter="data")


def load_housing_data(housing_path: Path = HOUSING_PATH) -> "pd.DataFrame":
    """Carrega housing.csv em um DataFrame (baixa os dados se ainda não existirem)."""
    import pandas as pd

    csv_path = housing_path / "housing.csv"
    if not csv_path.exists():
        fetch_housing_data()
    return pd.read_csv(csv_path)


if __name__ == "__main__":
    fetch_housing_data()
    print(f"Dataset extraído em: {HOUSING_PATH}")
