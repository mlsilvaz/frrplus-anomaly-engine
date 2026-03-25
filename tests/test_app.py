import unittest
from unittest.mock import patch

from pydantic import ValidationError

from service.app import BatchInput, TransactionInput, health, predict, predict_batch


class AppRoutesTestCase(unittest.TestCase):
    def test_health_returns_ok(self):
        self.assertEqual(health(), {"status": "ok"})

    @patch("service.app.predict_outlier", return_value=-1)
    def test_predict_returns_outlier_payload(self, mock_predict_outlier):
        payload = TransactionInput(features=[1000, 5, 1500, 0])

        self.assertEqual(
            predict(payload),
            {"is_outlier": True, "raw_label": -1},
        )
        mock_predict_outlier.assert_called_once_with(payload.features)

    @patch("service.app.predict_outlier", return_value=1)
    def test_predict_returns_normal_payload(self, mock_predict_outlier):
        payload = TransactionInput(features=[800, 6, 1200, 0])

        self.assertEqual(
            predict(payload),
            {"is_outlier": False, "raw_label": 1},
        )
        mock_predict_outlier.assert_called_once_with(payload.features)

    def test_predict_rejects_feature_list_with_wrong_length(self):
        with self.assertRaises(ValidationError):
            TransactionInput(features=[1, 2, 3])

    def test_predict_rejects_missing_features(self):
        with self.assertRaises(ValidationError):
            TransactionInput()

    @patch("service.app.predict_outliers", return_value=[1, -1])
    def test_predict_batch_returns_mapped_results(self, mock_predict_outliers):
        payload = BatchInput(
            items=[
                [1000, 5, 1500, 0],
                [30000, 1, 5000, 1],
            ]
        )

        self.assertEqual(
            predict_batch(payload),
            {
                "count": 2,
                "results": [
                    {
                        "index": 0,
                        "is_outlier": False,
                        "raw_label": 1,
                        "features": [1000, 5, 1500, 0],
                    },
                    {
                        "index": 1,
                        "is_outlier": True,
                        "raw_label": -1,
                        "features": [30000, 1, 5000, 1],
                    },
                ],
            },
        )
        mock_predict_outliers.assert_called_once_with(payload.items)

    def test_predict_batch_rejects_empty_items(self):
        with self.assertRaises(ValidationError):
            BatchInput(items=[])

    def test_predict_batch_rejects_inner_lists_with_wrong_length(self):
        with self.assertRaises(ValidationError):
            BatchInput(items=[[1, 2], [3, 4, 5]])


if __name__ == "__main__":
    unittest.main()
