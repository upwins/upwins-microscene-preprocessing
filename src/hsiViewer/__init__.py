"""Interactive hyperspectral viewer and ROI tools (PyQt5).

VENDORED COPY -- do not edit here.

`upwins-hsi-preprocessing/src/hsiViewer/` is the source of truth for this
package; this is a synced copy of it (the same arrangement `upwins-veg-classifier`
uses). Fix bugs there and re-sync rather than patching this copy, or the three
repos drift apart.

The import name `hsiViewer` is load-bearing: every ROI pickle on disk records its
class as `hsiViewer.hsi_viewer_ROI.ROIs_class`, so renaming this package silently
breaks unpickling of existing ROI files, both here and in
`upwins-veg-classifier`.
"""
