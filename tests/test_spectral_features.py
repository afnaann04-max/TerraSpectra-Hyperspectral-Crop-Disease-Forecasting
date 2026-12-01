
import unittest

import numpy as np

from terraspectra.spectral_features import (
    extract_band_features,
)

class TestExtractBandFeatures(unittest.TestCase):

    def setUp(self):
        self.spectra = np.array([
            [0.1, 0.2, 0.3, 0.4],
            [0.5, 0.6, 0.7, 0.8],
        ])

        self.wavelengths = np.array([
            400.0, 500.0, 600.0, 700.0
        ])

    def test_extracts_mean_for_wavelength_range(self):
        result = extract_band_features(
            self.spectra,
            self.wavelengths,
            {"visible_mean": (400, 600)},
        )

        np.testing.assert_allclose(
            result["visible_mean"],
            [0.2, 0.6],
        )

    def test_range_boundaries_are_inclusive(self):
        result = extract_band_features(
            self.spectra,
            self.wavelengths,
            {"boundary_mean": (500, 600)},
        )

        np.testing.assert_allclose(
            result["boundary_mean"],
            [0.25, 0.65],
        )

    def test_extracts_multiple_features(self):
        result = extract_band_features(
            self.spectra,
            self.wavelengths,
            {
                "lower_mean": (400, 500),
                "upper_mean": (600, 700),
            },
        )

        self.assertEqual(
            set(result),
            {"lower_mean", "upper_mean"},
        )

        np.testing.assert_allclose(
            result["lower_mean"],
            [0.15, 0.55],
        )

        np.testing.assert_allclose(
            result["upper_mean"],
            [0.35, 0.75],
        )

    def test_rejects_one_dimensional_spectra(self):
        with self.assertRaises(ValueError):
            extract_band_features(
                [0.1, 0.2, 0.3, 0.4],
                self.wavelengths,
                {"feature": (400, 600)},
            )

    def test_rejects_empty_spectra(self):
        with self.assertRaises(ValueError):
            extract_band_features(
                np.empty((0, 4)),
                self.wavelengths,
                {"feature": (400, 600)},
            )

    def test_rejects_wavelength_count_mismatch(self):
        with self.assertRaises(ValueError):
            extract_band_features(
                self.spectra,
                [400, 500],
                {"feature": (400, 600)},
            )

    def test_rejects_non_finite_spectra(self):
        spectra = self.spectra.copy()
        spectra[0, 0] = np.nan

        with self.assertRaises(ValueError):
            extract_band_features(
                spectra,
                self.wavelengths,
                {"feature": (400, 600)},
            )

    def test_rejects_non_finite_wavelengths(self):
        wavelengths = self.wavelengths.copy()
        wavelengths[0] = np.inf

        with self.assertRaises(ValueError):
            extract_band_features(
                self.spectra,
                wavelengths,
                {"feature": (400, 600)},
            )

    def test_rejects_duplicate_wavelengths(self):
        wavelengths = [400, 500, 500, 700]

        with self.assertRaises(ValueError):
            extract_band_features(
                self.spectra,
                wavelengths,
                {"feature": (400, 600)},
            )

    def test_rejects_empty_band_ranges(self):
        with self.assertRaises(ValueError):
            extract_band_features(
                self.spectra,
                self.wavelengths,
                {},
            )

    def test_rejects_reversed_wavelength_range(self):
        with self.assertRaises(ValueError):
            extract_band_features(
                self.spectra,
                self.wavelengths,
                {"feature": (600, 400)},
            )

    def test_rejects_range_without_matching_bands(self):
        with self.assertRaises(ValueError):
            extract_band_features(
                self.spectra,
                self.wavelengths,
                {"feature": (800, 900)},
            )

if __name__ == "__main__":
    unittest.main()