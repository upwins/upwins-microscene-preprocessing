# Recording Runbook — Microscene Preprocessing Tutorial (Video 3)

A high-level guide to follow **while recording**: a raw microscene collection →
reflectance → labeled ROIs → a separability read on those ROIs. The detailed
narration is already in the notebooks (the markdown cell above each code cell is
your script); this runbook gives the running order, the beats to emphasize, and
the gotchas.

> **Scope.** This is **Video 3** of the series. **Video 1** is
> `upwins-hsi-preprocessing` (airborne imagery, calibrated from in-scene tarps)
> and **Video 2** is `upwins-veg-classifier` (training and prediction). This
> video covers the benchtop microscene path — a white reference panel and a dark
> frame instead of tarps and an empirical line — and it hands its outputs to the
> same Video 2 repo.

> **Interactive steps.** Notebooks 01 and 02 open the **hsiViewer** (a PyQt
> window) — those are live, on-camera demonstrations, not run-all-cells steps.
> Notebook 02's ROI drawing is the heart of this video. Have your mouse ready.

---

## 0. Before you hit record

- [ ] `pip install -r requirements.txt && pip install -e .` in a clean env (or open the devcontainer). PyQt5 + pyqtgraph must work — you need a desktop/display session for the viewer. If the viewer redraws sluggishly through the container's display server, `docs/windows_native_setup.md` sets the same environment up natively on Windows; the notebooks and `config.yaml` are unchanged either way.
- [ ] Set `config.yaml` for your **real** collection (see *config.yaml in brief* below): `raw_image_hdr`, `dark_image_hdr`, `preview_png`.
- [ ] Confirm the data is reachable: a raw microscene cube with the white panel in frame, its `.png` quicklook, and the matching dark frame.
- [ ] Have a **known-good crop and white-reference rows** ready (notebook 01, the `TUNE THESE` cells in sections 2 and 4). Finding them on camera is slow; find them beforehand and narrate why they are right — then, on camera, deliberately nudge one number and re-run to show the edit-and-look loop, which is the point of their being in the notebook.
- [ ] `jupyter lab` — with the editable install above, imports (`from upwins_microscene import ...` / `from hsiViewer import ...`) resolve whether you launch from the repo root or from `notebooks/`. Restart kernels so cell numbers are clean.

### config.yaml in brief (worth narrating)

Paths and settings live in `config.yaml` — with one deliberate exception,
notebook 01's crop and white-reference bounds (below). On camera, point out:

- **`raw_image_hdr` / `dark_image_hdr` / `preview_png`.** The three files a run
  starts from: the cube, the dark frame taken with the lens cap on immediately
  before it (one per collection), and the quicklook. You name each one — nothing
  is guessed from the directory. Notebook 01's section 1 lists what else is next to
  them, which is the moment to point out that a collection folder often holds
  more than one cube.
- **`raw_image` / `dark_image` left blank** means "the header's name minus
  `.hdr`", which is nearly always right. Worth ten seconds, not more.
- **`roi_image` / `roi_image_hdr` left blank** means notebook 02 opens whatever
  notebook 01 just wrote. Say this at the Part 1 → Part 2 hand-off: there is no
  path to copy between the two notebooks.
- **`crop_rows` / `crop_cols` and `white_ref_rows` are *not* here.** They are in
  notebook 01 itself, at the top of the cells that draw them (sections 2 and 4),
  marked `TUNE THESE`. Worth a sentence on camera: everything else is set once
  per collection, but these you find by eye — edit, re-run, look at where the
  lines fell, repeat — and that loop should not detour through a config file.
  The crop indexes the raw cube; the white-reference rows index the **cropped**
  image. Notebook 01 raises naming the variable if they do not fit.
- **Notebook 03's keys are separate** (`analysis_image` vs `roi_image`) so the
  two can point at different collections. Set them to notebook 02's image and
  pickle to analyze the ROIs you just drew. Notebook 03 is optional — say so.
- Paths are relative to the repo root and resolve whether you launch Jupyter from
  the repo root or `notebooks/`.

---

## 1. Part 1 — Convert to reflectance  →  `notebooks/01_convert_to_reflectance.ipynb`

