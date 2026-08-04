# Data

**Nothing ships in this repo** — no imagery, no dark frames, no ROI pickles.
Everything a run needs is supplied by you and lives under `data/`, which is
gitignored in full; a fresh clone has no `data/` at all. You point `config.yaml`
at your files (under `data/`, or wherever you keep them).

## What you supply

Per data collection:

- **The raw microscene cube** — an ENVI pair (a data file with no extension, plus
  its `.hdr`) whose header carries the band centers. It lives in the collection
  directory that `config.yaml`'s `image_dir` points at, alongside the `.png`
  quicklook the Headwall software writes when the image is captured.
- **A dark frame** — a cube acquired with the lens cap on, immediately before the
  collection, in its own directory (`dark_dir`). It is averaged over every row
  and column and subtracted before the conversion. **One dark frame per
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
the pair `<name>_ref.img` + `<name>_ref.hdr`. Notebook 02 opens that product
(config keys `roi_image` / `roi_image_hdr`) and writes ROI `.pkl` files wherever
you choose to save them in the viewer. Notebook 03 reads an image and an ROI
pickle and produces figures only — it writes nothing.

The reflectance images and ROI pickles this repo produces feed the companion
**`upwins-veg-classifier`** training notebook.

## Suggested layout

```
data/                            External, gitignored -- you create this.
├── <collection>/                     image_dir
│   ├── raw_0_or / .hdr                   the raw microscene cube
│   ├── raw_0_or.png                      quicklook, used for the crop preview
│   └── raw_0_or_ref.img / .hdr           written by notebook 01
├── <collection>_dark/                dark_dir
│   └── raw_0_or / .hdr                   the dark frame for that collection
└── pkl/
    └── ROIs_<date>_<species>.pkl     saved from notebook 02's viewer
```

`config.yaml`'s placeholders follow the collection naming the original research
data used (`100104_Allied_3_7_2025_...` and its `..._dark_...` companion); edit
them for your collection names and paths.

## Choosing which cube gets processed

A collection directory can hold more than one `.hdr`. Leave `raw_image_hdr`,
`dark_image_hdr` and `preview_png` blank and notebook 01 takes the
alphabetically first candidate, printing every candidate it found with the
chosen one marked. **Set them explicitly whenever a directory holds more than one
cube** — otherwise which one you get is decided by sort order rather than by you.

`raw_image` / `dark_image` (without `_hdr`) name the data file of each pair. Leave
them blank and the header's name minus `.hdr` is used, which is the usual case;
set them when the data file has an extension of its own. The notebook asserts
that the two halves of a pair name the same cube.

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
