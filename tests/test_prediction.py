
import unittest

import numpy as np

from terraspectra.prediction import predict_spectra


class MockClassifier:
    def __init__(self):
        self.n_features_in_ = 3

    def predict(self, spectra):
        return np.array(["healthy", "infected"][:len(spectra)])

    def predict_proba(self, spectra):
        return np.array(
            [
                [0.9, 0.1],
                [0.3, 0.7],
            ][:len(spectra)]
        )


class MockClassifierWithoutProbabilities:
    n_features_in_ = 3

    def predict(self, spectra):
        return np.array(["healthy"] * len(spectra))


class TestPredictSpectra(unittest.TestCase):
    def setUp(self):
        self.model = MockClassifier()
        self.spectra = np.array(
            [
                [0.1, 0.2, 0.3],
                [0.4, 0.5, 0.6],
            ]
        )

    def test_returns_predicted_labels(self):
        result = predict_spectra(
            self.model, self.spectra
        )

        np.testing.assert_array_equal(
            result["predictions"],
            ["healthy", "infected"],
        )

    def test_returns_probabilities(self):
        result = predict_spectra(
            self.model, self.spectra
        )

        np.testing.assert_allclose(
            result["probabilities"],
            [[0.9, 0.1], [0.3, 0.7]],
        )

    def test_returns_confidence_scores(self):
        result = predict_spectra(
            self.model, self.spectra
        )

        np.testing.assert_allclose(
            result["confidence"],
            [0.9, 0.7],
        )

    def test_flags_low_confidence_predictions(self):
        result = predict_spectra(
            self.model,
            self.spectra,
            low_confidence_threshold=0.8,
        )

        np.testing.assert_array_equal(
            result["low_confidence"],
            [False, True],
        )

    def test_no_threshold_means_no_confidence_flags(self):
        result = predict_spectra(
            self.model, self.spectra
        )

        self.assertIsNone(result["low_confidence"])

    def test_model_without_predict_proba(self):
        model = MockClassifierWithoutProbabilities()

        result = predict_spectra(
            model, self.spectra
        )

        self.assertIsNone(result["probabilities"])
        self.assertIsNone(result["confidence"])
        self.assertIsNone(result["low_confidence"])

    def test_rejects_wrong_number_of_bands(self):
        spectra = np.ones((2, 4))

        with self.assertRaises(ValueError):
            predict_spectra(self.model, spectra)

    def test_rejects_one_dimensional_input(self):
        spectra = np.array([0.1, 0.2, 0.3])

        with self.assertRaises(ValueError):
            predict_spectra(self.model, spectra)

    def test_rejects_empty_input(self):
        spectra = np.empty((0, 3))

        with self.assertRaises(ValueError):
            predict_spectra(self.model, spectra)

    def test_rejects_non_finite_values(self):
        spectra = np.array(
            [[0.1, np.nan, 0.3]]
        )

        with self.assertRaises(ValueError):
            predict_spectra(self.model, spectra)

    def test_rejects_invalid_threshold(self):
        with self.assertRaises(ValueError):
            predict_spectra(
                self.model,
                self.spectra,
                low_confidence_threshold=1.5,
            )

    def test_rejects_model_without_predict(self):
        with self.assertRaises(TypeError):
            predict_spectra(
                object(), self.spectra
            )


if __name__ == "__main__":
    unittest.main()
