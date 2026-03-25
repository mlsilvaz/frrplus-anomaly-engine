import unittest
from unittest.mock import patch

import numpy as np

import ml.inference as inference


class DummyModel:
    def __init__(self, predictions):
        self.predictions = np.array(predictions)
        self.inputs = []

    def predict(self, value):
        self.inputs.append(value)
        return self.predictions


class InferenceTestCase(unittest.TestCase):
    def setUp(self):
        inference._model = None

    def tearDown(self):
        inference._model = None

    @patch("ml.inference.Path.exists", return_value=True)
    @patch("ml.inference.joblib.load")
    def test_get_model_loads_once_and_caches(self, mock_load, mock_exists):
        model = object()
        mock_load.return_value = model

        first = inference.get_model()
        second = inference.get_model()

        self.assertIs(first, model)
        self.assertIs(second, model)
        mock_exists.assert_called_once_with()
        mock_load.assert_called_once_with(inference.MODEL_PATH)

    @patch("ml.inference.Path.exists", return_value=False)
    def test_get_model_raises_when_model_file_is_missing(self, mock_exists):
        with self.assertRaises(FileNotFoundError) as context:
            inference.get_model()

        self.assertIn("Model not found", str(context.exception))
        mock_exists.assert_called_once_with()

    @patch("ml.inference.get_model")
    def test_predict_outlier_reshapes_single_record_and_returns_int(
        self,
        mock_get_model,
    ):
        model = DummyModel([-1])
        mock_get_model.return_value = model

        result = inference.predict_outlier([1000, 5, 1500, 0])

        self.assertEqual(result, -1)
        self.assertEqual(model.inputs[0].shape, (1, 4))
        np.testing.assert_array_equal(
            model.inputs[0],
            np.array([[1000, 5, 1500, 0]]),
        )

    @patch("ml.inference.get_model")
    def test_predict_outliers_passes_batch_and_returns_python_ints(
        self,
        mock_get_model,
    ):
        model = DummyModel([1, -1, 1])
        mock_get_model.return_value = model

        result = inference.predict_outliers(
            [
                [1000, 5, 1500, 0],
                [30000, 1, 5000, 1],
                [800, 6, 1200, 0],
            ]
        )

        self.assertEqual(result, [1, -1, 1])
        self.assertTrue(all(isinstance(item, int) for item in result))
        self.assertEqual(model.inputs[0].shape, (3, 4))

    @patch("ml.inference.get_model")
    def test_predict_outliers_handles_empty_predictions(self, mock_get_model):
        model = DummyModel([])
        mock_get_model.return_value = model

        result = inference.predict_outliers([])

        self.assertEqual(result, [])
        self.assertEqual(model.inputs, [])

    def test_predict_outlier_rejects_wrong_feature_count(self):
        with self.assertRaises(ValueError) as context:
            inference.predict_outlier([1, 2, 3])

        self.assertIn("Expected 4 features", str(context.exception))

    def test_predict_outliers_rejects_inconsistent_feature_count(self):
        with self.assertRaises(ValueError) as context:
            inference.predict_outliers([[1000, 5, 1500, 0], [1, 2]])

        self.assertIn("Invalid record indexes: [1]", str(context.exception))


if __name__ == "__main__":
    unittest.main()
