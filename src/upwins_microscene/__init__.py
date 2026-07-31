"""Support code for the UPWINS microscene preprocessing notebooks.

Installed onto the import path by `pip install -e .`, so the notebooks in
`notebooks/` can import it without any `sys.path` mutation or `os.chdir`.

Modules:

- `file_search`  -- locate the image, dark-frame and preview files in a
                    collection directory.
- `display`      -- RGB rendering, ROI mask grids, and ROI overlays.
- `reflectance`  -- white-reference/dark-frame conversion and its geometry guards.
- `roi_stats`    -- class means, whitening, and Mahalanobis distances.
"""
