
import numpy as np
from scipy.stats import ks_2samp


def calculate_psi(reference, current, bins=10):

    reference = np.asarray(reference, dtype=float)
    current = np.asarray(current, dtype=float)

    if len(reference) == 0 or len(current) == 0:
        raise ValueError("Both datasets must contain data.")

    edges = np.unique(
        np.quantile(
            reference,
            np.linspace(0, 1, bins + 1)
        )
    )

    if len(edges) < 2:
        return 0.0

    edges[0] = -np.inf
    edges[-1] = np.inf

    ref = np.histogram(reference, edges)[0] / len(reference)
    cur = np.histogram(current, edges)[0] / len(current)

    ref = np.clip(ref, 1e-4, None)
    cur = np.clip(cur, 1e-4, None)

    return float(
        np.sum((cur - ref) * np.log(cur / ref))
    )


def drift_report(name, reference, current):

    psi = calculate_psi(reference, current)
    ks = ks_2samp(reference, current)

    status = (
        "stable" if psi < 0.10
        else "watch" if psi < 0.25
        else "ALERT"
    )

    return {
        "feature": name,
        "psi": round(psi, 4),
        "ks_statistic": round(float(ks.statistic), 4),
        "ks_p_value": round(float(ks.pvalue), 4),
        "status": status
    }

