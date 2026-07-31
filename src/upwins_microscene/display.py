"""RGB rendering and ROI display helpers.

`make_rgb` is carried over unchanged from `microscene_functions.py` in
`research_UPWINS_Microscene`; the wavelength targets and the percentile stretch
that were hardcoded there are now parameters, defaulting to the same values.
The unused `spectral`, `pickle`, `os`, `pandas` and `sklearn` imports that file
carried are dropped.

The ROI plots below were duplicated between notebooks 02 and 03; both now call
these.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import colors
import numpy as np


def make_rgb(imArr, wl, stretch=[2, 98], band_targets=[650, 550, 460]):
    """Render a hyperspectral cube as a stretched RGB image.

    Picks the band nearest each wavelength in `band_targets` (red, green, blue,
    in nanometers) and stretches each between the `stretch` percentiles.
    """

    def stretch_arr(arr, stretch):
        low_thresh_val = np.percentile(arr, stretch[0])
        high_thresh_val = np.percentile(arr, stretch[1])
        arr = np.clip(arr, a_min=low_thresh_val, a_max=high_thresh_val)
        arr = arr - np.min(arr)
        arr = arr / np.max(arr)
        return arr

    # get the dimensions of the image array
    nr, nc, nb = imArr.shape

    # determine the indices for the red, green, and blue bands
    index_red_band = np.argmin(np.abs(wl - band_targets[0]))
    index_green_band = np.argmin(np.abs(wl - band_targets[1]))
    index_blue_band = np.argmin(np.abs(wl - band_targets[2]))

    imRGB = np.zeros((nr, nc, 3))
    imRGB[:, :, 0] = stretch_arr(np.squeeze(imArr[:, :, index_red_band]), stretch)
    imRGB[:, :, 1] = stretch_arr(np.squeeze(imArr[:, :, index_green_band]), stretch)
    imRGB[:, :, 2] = stretch_arr(np.squeeze(imArr[:, :, index_blue_band]), stretch)

    return imRGB


def unpack_rois(roiData):
    """Pull the four pieces the notebooks use out of a loaded ROI pickle.

    Returns ``(df, names, colors, masks)``:

    - `df`     -- a DataFrame with one row per ROI pixel; the spectrum starts at
                  column 4.
    - `names`  -- the ROI (class) names.
    - `colors` -- ``colors[name]`` is that class's display color.
    - `masks`  -- ``masks[name]`` is a boolean array the size of the image, True
                  where a pixel belongs to that ROI and False elsewhere.
    """
    return roiData.df, roiData.names, roiData.colors, roiData.masks


def plot_roi_masks(roi_names, roi_masks, ncols=2):
    """Plot each class's ROI mask in a grid (two per row by default)."""
    nClasses = len(roi_names)
    nRowsPlots = int(np.ceil(nClasses / ncols))
    plt.figure(figsize=(8, nRowsPlots * 2))
    for i in range(nClasses):
        name = roi_names[i]
        plt.subplot(nRowsPlots, ncols, i + 1)
        plt.imshow(roi_masks[name])
        plt.xticks([])
        plt.yticks([])
        plt.title(f'ROI Mask for {name}')
        plt.tight_layout()


def plot_rgb_with_rois(imArr, wl, roi_names, roi_colors, roi_masks, title,
                       stretch=[2, 98], band_targets=[650, 550, 460]):
    """Show the image as RGB with every ROI painted in its class color."""
    RGB_image_with_ROIs = make_rgb(imArr, wl, stretch=stretch, band_targets=band_targets)
    for name in roi_names:
        # get the color for this ROI, converted from hex to (r,g,b)
        color = colors.to_rgb(roi_colors[name])
        mask = roi_masks[name]
        # blank the pixels for this ROI
        for i in range(3):
            RGB_image_with_ROIs[:, :, i] = RGB_image_with_ROIs[:, :, i] * (mask == False)
        # set them to the color for this ROI
        for i in range(3):
            RGB_image_with_ROIs[:, :, i] = RGB_image_with_ROIs[:, :, i] + mask * color[i]

    plt.figure(figsize=(10, 10))
    plt.imshow(RGB_image_with_ROIs)
    plt.xticks([])
    plt.yticks([])
    plt.title(title)
    # Legend: one colored patch per ROI name, to the right of the image.
    legend_patches = [mpatches.Patch(color=roi_colors[name], label=name) for name in roi_names]
    plt.legend(handles=legend_patches, loc='center left', bbox_to_anchor=(1, 0.5))
    return RGB_image_with_ROIs
