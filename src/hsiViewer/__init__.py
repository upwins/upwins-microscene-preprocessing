"""Interactive hyperspectral viewer and ROI tools (PyQt5).

VENDORED COPY -- do not edit here.

`upwins-hsi-preprocessing/src/hsiViewer/` is the source of truth for this
package; this is a verbatim synced copy of it. Fix bugs there and re-sync rather
than patching this copy, or the two diverge.

`upwins-veg-classifier` is NOT the same arrangement, despite what this note used
to say. It ships a small dependency-free stand-in that defines only `ROIs_class`,
so it can unpickle ROI files without the PyQt5 stack; it has no viewer to sync.
Only this repo carries a full vendored copy.

The import name `hsiViewer` is load-bearing: every ROI pickle on disk records its
class as `hsiViewer.hsi_viewer_ROI.ROIs_class`, so renaming this package silently
breaks unpickling of existing ROI files, both here and in
`upwins-veg-classifier`.
"""
