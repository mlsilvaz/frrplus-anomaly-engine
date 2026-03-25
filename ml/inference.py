import os
from pathlib import Path
from typing import Any, Protocol, cast

import joblib  # type: ignore[import-untyped]
import numpy as np
from numpy.typing import NDArray

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "anomaly_model.pkl")
FEATURE_COUNT = 4


class PredictModel(Protocol):
    def predict(self, value: NDArray[np.float64]) -> NDArray[np.int_]: ...


_model: PredictModel | None = None


def get_model() -> PredictModel:
    global _model
    if _model is None:
        _ensure_model_exists(MODEL_PATH)
        loaded_model = cast(Any, joblib).load(MODEL_PATH)
        _model = cast(PredictModel, loaded_model)
    model = _model
    if model is None: # type: ignore
        raise RuntimeError("Model failed to load.")
    return model


def _ensure_model_exists(model_path: str) -> None:
    if not Path(model_path).exists():
        raise FileNotFoundError(
            f"Model not found  {model_path}. "
            f"Execute first ml/train_model.py"
        )


def _to_single_record_input(record: list[int | float]) -> NDArray[np.float64]:
    if len(record) != FEATURE_COUNT:
        raise ValueError(
            f"Expected {FEATURE_COUNT} features, received {len(record)}."
        )
    return np.asarray(record, dtype=float).reshape(1, -1)


def _to_batch_input(records: list[list[float]]) -> NDArray[np.float64]:
    if not records:
        return np.empty((0, FEATURE_COUNT), dtype=float)

    invalid_lengths = [
        index
        for index, record in enumerate(records)
        if len(record) != FEATURE_COUNT
    ]
    if invalid_lengths:
        raise ValueError(
            f"Each record must contain exactly {FEATURE_COUNT} features. "
            f"Invalid record indexes: {invalid_lengths}."
        )

    return np.asarray(records, dtype=float).reshape(-1, FEATURE_COUNT)


def _predict_labels(
    model: PredictModel,
    model_input: NDArray[np.float64],
) -> list[int]:
    return [int(label) for label in model.predict(model_input)]


def predict_outlier(record: list[int | float]) -> int:
    model = get_model()
    return _predict_labels(model, _to_single_record_input(record))[0]


def predict_outliers(records: list[list[float]]) -> list[int]:
    if not records:
        return []

    model = get_model()
    return _predict_labels(model, _to_batch_input(records))
