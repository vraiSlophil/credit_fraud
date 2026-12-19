"""Dataset loading."""

import pandas as pd

from credit_fraud.config import RAW_DATA_PATH


def load_raw_data() -> pd.DataFrame:
    """Load the raw Kaggle dataset, without any cleaning."""
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_DATA_PATH}. See the README for download instructions."
        )
    return pd.read_csv(RAW_DATA_PATH)
