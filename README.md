# UPWINS Microscene Preprocessing

Turn raw microscene hyperspectral imagery into labeled ROI spectra for the
`upwins-veg-classifier`. Three steps:

1. **Convert to reflectance** — crop the cube, average a dark frame and an
   in-scene white reference panel, and divide → reflectance.
2. **Create ROIs** — draw and save labeled regions on the reflectance image.
3. **Analyze ROIs** *(optional)* — class mean spectra, PCA/LDA scatterplots, and
   Mahalanobis separability. A diagnostic on the ROIs from step 2; it writes
   nothing, and the classifier hand-off does not depend on it.

Companion repos: **`upwins-hsi-preprocessing`** (the same pipeline for airborne
imagery, calibrated from in-scene tarps) and **`upwins-veg-classifier`**
(training and prediction, the consumer of this repo's outputs).

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate     # or use the devcontainer
pip install -r requirements.txt
pip install -e .                                      # makes `upwins_microscene` importable
jupyter lab                                           # launch from the repo root or notebooks/
```

> The devcontainer does the two install steps for you. On Windows, if you would
> rather run natively than in the container — the hsiViewer draws faster without a
> display server in the way — see [`docs/windows_native_setup.md`](docs/windows_native_setup.md).

> Notebooks 01 and 02 open the interactive **hsiViewer** (PyQt), so they need a
> desktop/display session. **Nothing ships in this repo** — no imagery, no dark
> frames, no ROI pickles (see [Data](#data)) — so the notebooks do not run from a
> bare clone.

| Notebook | What it does |
|----------|--------------|
| `notebooks/01_convert_to_reflectance.ipynb` | Dark frame + white-reference panel → reflectance. |
| `notebooks/02_create_rois.ipynb` | Draw and save labeled ROIs on a reflectance image. |
| `notebooks/03_roi_analysis.ipynb` | *(optional)* ROI spectra, PCA/LDA scatterplots, Mahalanobis separability. |

Each code cell has a short markdown cell above it explaining what it does, so
the notebooks double as a written walkthrough. If you're recording or following
the tutorial videos, `docs/recording_runbook.md` is the high-level guide.

## Layout

```
config.yaml              Paths and settings. Notebook 01's crop and white-reference
                         bounds are the deliberate exception -- you tune those by eye
                         in the notebook cells that draw them.
notebooks/               The three deliverable notebooks (run in order).
src/upwins_microscene/   Importable support code (installed via `pip install -e .`).
src/hsiViewer/           Interactive PyQt viewer + ROI tools. Import path kept as `hsiViewer`
                         so ROI pickles (recorded as hsiViewer.hsi_viewer_ROI) load.
data/                    Not committed -- your imagery, dark frames and ROI pickles go
                         here; see docs/data.md.
docs/                    Data guide, recording runbook, and the Windows-native
                         setup (the fallback to the devcontainer).
```

## Data

**Nothing ships in this repo** — no imagery, no dark frames, no ROI pickles. You
supply your own, so the notebooks do not run from a bare clone. Paths and
settings are in `config.yaml`; name your raw cube, its dark frame and its
quicklook there (the placeholders sit under `data/`, which is gitignored). See
`docs/data.md` for the expected layout and `docs/recording_runbook.md` for the
tutorial guide.

### If you use the devcontainer

`.devcontainer/` bind-mounts an external data directory over the repo's `data/`:

```
source=${localEnv:HOME}/projects/upwins/data  ->  /workspaces/upwins-microscene-preprocessing/data
```

**The host path is hardcoded.** Edit that `mounts` line in
`.devcontainer/devcontainer.json` if your data is not at `~/projects/upwins/data`,
or Docker silently creates an empty directory and the notebooks fail with
missing-file errors. See `docs/data.md`.

## Acknowledgment

This material is based upon work supported by the National Science Foundation
under Grant No. 2319470.
