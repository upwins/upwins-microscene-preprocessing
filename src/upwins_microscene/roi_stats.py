"""Class statistics over ROI spectra: means, whitening, LDA, Mahalanobis.

Extracted from notebook 3 of `research_UPWINS_Microscene`, where cells 28 and 30
carried ~90% identical copies of the Mahalanobis code. They are not quite
duplicates: one scores the ROI spectra themselves (for the separability
histograms), the other scores every pixel in the image (for the per-class
probability images). Both are `mahalanobis_distances` here, differing only in
what is passed as `data`. The two LDA cells are likewise the same computation
with two different between-class weightings (`balanced`).

Every numerical constant is carried over unchanged: the eigenvalue truncation
tolerances (1e-6 pooled, 1e-8 per class and for LDA) and the 100-spectrum
threshold below which a class falls back to the pooled whitening.
"""
import numpy as np


def class_means(spectra, spectra_names, roi_names):
    """``{name: mean spectrum}`` for each class in `roi_names`."""
    return {name: np.mean(spectra[spectra_names == name, :], axis=0)
            for name in roi_names}


def pooled_covariance(spectra, spectra_names, roi_names, nSpec=None):
    """Class covariances pooled by class size -- LDA's within-class scatter S_W.

    `nSpec` is the denominator each class's weight is taken over; it defaults to
    the number of spectra given. Notebook 03 passes the full spectrum count even
    when `roi_names` is a subset, which is why it is a parameter.
    """
    if nSpec is None:
        nSpec = spectra.shape[0]
    nb = spectra.shape[1]
    C = np.zeros((nb, nb))
    for name in roi_names:
        class_spectra = spectra[spectra_names == name, :]
        C_class = np.cov(class_spectra.T)
        nSpec_class = class_spectra.shape[0]
        # weighted by the fraction of total pixels that come from this class
        C = C + (nSpec_class / nSpec) * C_class
    return C


def whitening_matrix(C, tol, return_eigenvalues=False):
    """Whitening matrix for a covariance, with small eigenvalues truncated.

    Eigenvalues below `tol` are raised to `tol` before inverting, which
    stabilizes the inverse of a covariance that is rank-deficient (as a
    hyperspectral class covariance built from a few hundred pixels always is).

    With `return_eigenvalues`, also returns the eigenvalues **before**
    truncation -- what the notebook plots to judge how stable the inverse is.
    """
    evals, evecs = np.linalg.eig(C)
    untruncated = evals.copy()
    evals = evals.copy()
    evals[evals < tol] = tol
    DiagMatrix = np.diag(evals ** (-1 / 2))
    W = np.matmul(evecs, DiagMatrix)
    return (W, untruncated) if return_eigenvalues else W


def between_class_scatter(means, mu, roi_names, spectra_names=None, balanced=False):
    """LDA's between-class scatter S_b: the covariance of the class means.

    `balanced=False` (the default) weights each class by its pixel count, which
    is the right formula for an imbalanced set of ROIs. `balanced=True` weights
    every class equally (1/nClasses). Notebook 03 uses the count weighting for
    the all-class LDA and the balanced one for the vegetation-only subset;
    both weightings are carried over exactly as they were.
    """
    nb = len(mu)
    Cb = np.zeros((nb, nb))
    for name in roi_names:
        mu_diff = np.reshape((means[name] - mu), (nb, 1))
        weight = (1 / len(roi_names)) if balanced else np.sum(spectra_names == name)
        Cb = Cb + weight * np.matmul(mu_diff, mu_diff.T)
    return Cb


def lda_matrix(C, Cb, tol=10 ** (-8)):
    """The LDA transform matrix from the within- and between-class scatters.

    Returns ``(W_lda, evals)``, where `evals` are the singular values of
    ``pinv(S_W) @ S_b`` **before** truncation -- only the first (nClasses - 1)
    of them are meaningful, which is what the notebook's log-eigenvalue plot is
    there to show.
    """
    evecs, evals, Vt = np.linalg.svd(np.linalg.pinv(C).dot(Cb))
    untruncated = evals.copy()
    evals = evals.copy()
    evals[evals < tol] = tol
    DiagMatrix = np.diag(evals ** (-1 / 2))
    return np.matmul(evecs, DiagMatrix), untruncated


def mahalanobis_distances(data, spectra, spectra_names, roi_names,
                          nSpec=None, tol_pooled=10 ** (-6), tol_class=10 ** (-8),
                          min_class_spectra=100):
    """Mahalanobis distance from every row of `data` to each ROI class.

    - `data`  -- what gets scored: the ROI spectra themselves (the separability
                 histograms) or every pixel of the image reshaped to
                 ``(rows*cols, bands)`` (the probability images). Must have the
                 same number of bands as `spectra`.
    - `spectra`, `spectra_names`, `roi_names` -- the labeled ROI spectra that
                 define the classes.

    Returns ``(len(data), len(roi_names))``, column *i* being the distance to
    `roi_names[i]`.

    A class with fewer than `min_class_spectra` spectra cannot support its own
    covariance, so it falls back to the pooled whitening across all classes.
    """
    if nSpec is None:
        nSpec = spectra.shape[0]
    W_all = whitening_matrix(pooled_covariance(spectra, spectra_names, roi_names, nSpec),
                             tol_pooled)

    MD = np.zeros((data.shape[0], len(roi_names)))
    for i, name in enumerate(roi_names):
        class_spectra = spectra[spectra_names == name, :]
        mu = np.mean(class_spectra, axis=0)
        C = np.cov(class_spectra.T)
        W_this_class = whitening_matrix(C, tol_class)

        if np.sum(spectra_names == name) < min_class_spectra:
            W = W_all
        else:
            W = W_this_class

        MD[:, i] = np.sqrt(np.sum((np.matmul(W.T, (data - mu).T).T) ** 2, axis=1))
    return MD
