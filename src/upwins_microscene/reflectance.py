"""White-reference / dark-frame conversion of a microscene cube to reflectance.

The conversion is, per pixel `(r, c)` and band `b`:

    reflectance[r,c,b] = (counts[r,c,b] - dark_mean[b]) / (white[c,b] - dark_mean[b])

where `dark_mean` is the dark cube averaged over every row and column (one value
per band) and `white` is the white-reference rows of the cropped cube averaged
over rows (one value per column and band).

**The arithmetic here is exactly what `research_UPWINS_Microscene`'s notebook 1
did**, to the bit. Only the implementation changed: a double Python loop over
columns and bands became a single broadcast expression. Every operation is
elementwise, so there is no reduction whose accumulation order could differ, and
the pre-allocated float64 destination is kept so the result dtype is unchanged.

Three known properties of the formula are deliberately left alone, and are
flagged rather than fixed (they are recorded in AUDIT_HANDOFF.md, finding B4):

1. The dark correction is a **scalar per band** while the white reference is
   resolved **per column** -- two different spatial resolutions in one formula.
2. A near-zero denominator produces `inf`/`NaN`, which propagate into the saved
   cube. `to_reflectance` counts and reports them; it substitutes nothing.
3. The output is not clipped, so physically impossible reflectance is not
   flagged.

Changing any of those changes every number the pipeline produces, so it needs an
explicit decision, not a refactor.
"""
import numpy as np


def check_geometry(raw_shape, crop_rows, crop_cols, white_ref_rows):
    """Raise if the crop and white-reference bounds do not fit.

    A bad crop otherwise yields a silently wrong calibration: the white
    reference is read from whatever rows happen to land at those indices. Every
    message names the variable at fault and the notebook 01 section that sets it
    (the bounds are tuned by eye there, not configured in `config.yaml`).

    `raw_shape` is the shape of the **uncropped** cube. `crop_rows`/`crop_cols`
    index that cube; `white_ref_rows` indexes the **cropped** one.

    Note what is *not* checked: that the white reference panel physically spans
    the full width of the crop. That is a property of the imagery, not of the
    bounds themselves, so there is nothing to compare it against -- it stays a
    thing to confirm by eye on the preview figure.
    """
    n_rows, n_cols = raw_shape[0], raw_shape[1]

    if not 0 <= crop_rows[0] < crop_rows[1] <= n_rows:
        raise ValueError(
            f"crop_rows = {list(crop_rows)} (notebook 01, section 2) does not fit the image, "
            f"which has {n_rows} rows. Needs 0 <= first < second <= {n_rows}.")
    if not 0 <= crop_cols[0] < crop_cols[1] <= n_cols:
        raise ValueError(
            f"crop_cols = {list(crop_cols)} (notebook 01, section 2) does not fit the image, "
            f"which has {n_cols} columns. Needs 0 <= first < second <= {n_cols}.")

    n_cropped_rows = crop_rows[1] - crop_rows[0]
    if white_ref_rows[0] >= white_ref_rows[1]:
        raise ValueError(
            f"white_ref_rows = {list(white_ref_rows)} (notebook 01, section 4) is "
            f"empty or reversed: the first row must be less than the second.")
    if not 0 <= white_ref_rows[0] < white_ref_rows[1] <= n_cropped_rows:
        raise ValueError(
            f"white_ref_rows = {list(white_ref_rows)} (notebook 01, section 4) lies "
            f"outside the cropped image, which has {n_cropped_rows} rows "
            f"(crop_rows = {list(crop_rows)}). white_ref_rows indexes the CROPPED "
            f"image, not the raw one.")


def to_reflectance(imArr_cropped, im_FPA, image_dark_mean, verbose=True):
    """Convert a cropped cube to reflectance against the white reference.

    - `imArr_cropped`   -- the cropped raw cube, ``(rows, cols, bands)``.
    - `im_FPA`          -- the white-reference rows averaged over rows,
                           ``(cols, bands)``.
    - `image_dark_mean` -- the dark cube averaged over rows and columns,
                           ``(bands,)``.

    Returns a float64 cube the shape of `imArr_cropped`.

    Reports (and does not repair) any non-finite output, which is what a
    near-zero denominator produces. Nothing is substituted and nothing is
    clipped -- see this module's docstring.
    """
    nr, nc, nb = imArr_cropped.shape
    im_ref = np.zeros((nr, nc, nb))
    # (nr,nc,nb) - (nb,) -> (nr,nc,nb);  (nc,nb) - (nb,) -> (nc,nb), broadcast
    # over rows. Assigning through im_ref[:] rather than rebinding im_ref keeps
    # the float64 destination, so the result dtype matches the original loop's.
    im_ref[:] = (imArr_cropped - image_dark_mean) / (im_FPA - image_dark_mean)

    n_bad = int(np.count_nonzero(~np.isfinite(im_ref)))
    if verbose and n_bad:
        print(f'WARNING: {n_bad} of {im_ref.size} reflectance values are inf or NaN '
              f'({100.0 * n_bad / im_ref.size:.4f}%). This means the white reference '
              f'and the dark frame were nearly equal for those columns/bands. '
              f'Nothing has been substituted or clipped -- these values are saved as '
              f'they are, and will reach anything downstream that reads the cube.')
    return im_ref
