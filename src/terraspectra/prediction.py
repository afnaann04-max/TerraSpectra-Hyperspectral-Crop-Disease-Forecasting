
import numpy as np


def predict_spectra(
    model,
    spectra,
    low_confidence_threshold=None,
):
    """
    Predict classes for one or more spectral samples.

    Parameters
    ----------
    model:
        A fitted classifier with a predict() method.
    spectra:
        A 2D array with shape (samples, spectral_bands).
    low_confidence_threshold:
        Optional threshold between 0 and 1. Predictions with
        maximum class probability below this value are flagged.

    Returns
    -------
    dict
        Predicted labels, optional probabilities, confidence
        scores, and low-confidence flags.
    """

    spectra = np.asarray(spectra, dtype=float)

    if spectra.ndim != 2:
        raise ValueError(
            "spectra must be a two-dimensional array."
        )

    if spectra.shape[0] == 0 or spectra.shape[1] == 0:
        raise ValueError(
            "spectra cannot contain empty dimensions."
        )

    if not np.all(np.isfinite(spectra)):
        raise ValueError(
            "spectra must contain only finite values."
        )

    if not hasattr(model, "predict"):
        raise TypeError(
            "model must provide a predict() method."
        )

    expected_features = getattr(
        model, "n_features_in_", None
    )

    if (
        expected_features is not None
        and spectra.shape[1] != expected_features
    ):
        raise ValueError(
            "Number of spectral bands does not match "
            "the model's expected feature count."
        )

    if low_confidence_threshold is not None:
        if (
            not np.isfinite(low_confidence_threshold)
            or not 0 <= low_confidence_threshold <= 1
        ):
            raise ValueError(
                "low_confidence_threshold must be "
                "between 0 and 1."
            )

    predictions = np.asarray(model.predict(spectra))

    if predictions.ndim != 1:
        raise ValueError(
            "model.predict() must return one label per sample."
        )

    if len(predictions) != len(spectra):
        raise ValueError(
            "model.predict() returned an unexpected "
            "number of predictions."
        )

    probabilities = None
    confidence = None
    low_confidence = None

    if hasattr(model, "predict_proba"):
        probabilities = np.asarray(
            model.predict_proba(spectra),
            dtype=float,
        )

        if (
            probabilities.ndim != 2
            or probabilities.shape[0] != len(spectra)
        ):
            raise ValueError(
                "model.predict_proba() returned "
                "an invalid shape."
            )

        if not np.all(np.isfinite(probabilities)):
            raise ValueError(
                "Predicted probabilities must be finite."
            )

        if np.any(probabilities < 0) or np.any(
            probabilities > 1
        ):
            raise ValueError(
                "Predicted probabilities must be "
                "between 0 and 1."
            )

        confidence = np.max(probabilities, axis=1)

        if low_confidence_threshold is not None:
            low_confidence = (
                confidence < low_confidence_threshold
            )

    return {
        "predictions": predictions,
        "probabilities": probabilities,
        "confidence": confidence,
        "low_confidence": low_confidence,
    }
