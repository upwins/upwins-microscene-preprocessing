# Data

**Nothing ships in this repo** — no imagery, no dark frames, no ROI pickles.
Everything a run needs is supplied by you and lives under `data/`, which is
gitignored in full; a fresh clone has no `data/` at all. You point `config.yaml`
at your files (under `data/`, or wherever you keep them).

## What you supply

Per data collection:

- **The raw microscene cube** — an ENVI pair (a data file with no extension, plus
  its `.hdr`) whose header carries the band centers. `config.yaml`'s
  `raw_image_hdr` names its header.
- **The `.png` quicklook** the Headwall software writes when the image is
  captured (`preview_png`). Notebook 01 draws the crop box on it; it never
  reaches the conversion.
- **A dark frame** — a cube acquired with the lens cap on, immediately before the
  collection, in its own directory (`dark_image_hdr`). It is averaged over every
  row and column and subtracted before the conversion. **One dark frame per
  collection:** it records that session's sensor offset, so reusing another
  collection's dark frame silently biases every pixel.
- **A white reference panel in the scene** — not a file, but a requirement on the
  imagery itself. The crop you choose must have the panel at its top (or
  bottom), spanning the **full width** of the crop, because the white reference
  is resolved per column. Notebook 01 draws the crop box on the quicklook so you
  can check this by eye; no automated check can do it for you, which is why the
  crop bounds are tuned in the notebook cell that draws them rather than set in
  `config.yaml`.
- **ROI pickles** — produced by notebook 02 and read back by notebooks 02 and 03.
  They deserialize to `hsiViewer.hsi_viewer_ROI.ROIs_class`, which is why
  `hsiViewer` is installed under exactly that import name here and in
  `upwins-veg-classifier`.

## What the notebooks produce

Notebook 01 writes the reflectance product next to the raw cube it converted, as
the pair `<name>_ref.img` + `<name>_ref.hdr`. Notebook 02 opens that product —
by default, with no configuration — and writes ROI `.pkl` files wherever you
choose to save them in the viewer. Notebook 03 is optional: it reads an image and
an ROI pickle and produces figures only, writing nothing.

The reflectance images and ROI pickles this repo produces feed the companion
**`upwins-veg-classifier`** training notebook.

## Suggested layout

```
data/                            External, gitignored -- you create this.
├── <collection>/
│   ├── raw_0_or / .hdr                   the raw cube        (raw_image_hdr)
│   ├── raw_0_or.png                      quicklook           (preview_png)
│   └── raw_0_or_ref.img / .hdr           written by notebook 01
├── <collection>_dark/
│   └── raw_0_or / .hdr                   the dark frame      (dark_image_hdr)
└── pkl/
    └── ROIs_<date>_<species>.pkl     saved from notebook 02's viewer
```

`config.yaml`'s placeholders follow the collection naming the original research
data used (`100104_Allied_3_7_2025_...` and its `..._dark_...` companion), with
illustrative cube names inside them; edit both for your data.

## Naming the files

`config.yaml` names three files outright — `raw_image_hdr`, `dark_image_hdr` and
`preview_png` — and there is no default for any of them. A collection directory
can hold more than one cube, so which one gets processed is your decision and is
recorded, rather than being settled by sort order. Notebook 01 lists everything
of those types sitting alongside the files you named, so a second cube in the
directory is visible rather than a surprise.

`raw_image` / `dark_image` (without `_hdr`) name the data file of each pair. Leave
them blank — the usual case — and the header's name minus `.hdr` is used; set one
when the data file has an extension of its own, such as `raw_5.bin` paired with
`raw_5.hdr`. The notebook asserts that the two halves of a pair name the same
cube.

`roi_image` / `roi_image_hdr` are different: **leave both blank** and notebook 02
opens notebook 01's output for `raw_image`. Set them only to label a reflectance
image that did not come from `raw_image`; notebook 02 warns if a value you set
disagrees with that default.

## Getting the full dataset

The full imagery is distributed separately (too large for git).

> **TODO (data owner):** add the download link or DOI here. Until this is
> filled in, a fresh clone has no way to obtain the imagery.

After downloading, edit the paths in `config.yaml` to point at wherever you keep
the files.

## The devcontainer mount

`.devcontainer/devcontainer.json` bind-mounts an external data directory onto
`data/` inside the container, so imagery can live outside the repo:

```
source=${localEnv:HOME}/projects/upwins/data  ->  /workspaces/upwins-microscene-preprocessing/data
```

**The host path is hardcoded.** If your data is not at `~/projects/upwins/data`,
edit that `mounts` line before opening the container — Docker silently creates an
empty directory for a source path that does not exist, and the notebooks then
fail with confusing missing-file errors rather than saying the mount was wrong.
