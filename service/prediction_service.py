from collections.abc import Iterable


OUTLIER_LABEL = -1


def build_prediction_result(raw_label: int) -> dict[str, int | bool]:
    return {
        "is_outlier": raw_label == OUTLIER_LABEL,
        "raw_label": raw_label,
    }


def build_batch_prediction_result(
    features_batch: list[list[float]],
    labels: Iterable[int],
) -> dict[str, int | list[dict[str, int | bool | list[float]]]]:
    results = [
        {
            "index": index,
            "features": features,
            **build_prediction_result(raw_label),
        }
        for index, (features, raw_label) in enumerate(zip(features_batch, labels))
    ]
    return {"count": len(results), "results": results}
