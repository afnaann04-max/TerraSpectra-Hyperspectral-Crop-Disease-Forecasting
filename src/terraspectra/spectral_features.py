
import numpy as np


def extract_band_features(
    spectra,
    wavelengths,
    band_ranges,
):
    """
    Extract mean spectral values for specified wavelength ranges.

    Parameters
    ----------
    spectra:
        2D array with shape (samples, spectral_bands).
    wavelengths:
        1D array containing the wavelength for each band.
    band_ranges:
        Dictionary mapping feature names to
        (minimum_wavelength, maximum_wavelength).

    Returns
    -------
    dict
        Feature names mapped to arrays of mean values,
        one value per sample.
    """

    spectra = np.asarray(spectra, dtype=float)
    wavelengths = np.asarray(wavelengths, dtype=float)

    if spectra.ndim != 2:
        raise ValueError(
            "spectra must be a two-dimensional array."
        )

    if spectra.shape[0] == 0 or spectra.shape[1] == 0:
        raise ValueError(
            "spectra cannot contain empty dimensions."
        )

    if wavelengths.ndim != 1:
        raise ValueError(
            "wavelengths must be a one-dimensional array."
        )

    if len(wavelengths) != spectra.shape[1]:
        raise ValueError(
            "wavelength count must match the number of spectral bands."
        )

    if not np.all(np.isfinite(spectra)):
        raise ValueError(
            "spectra must contain only finite values."
        )

    if not np.all(np.isfinite(wavelengths)):
        raise ValueError(
            "wavelengths must contain only finite values."
        )

    if len(np.unique(wavelengths)) != len(wavelengths):
        raise ValueError(
            "wavelengths must not contain duplicates."
        )

    if not isinstance(band_ranges, dict) or not band_ranges:
        raise ValueError(
            "band_ranges must be a non-empty dictionary."
        )

    features = {}

    for feature_name, wavelength_range in band_ranges.items():
        if not isinstance(feature_name, str) or not feature_name:
            raise ValueError(
                "feature names must be non-empty strings."
            )

        if (
            not isinstance(wavelength_range, (tuple, list))
            or len(wavelength_range) != 2
        ):
            raise ValueError(
                "each wavelength range must contain two values."
            )

        lower, upper = wavelength_range

        if (
            not np.isfinite(lower)
            or not np.isfinite(upper)
            or lower > upper
        ):
            raise ValueError(
                "wavelength range must be finite and ordered."
            )

        selected = (
            (wavelengths >= lower)
            & (wavelengths <= upper)
        )

        if not np.any(selected):
            raise ValueError(
                f"No spectral bands found for feature '{feature_name}'."
            )

        features[feature_name] = np.mean(
            spectra[:, selected],
            axis=1,
        )

    return features