| Section | Say / show |
|---|---|
| The files in the collection | A collection is a cube, a quicklook, and a dark frame in its own folder. `config.yaml` names them; the printed listing shows what else is alongside. |
| **Choose the crop** | The single most important manual step: the white panel must be at the top (or bottom) and span the **full width** of the crop. Show the red box on the quicklook, edit `crop_rows` / `crop_cols` in the cell, re-run, show the box move. |
| Load the cubes, plot the raw means | The raw signal is counts, not reflectance — point at the illumination shape. Note that this is the one slow cell: the tuning below re-crops what it loaded. |
| **Mark the white reference** | Set `white_ref_rows` in the cell — these index the **cropped** image, not the raw cube. Show the blue lines landing on the panel, then the panel on its own. A shadow or a leaf over the panel biases the column beneath it. |
| The focal-plane-array image | Vertical banding here is column-to-column sensor response — exactly what the per-column conversion removes. |
| **Convert to reflectance** | `(counts − dark) / (white − dark)`. A pixel as bright as the panel comes out at ~1.0. Mention that the conversion reports `inf`/`NaN` rather than hiding them, and repairs nothing. |
| Check the mean reflectance | The white-reference mean should sit flat at ~1.0. This is the sanity check. |
| *(optional)* open the reflectance cube in the viewer | Click a leaf: a few percent in blue/red, ~10–20% green peak, 40–60% NIR plateau. |
| Save | `<name>_ref.img` + `<name>_ref.hdr` next to the raw cube — the hand-off to Part 2, which opens it with no configuration. |

**Expected result:** a `<name>_ref.img` / `.hdr` pair written beside the raw cube.

---

## 2. Part 2 — Create ROIs  →  `notebooks/02_create_rois.ipynb`

| Section | Say / show |
|---|---|
| Open the reflectance image | The product from Part 1, opened by default — the `roi_image` keys stay blank. Show that nothing had to be copied over. |
| **Draw labeled ROIs** *(interactive)* | The heart of this video. Draw regions on each species, **naming them with the library convention** (e.g. `Soli_sem`), plus soil and background. The Save dialog opens pre-filled with `roi_pickle` — accept it and section 3 re-opens the same file. |
| Class-probabilities image | Select by clicking the `Name` cell above the ROI names — not the full rows — then `ROI ClassProbs`. |
| Re-open and check *(optional)* | Section 3 of the notebook, a check rather than a step — it writes nothing. Show the per-class masks and the color overlay. A mask that has crept onto background is the most common labeling mistake, and it is much cheaper to catch here. |

**Expected result:** a labeled ROI `.pkl` — the input to Part 3 and to Video 2.

---

## 3. Part 3 *(optional)* — ROI analysis  →  `notebooks/03_roi_analysis.ipynb`

This notebook writes nothing; the hand-off to Video 2 is the ROI `.pkl` from
Part 2. Cover it as the "are these ROIs any good" step, and feel free to keep it
short if the video is running long.

| Section | Say / show |
|---|---|
| Class mean spectra | Tight classes vs. spread ones; a bimodal spread means the ROI holds two materials. |
| Brightness-normalized means | Strips illumination out, leaves shape — that is what separates species. |
| Two-band scatterplots | The simplest separability view. |
| PCA-whitened scatterplot | Directions of most variance — note that this is *not* the same as the directions the classes differ in, and point at the species overlap. |
| **LDA scatterplot** | The fair view: between-class over within-class scatter. Then the `lda_subset` version — restricting to the classes you actually need to tell apart usually separates them far better. |
| **Mahalanobis histograms** | Where the green line (nearest out-of-class) sits right of the red (furthest within-class), the class is cleanly separable. This is the number to quote. |
| Probability images | A quick look at where else in the scene each class appears. Say plainly that this is a diagnostic, not a classifier. |

**Expected result:** figures only — nothing is written.

---

## 4. The hand-off (bridge back to Video 2)

Close by showing that the reflectance image **and** the labeled ROIs now feed the
`upwins-veg-classifier` repo: its training notebook loads these ROIs (via the
bundled `hsiViewer` shim) alongside the spectral library to train the model —
the same hand-off Video 1 makes, from the benchtop side.

---

## 5. Talking points worth landing

- **Why a white panel and a dark frame:** a benchtop microscene is lit by one
  known source, so a panel in frame plus the sensor's dark offset is a complete
  calibration — no atmospheric model and no in-scene tarps needed.
- **Why the panel must span the full crop width:** the white reference is
  resolved per column, so a column that misses the panel has nothing to divide by.
- **Why the naming convention matters:** ROI names carry the labels the
  classifier trains on; mismatched names mean mislabeled training data.
- **Why nothing ships:** the repo is code and configuration; the imagery is
  yours, under a gitignored `data/`.

---

## 6. After recording

- Tag the state you filmed:
  ```bash
  git tag -a v1.0.0-tutorial -m "State used in the tutorial videos"
  git push origin v1.0.0-tutorial
  ```
- Pinned clone command for viewers:
  ```bash
  git clone --branch v1.0.0-tutorial https://github.com/upwins/upwins-microscene-preprocessing
  ```
- Export the notebooks you filmed (`jupyter nbconvert --to html notebooks/*.ipynb`)
  if you want a static companion to the video. Do not pass `--execute` here — the
  hsiViewer cells need a live desktop session — and regenerate the exports rather
  than committing them, so they cannot drift out of step with the notebooks.
