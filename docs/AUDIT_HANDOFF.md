# Audit / handoff — `upwins-microscene-preprocessing`

This repo was cut from **`upwins/research_UPWINS_Microscene`** @ `6032500` (`main`)
following that repo's `docs/CLEANUP_PLAN.md`. This document is the record of what
moved, what changed, what was deliberately left alone, and what could and could not
be verified here. It is the analogue of `upwins-hsi-preprocessing`'s
`AUDIT_HANDOFF.md` and `upwins-veg-classifier`'s `docs/temp_auditplan.md`.

Section 1 lands with the phase-1 (fidelity import) commit; sections 2-7 land with
phase 8. **Section 8 records changes made after the audit closed**, at the owner's
request; where one of them supersedes something below, the row says so and points
there.

---

## Status at a glance

Status verified against `claude/cleanup-plan-upwins-09gjl2` @ `aa74bb6`, the head
of the eight implementation commits. Severity follows the cleanup plan's own
convention: **Blocking** = the repo could not be handed over as-is ·
**Correctness** · **Hygiene** = packaging, docs, cruft.

> Legend — ✅ **Resolved** · 🟡 **Partial** (implemented as far as it goes, with a
> piece deliberately left standing) · ⛔ **Deferred** (a live owner decision) ·
> 🔲 **Open** (a defect still standing).

| # | Finding (short) | Severity | Status | Phase |
|---|---|---|---|---|
| A1 | No configuration file | Blocking | ✅ **Resolved** — `config.yaml`; all banners gone. Notebook 01's crop / white-reference bounds were later returned to the notebook by decision — section 8.1 | 3 |
| A2 | Dead Windows paths at the top of notebook 3 | Blocking | ✅ **Resolved** — cell deleted | 3 |
| A3 | Notebook 3's WIP metrics section does not run | Blocking | ✅ **Resolved** — deleted (decision 4) | 5 |
| A4 | Notebook 2 raises `NameError` on a clean run | Blocking | ✅ **Resolved** | 5 |
| A5 | Two copies of notebook 1 | Blocking | ✅ **Resolved** — duplicate dropped, values kept (D8) | 3 |
| A6 | No client-facing documentation | Blocking | ✅ **Resolved** — README, `docs/`, narration | 6 |
| A7 | No devcontainer, and `.gitignore` prevents one | Blocking | ✅ **Resolved** | 0 |
| B1 | `find_files()` writes to globals, not `self` | Correctness | ✅ **Resolved** | 4 |
| B2 | Hardcoded list indices into the file search | Correctness | ✅ **Resolved** — config keys + printed candidates (D2). Section 8.4 went further: the search no longer chooses anything, so there are no indices and no fallback | 4, 8 |
| B3 | Data-loss bug in the ROI viewer (`loadROIs`) | Correctness | ✅ **Resolved** — companion's fixed copy imported (D1) | 1 |
| B4 | Reflectance conversion — three open questions | Correctness | 🟡 **Partial by decision** — vectorized bit-identically; the per-band-dark/per-column-white mismatch, the unguarded ~0 denominator and the absence of clipping all **stand by decision 2**, flagged in `reflectance.py`. D6 adds a report that changes no value. | 4 |
| B5 | Crop / white-reference geometry assumed, never checked | Correctness | 🟡 **Partial by design** — the three checkable bounds now raise; **the full-width panel span is not asserted** (not derivable from the bounds, per D5) and is documented instead. | 5 |
| B6 | Viewer cell inspects the wrong array | Correctness | ✅ **Resolved** | 5 |
| B7 | `_ref` filename convention disagrees with itself | Correctness | ✅ **Resolved** — `.img` + config pair (decision 3, D4) | 5 |
| B8 | Notebook 3 cells 28/30 ~90 % duplicated | Correctness | ✅ **Resolved** — one routine, both paths preserved | 4 |
| B9 | Plot loop draws the wrong mean | Correctness | ✅ **Resolved** (D3) | 5 |
| B10 | `im.List`/`dataList` computed twice, used once | Correctness | ✅ **Resolved** | 4 |
| C1 | `requirements.txt` unpinned; 8 unused entries | Hygiene | ✅ **Resolved** — pinned (D7) | 0 |
| C2 | No `pyproject.toml`, no `src/` layout | Hygiene | ✅ **Resolved** | 0, 2 |
| C3 | `hsiViewer` a stale fork; three unused modules | Hygiene | 🟡 **Partial** — the fork is **resynced** (first half ✅). The three unused modules **stay**: `src/hsiViewer/` is a verbatim vendored sync (decision 6c.1), so pruning here would fork it from its source of truth. This is the companion's still-open **C4** and belongs there. | 1, 7 |
| C4 | Notebook filenames (spaces, typos, ` copy`) | Hygiene | ✅ **Resolved** | 1 |
| C5 | ~9 MB of committed outputs and pasted screenshots | Hygiene | ✅ **Resolved** — every cell output stripped and notebook 1's four screenshot-only cells replaced with prose (~7.7 MB gone). Notebook 2's two screenshots were kept in phase 6/7 and **removed after the audit** (section 8.2), which closes this out: no pasted image remains in any notebook. | 6, 7, 8 |
| C6 | Copy-pasted import block in all three notebooks | Hygiene | ✅ **Resolved** | 7 |
| C7 | `LICENSE` copyright line differs from both companions | Hygiene | ⛔ **Deferred** — flagged, not harmonized, no replacement invented (decision 6b). **The one open owner item** — section 5. | 0 |
| C8 | `.gitignore` ignores `.devcontainer/` | Hygiene | ✅ **Resolved** | 0 |
| C9 | Typos throughout the client-facing prose | Hygiene | ✅ **Resolved** | 6 |
| C10 | Mixed kernel metadata | Hygiene | ✅ **Resolved** — though **it was not a defect in the kept files**; see the detail table | 7 |
| C11 | Notebook 1's headings jump Part 3 → Part 6 | Hygiene | ✅ **Resolved** — consecutive throughout; renumbered `1.`–`5.` by the style pass (8.12) | 6, 8 |

**Tally** (28 findings): ✅ Resolved 24 · 🟡 Partial 3 (B4 and B5 by explicit
decision, C3 deferred to the companion) · ⛔ Deferred 1 (**C7** — the
`LICENSE` line) · 🔲 Open 0. C5 moved from 🟡 to ✅ in section 8.2. Every blocking item is closed, and every correctness
item is either fixed or standing by a decision recorded in the plan rather than by
oversight. The whole of section D — all eight approved output-changing rows — is
implemented; see section 3.

---

## 1. Import fidelity (phase 1)

Everything below was copied **byte-for-byte**; nothing was edited in this phase.
Later phases change these files, and every change they make is recorded in the
sections that follow.

### Notebooks

`sha` is the SHA-256 (first 12 hex digits) of the concatenated `source` of every
cell, in order — i.e. of the code and prose, ignoring outputs and JSON formatting.

| Source (`research_UPWINS_Microscene` @ `6032500`) | Imported as | Cells | Bytes identical | `sha` |
|---|---|---|---|---|
| `1 UPWINS Mircoscene preprocesing.ipynb` | `notebooks/01_convert_to_reflectance.ipynb` | 27 | ✅ | `a1922fc9638b` |
| `2 UPWINS Mircoscene Creating ROIs.ipynb` | `notebooks/02_create_rois.ipynb` | 17 | ✅ | `2234d790ca4a` |
| `3 UPWINS Microscene ROI visualization and Analysis.ipynb` | `notebooks/03_roi_analysis.ipynb` | 36 | ✅ | `a1fe0a9b9827` |

Renames only (**C4**): the source names carry spaces and two typos (`Mircoscene`,
`preprocesing`); the new names follow the companions' `NN_verb_noun.ipynb`.

### Support code

| Source | Imported as | Bytes identical | `sha` |
|---|---|---|---|
| `microscene_functions.py` | `microscene_functions.py` (root; moved to `src/upwins_microscene/display.py` in phase 2) | ✅ | `a0ffd5d29419` |

### `hsiViewer` (**B3**, **C3**)

Taken from **`upwins-hsi-preprocessing/src/hsiViewer/`** @ `ca90b2f`, *not* from the
research repo, because the companion carries the `loadROIs` data-loss fix (**B3** /
**D1**) that the research repo's copy still lacks. All five modules plus
`__init__.py` were copied wholesale, per §0 of the cleanup plan.

| Module | Identical to companion | Identical to research copy after CRLF→LF | `sha` |
|---|---|---|---|
| `hsi_viewer.py` | ✅ | ✅ | `5373659da4fb` |
| `hsi_viewer_2.py` | ✅ | ✅ | `199c48b42412` |
| `hsi_viewer_ROI.py` | ✅ | ❌ — the one intended difference, below | `fede71b34d0a` |
| `hsi_viewer_array.py` | ✅ | ✅ | `b2c558fb0794` |
| `hsi_viewer_layers.py` | ✅ | ✅ | `8093c33412be` |

The single difference, at `hsi_viewer_ROI.py:523` — **verified present in the
imported copy** (this is D1's post-copy check):

```python
# research_UPWINS_Microscene/hsiViewer/hsi_viewer_ROI.py:523  (the bug)
self.ROI_dict["ROI_num_"+str(self.ROI_Id_num_count)] = copy.deepcopy(self.ROImask_empty[:])

# what was imported instead (the companion's fix)
self.ROI_dict["ROI_num_"+str(self.ROI_Id_num_count)] = np.reshape(mask, self.ROImask_empty.shape).copy()
```

`__init__.py` is the companion's, plus a comment naming `upwins-hsi-preprocessing`
as the source of truth for the vendored package (§6c decision 1) and recording that
the import name `hsiViewer` is load-bearing for unpickling ROI files.

### Not imported

Everything §2 of the cleanup plan marks *Drop* was simply never copied: the
duplicate notebook 1 (**A5** — its tuning literals are preserved in `config.yaml`
in phase 3, as a commented record; see section 8.1 for where three of the five are
now applied), the three stale notebook PDF exports, the third-party IEEE paper, the
four `from_*/` per-person upload folders, `in_development_code/`, and the committed
5.8 MB ROI pickle `test_baccharis_ham_with_backgrounds.pkl` (§6a decision 1:
nothing ships).

---

## 2. What shipped

The repo is ~400 KB in the working tree; it was 1.7 MB until the two screenshots
embedded in notebook 02 were removed (section 8.2), which is most of the
difference. They remain in this repo's git history, so a clone still fetches
them. The research repo it came from was ~34 MB working and 53 MB of history.

```
README.md                     Quickstart -> notebook table -> Layout -> Data ->
                              devcontainer -> Acknowledgment (NSF 2319470)
LICENSE                       MIT, copied verbatim (see section 5)
config.yaml                   paths and settings, commented. Notebook 01's crop
                              and white-reference bounds are the deliberate
                              exception -- they live in the notebook (8.1)
pyproject.toml                src/ layout, package upwins_microscene
requirements.txt              pinned, with the companions' comment header
.gitignore                    data/ in full + notebook/Python/build cruft
.devcontainer/                python:3.12-bookworm + python3-pyqt5,
                              postCreateCommand editable install,
                              ${localEnv:HOME} mount, no --gpus
notebooks/
  01_convert_to_reflectance.ipynb   dark + white-reference panel -> reflectance
  02_create_rois.ipynb              draw and save labeled ROIs
  03_roi_analysis.ipynb             (optional) ROI spectra, PCA/LDA, Mahalanobis
                                    separability -- writes nothing (8.3)
src/upwins_microscene/
  __init__.py
  file_search.py              the collection listing (B1) + the ENVI naming rules
  display.py                  make_rgb, ROI overlay, mask grid
  reflectance.py              the conversion + the geometry guards (B4/B5)
  roi_stats.py                class means, whitening, LDA, Mahalanobis (B8)
src/hsiViewer/                synced from upwins-hsi-preprocessing, incl. the
                              loadROIs fix. Import path kept as `hsiViewer` so
                              ROI pickles load.
docs/
  data.md                     what you supply, what the notebooks produce, the mount
  recording_runbook.md        tutorial guide, cross-referenced as Video 3
                              (REMOVED BEFORE DELIVERY -- see 8.15)
AUDIT_HANDOFF.md              this document
                              (REMOVED BEFORE DELIVERY -- see 8.15)
data/                         gitignored in full; nothing ships
```

Eight commits, one per phase of the cleanup plan:

| Commit | Phase | Findings closed |
|---|---|---|
| `03ed1a9` | 0 Scaffold | A7, C1, C2, C7, C8 |
| `e1b75fc` | 1 Fidelity import | C4, C3 (first half) |
| `42dc03e` | 2 Packaging | C2 |
| `2988080` | 3 Config | A1, A2, A5 |
| `2b24edf` | 4 Extract support code | B1, B2, B4, B8, B10 |
| `93ac579` | 5 Correctness | A3, A4, B3, B5, B6, B7, B9 |
| `bb513b0` | 6 Narration + docs | A6, C5 (first half), C9, C11 |
| `e6915eb` | 7 Hygiene | C3 (second half), C5 (second half), C6, C10 |

### Coverage of all 28 findings — detail

The per-finding record behind the Status-at-a-glance table above; same statuses,
same legend (✅ Resolved · 🟡 Partial · ⛔ Deferred · 🔲 Open). Two findings landed
differently from the plan's own description, and both are called out here rather
than left to be noticed.

| # | Finding | Status and outcome |
|---|---|---|
| A1 | No configuration file | ✅ **Resolved.** `config.yaml` holds every path, stretch and RGB band target. The crop and white-reference bounds were held there too until section 8.1 returned them to notebook 01 -- as tuned literals in the cells that draw them, not as banners. All the `<<<=== You need to modify these ===>>>` banners are gone. **Deviation:** the plan's A1 text says *five* red-HTML cells; there are **four** (the plan's own anchor table lists 2, 7, 10, 13, and that is what was found and removed). |
| A2 | Dead Windows paths in nb 3 | ✅ **Resolved.** The `C:/spectral_data` cell is deleted; the live-paths cell no longer carries a commented-out copy of itself. |
| A3 | nb 3's WIP metrics section does not run | ✅ **Resolved** by deletion (decision 4). See section 4 for what those cells were reaching for. |
| A4 | nb 2 `NameError` on a clean run | ✅ **Resolved.** The RGB figure titles from `fname_img`. |
| A5 | Two copies of notebook 1 | ✅ **Resolved.** The duplicate is not carried over; its five tuning values are preserved verbatim in a `config.yaml` comment (D8), which now says which two are config keys and which three go into notebook 01's `TUNE THESE` cells (8.1). |
| A6 | No client-facing documentation | ✅ **Resolved.** README, `docs/data.md`, `docs/recording_runbook.md`, and narration above every code cell. The runbook is removed before delivery (8.15); the rest stand. |
| A7 | No devcontainer, `.gitignore` blocks one | ✅ **Resolved.** `.devcontainer/` ships and `.gitignore` says in a comment why it is not ignored. |
| B1 | `find_files()` writes to globals | ✅ **Resolved** in `file_search.py`; a second instance no longer extends the first's lists, and `find_files()` is idempotent. |
| B2 | Hardcoded list indices into the file search | ✅ **Resolved** by `file_search.select` (D2), and then more simply by 8.4: `config.yaml` names each file outright, `select` is gone, and the directory listing is orientation that chooses nothing. |
| B3 | `loadROIs` data-loss bug | ✅ **Resolved** by importing the companion's `hsiViewer` (D1); verified at line 523. |
| B4 | Reflectance conversion | 🟡 **Partial by decision.** Vectorized only (decision 2, section 6d) and bit-identical; the three sub-questions are flagged in `reflectance.py`'s docstring, not fixed. |
| B5 | Crop/white-reference geometry unchecked | 🟡 **Partial by design.** `reflectance.check_geometry` covers the three checkable bounds (D5); the full-width span is not derivable from the bounds -- see section 4. Its messages name the notebook variable and cell since 8.1. |
| B6 | Viewer cell inspects the wrong array | ✅ **Resolved.** It opens `imArr_cropped`. |
| B7 | `_ref` filename convention | ✅ **Resolved.** `<name>_ref.img` + `.hdr` (decision 3, D4). |
| B8 | nb 3 cells 28/30 ~90% duplicated | ✅ **Resolved** by `roi_stats.mahalanobis_distances`; both paths preserved exactly. |
| B9 | Plot loop draws the wrong mean | ✅ **Resolved** (D3). |
| B10 | `im.List`/`dataList` computed twice, used once | ✅ **Resolved.** Gone from nb 2 entirely; built in nb 3 in the one cell that uses it. |
| C1 | requirements unpinned, 8 unused entries | ✅ **Resolved** (D7). |
| C2 | No `pyproject.toml`, no `src/` layout | ✅ **Resolved.** |
| C3 | `hsiViewer` a stale fork; three unused modules | 🟡 **Partial.** The fork is resynced (✅); the three unused modules stay, deliberately, and the decision belongs in the companion -- see section 4. |
| C4 | Notebook filenames | ✅ **Resolved.** `NN_verb_noun.ipynb`. |
| C5 | ~9 MB of committed outputs and screenshots | 🟡 **Partial by choice.** All outputs stripped; nb 1's four screenshot-only markdown cells replaced with prose. Notebook 02's two instructional screenshots are kept, deliberately -- see section 4. |
| C6 | Copy-pasted import block | ✅ **Resolved.** One trimmed block per notebook. |
| C7 | `LICENSE` copyright line | ⛔ **Deferred.** Flagged, not changed (decision 6b). Still the only open owner item -- section 5. |
| C8 | `.gitignore` | ✅ **Resolved.** |
| C9 | Typos in client-facing prose | ✅ **Resolved** for everything that survived the rewrite; see section 4 for the full list. |
| C10 | Mixed kernel metadata | ✅ **Resolved, but it was not a defect in the kept files.** The plan cites 3.12.9 / 3.11.4 / 3.11.9; all three *kept* notebooks already carried an identical kernelspec at Python 3.12.9. The mixed versions were in files this repo does not carry (`in_development_code/`, the `from_*/` folders). Phase 7 set the kernelspec explicitly anyway, so it stays consistent. |
| C11 | nb 1 headings jump Part 3 -> Part 6 | ✅ **Resolved.** The headings are consecutive; they read `## 1.` through `## 5.` after 8.12, having been `Part 0`–`Part 5` before it. |

---

## 3. The behaviour-change register (section D), as implemented

All eight rows were approved before implementation started. Each was implemented
to its stated resolution and nothing else — **✅ Resolved, 8 of 8**, with no row
partial, deferred or open.

| # | Change | As implemented |
|---|---|---|
| D1 | `hsiViewer.loadROIs` fix | `src/hsiViewer/` taken wholesale from `upwins-hsi-preprocessing` @ `ca90b2f`; not hand-patched. Verified after copying that `hsi_viewer_ROI.py:523` stores the loaded mask (section 1). |
| D2 | Which cube gets processed | **Superseded by 8.4**, which removes the fallback entirely: `raw_image_hdr`, `dark_image_hdr` and `preview_png` are named in `config.yaml` and blank is an error naming the key. As implemented in phase 4, `file_search.select` let an explicit key win and fell back to `sorted(candidates)[0]`, printing every candidate with the chosen one marked. Still true from that row: `fname_hres_jpg` and the `.jpg` search are dropped as dead, and the `'None'` sentinel is gone. |
| D3 | nb 3's normalized-spectra figure | The mean line, title and grid calls moved inside the `for name in roi_names:` loop, mirroring the cell above. Values unchanged; only which are drawn and on which axes. |
| D4 | The `_ref` filename | `<name>_ref` -> `<name>_ref.img` (+ `.hdr`), by dropping `ext=''` so `spectral`'s default applies. Pixel values bit-identical, still float32. |
| D5 | Crop / white-reference geometry asserts | `reflectance.check_geometry` **raises** (does not warn) and names the offending variable and the notebook 01 cell that sets it (it named a `config.yaml` key until 8.1). Checks: crop bounds inside the raw cube, `white_ref_rows` inside the cropped row range, and `white_ref_rows[0] < white_ref_rows[1]`. The full-width span is **not** asserted, per D5 -- see section 4. |
| D6 | Non-finite output warning | `to_reflectance` counts non-finite output pixels and prints how many and what fraction, saying explicitly that nothing was substituted or clipped. No value changes. |
| D7 | Pinning `requirements.txt` | Pinned to the companions' versions for every shared package, plus `Pillow==10.4.0` for `mpimg.imread`. **The versions that produced any existing results are unknown** -- the notebooks record only Python 3.12.9 -- and `requirements.txt` says so in its header. |
| D8 | Deleting the duplicate notebook 1 | Deleted (not imported). All five second-collection values -- `image_dir`, `dark_dir`, `crop_rows`, `crop_cols`, `white_ref_rows` for the 8-21-2025 Baccharis collection -- are preserved verbatim as a labelled commented block at the foot of `config.yaml`. The five are kept together there even though only the first two are config keys after 8.1; the block says where the other three go. They also remain recoverable from `research_UPWINS_Microscene` history at `6032500`. **Superseded 2026-08-05 (8.15): the config block was deleted at the owner's request, so that history is now the only copy.** |

**Nothing was implemented that changes an output and is not in this table.** Two
places came close enough to be worth naming:

- **Notebook 03's image and ROI keys are separate from notebook 02's**
  (`analysis_image` vs `roi_image`). Merging them into one shared pair would
  have read better, but it would have changed which file notebook 03 opens --
  an output change not in the register -- so the two notebooks keep the
  collections they pointed at, and `config.yaml` says how to point them at the
  same one.
- **Removing dead computation** (`im.List`/`dataList` in notebook 02, the
  `fname_hres_jpg` line, the `roi_Ws[name]` assignment overwritten on the next
  line in notebook 03's cell 30, notebook 02's shape `print`s for arrays it no
  longer builds). These change what is printed, not what is computed or saved.

---

## 4. What was deliberately not changed

The plan's list, and what it looks like in the shipped repo.

- **The conversion formula.** The dark correction is still a per-band scalar
  against a per-column white reference; a near-zero denominator still produces
  `inf`/`NaN` that propagate into the saved cube; output is still unclipped. All
  three are documented at the top of `src/upwins_microscene/reflectance.py`.
  Only the report added by D6 is new, and it substitutes nothing.
- **The full-width white-panel span (B5).** That the panel physically spans the
  full width of the crop is a property of the imagery, not of the bounds, so
  there is nothing to check it against. It is documented instead -- in
  `check_geometry`'s docstring, in notebook 01's section 2 narration and `TUNE THESE`
  comment, and in `docs/data.md` -- and the crop-preview figure exists so it can
  be checked by eye. This is the reason the bounds were returned to the notebook
  in 8.1: the check is the human's, so the numbers belong next to the figure.
- **`mu`'s order-dependence in notebook 03.** The LDA cells use the global mean
  bound in the PCA cell. A comment there now says so and says that re-running an
  LDA cell after a Mahalanobis cell would have used a class mean instead. Not
  repaired -- though note that extracting the Mahalanobis code into `roi_stats`
  removed the rebinding as a side effect: `mu` is now a local inside the
  function, so the hazard is gone even though nothing about a linear run changed.
- **The `< 100` spectrum threshold** and the pooled-whitening fallback in the
  Mahalanobis code: carried over exactly, as `min_class_spectra=100`.
- **Numerical constants:** eigenvalue truncation tolerances (`1e-6`, `1e-8`),
  the Mahalanobis clip at 100, the `[2,98]` display stretch and `make_rgb`'s
  650 / 550 / 460 nm band targets. The stretch and the band targets are now
  `config.yaml` values and function defaults -- with those same numbers.
- **Notebook 03's hardcoded class subset**, now `analysis.lda_subset` in
  `config.yaml` with the same three names.
- **Notebook 02's ROI-overlay plot title**, which labels the figure with the ROI
  pickle's filename rather than the image's. Ambiguous, so untouched; the
  comment above it says it is deliberate.
- **The three unused viewer modules** (`hsi_viewer.py`, `hsi_viewer_2.py`,
  `hsi_viewer_layers.py`). No notebook imports them any more, but `src/hsiViewer/`
  is a verbatim vendored sync of `upwins-hsi-preprocessing` (decision 6c.1).
  Pruning modules here would break the byte-identity that makes re-syncing safe
  and would fork this copy from its source of truth. This is the companion's
  still-open **C4**, and the companion is where to decide it.
- ~~**Notebook 02's two instructional screenshots**~~ — **superseded by 8.2.**
  They were kept here as a genuine instruction rather than narration filler, with
  the note that trading them for their size was a decision worth making
  explicitly. That decision was made after the audit: they are removed and the
  instruction is now in prose.
- **One `f`-string with no placeholders** in notebook 03's two-band scatterplot
  title, inherited as-is. Harmless; removing the `f` changes nothing.

### Typos fixed (C9)

`proceedires`, `Buils`, `Exctract`, `origonal`, `Origonial`, `worinking`,
`creatre`, `croppping`, `refernce`, `inage`, `refleactance`, `Martrix`,
`Transofrmed`, `thei`, `Im.Arr`, and "drop ranges" where crop ranges were meant.
`iamge`, `bollean`, `smays`, `sctructures`, `seaches`, `exenstion`,
`imedieately`, `high-resoluion`, `seperate`, `stablize`, `covaraince`,
`coavariance` and `ACU` were in cells that this cleanup deleted or rewrote
outright, so they are gone with them.

### What notebook 03's deleted WIP section was reaching for (A3)

The removed cells wanted a per-class `classification_report` and ROC/AUC curves
over the Mahalanobis scores. They referenced `gt_list` (a per-pixel ground-truth
vector), `MD_all` (a per-class score matrix over those same pixels) and
`class_names` -- none of which the notebook ever built, and `MD` is not `MD_all`.
Finishing the idea needs a labeled ground-truth image aligned to the scene, which
this pipeline does not produce; the ROI masks alone cannot stand in, because
scoring the training pixels against themselves is what the separability
histograms in Part 7 already do more honestly.

---

## 5. Open owner items

**One, deliberately left open** (decision 6b):

- **The `LICENSE` copyright line.** This repo carries
  `Copyright (c) 2025 William F Basener`, inherited verbatim from
  `research_UPWINS_Microscene`; both `upwins-hsi-preprocessing` and
  `upwins-veg-classifier` say `Copyright (c) 2025 upwins`. Flagged, not
  harmonized, and no replacement invented. This is the same posture as the
  companions' **P2-9 / D** (grant number / license / companion-repo name), and
  one explicit answer would close it in all three repos at once.

**Inherited from the companions**, noted because this repo now shares them:

- `upwins-hsi-preprocessing`'s **C4** -- the three unused viewer modules, above.
- `upwins-hsi-preprocessing` / `upwins-veg-classifier` **P2-9 / D** -- the NSF
  grant number (2319470) and the attribution wording, awaiting one confirmation.
  This repo's README carries the same acknowledgment text as both companions.

**Placeholder that needs a real value:** `docs/data.md` ends with a TODO for the
imagery download link or DOI. Until that is filled in, a fresh clone has no way
to obtain the data.

---

## 6. What was verified, and what was not

The same shape as both companions' audits, because this environment had the same
limits: **no microscene imagery, no dark frames, no ROI pickles, and no display.**

### Verified

| Check | Result |
|---|---|
| `pip install -r requirements.txt` then `pip install -e .` in a clean venv | Passes. Every pin resolves, including `spectral` and `PyQt5`. |
| From inside `notebooks/`, `QT_QPA_PLATFORM=offscreen`: `import hsiViewer.hsi_viewer_ROI` and `from upwins_microscene import display, reflectance, roi_stats, file_search` | Passes. No `os.chdir`, no `sys.path` mutation. |
| Every code cell in all three notebooks parses (`ast.parse`) | Passes. |
| Each notebook round-trips byte-identically under `json.dumps(..., indent=1, ensure_ascii=True) + '\n'` | Passes for all three. |
| `pyflakes src/upwins_microscene/*.py` | Clean. |
| `pyflakes` over each notebook's flattened code | No undefined names. One intentional side-effect import (notebook 03's `hsi_viewer_ROI`, needed for unpickling) and one inherited placeholder-free f-string. |
| **B4 / decision 2:** the vectorized conversion vs. a verbatim copy of the original double loop | `np.testing.assert_array_equal` passes -- identical values *and* identical `NaN`/`inf` placement -- with matching `dtype` and `shape`, on a (61, 17, 29) synthetic cube in both float32 and float64, including an exact-zero denominator across a whole column, a single-band zero denominator, and a zero-variance column. Confirms the dtype point in the plan's section 6d: the pre-allocated `np.zeros` destination is what keeps float32 inputs producing a float64 result, as the loop did. |
| **Every other phase-4 extraction**, to the same standard | 24 checks in total, all passing: `make_rgb` (defaults and explicit stretch), the ROI overlay's pixel output, `plot_roi_masks`' subplot count, `mahalanobis_distances` against notebook 3's cell 28 *and* cell 30 forms, `pooled_covariance` (all classes and a subset with the full `nSpec`), `whitening_matrix` at both tolerances and its untruncated eigenvalues, `class_means`, and both LDA cells end to end (transform matrix, plotted eigenvalues and transformed spectra). |
| **B1/B2/D2:** `file_search` behaviour | `find_files` writes to the instance, is idempotent, and does not extend another instance's lists; a blank config key takes `sorted()[0]` and prints all candidates; an explicit key wins; a missing file and an empty directory each raise `FileNotFoundError` naming the key and the directory. |
| **B5/D5:** the geometry guards | Both shipped collections' bounds pass unchanged; six malformed cases each raise `ValueError` naming the right variable. Re-run after 8.1 against the same twelve cases, with the bounds now coming from the notebook. |
| **D1:** the `loadROIs` fix is present | `hsi_viewer_ROI.py:523` stores `np.reshape(mask, ...)`, not an empty mask. Byte-identity of all five modules against the companion recorded in section 1. |
| **Phase 1 fidelity** | All three notebooks and `microscene_functions.py` byte-identical to their sources at import (section 1). |

### Not verified

- **The notebooks have not been run end to end**, in whole or in part. There is
  no microscene cube, no dark frame and no ROI pickle in this environment, and
  no display for the PyQt viewer. Everything above is static analysis plus
  unit-level execution of the extracted logic against synthetic inputs.
- **The conversion has never been run on a real cube here.** The bit-identity
  proof covers synthetic cubes in both dtypes, including the degenerate cases;
  the plan asked for a real cube as the other half of that check and none was
  available.
- **The viewer windows have not been opened**, so the ROI drawing, saving and
  re-loading path -- including the D1 fix in its real workflow -- is verified by
  reading the code, not by exercising it.
- **The devcontainer has not been built.** It is the companion's, with the
  image name and mount target changed.
- **No reflectance product has been written**, so the `.img` extension change
  (D4) is verified from `spectral.envi.save_image`'s documented default
  behaviour and the companion's identical call, not from a file on disk.
- **The pinned versions are not the versions that produced any existing
  results** (D7). Those are unknown and unrecoverable from the notebooks.

---

## 7. If you pick this up next

- The plan this was built from is `docs/CLEANUP_PLAN.md` in
  `upwins/research_UPWINS_Microscene`. That repo stays as the provenance record;
  nothing was committed to it, and nothing was committed to either companion.
- `src/hsiViewer/` is a **vendored copy**. Fix bugs in
  `upwins-hsi-preprocessing/src/hsiViewer/` and re-sync; do not patch it here.
  Last re-synced at `ecef3d6` (8.14), before that `0692be3` (8.11) and `2356cd6`, which brought three
  `loadROIs` fixes: the Load ROIs dialog is now an Open dialog rather than a
  Save one; saved ROI colors (written as `'#rrggbb'` strings) are parsed as
  such instead of being indexed as `(r, g, b)` triples, which had made loading
  any ROI file raise `TypeError`; and loaded masks are rotated back into the
  viewer's orientation instead of reshaped, which had silently moved every ROI
  pixel when `rotate=True` -- the setting `notebooks/02_create_rois.ipynb` uses.
  Loaded ROIs are also painted onto the image overlay now, not just listed in
  the table. All five modules are byte-identical to the source of truth;
  `__init__.py` is the sole intended deviation (this vendoring note).
- The one decision waiting on the owner is the `LICENSE` line (section 5).
- The first thing worth doing with real data is a **run-through of all three
  notebooks on one collection**, which would close most of "Not verified" above
  in a single sitting.

---

## 8. Post-audit revisions

Changes made after the eight cleanup phases closed, at the owner's request. They
are recorded here rather than folded into the sections above so that the audit
stays a record of what the cleanup did, and this stays a record of what was
decided afterwards.

### 8.1 The crop and white-reference bounds move back into notebook 01

**What changed.** `crop.crop_rows`, `crop.crop_cols` and
`white_reference.white_ref_rows` are gone from `config.yaml`. They are now
literals at the top of the notebook 01 cells that draw them — section 2 for the
crop box on the quicklook, section 4 for the white-reference lines on the cropped
RGB — each under a `TUNE THESE` banner. Values are unchanged: `[1, 1999]`,
`[95, 600]`, `[0, 530]`.

**Why.** Every other value in `config.yaml` is set once per collection, from
something you know: a path, a stretch, a class list. These three are not — you
arrive at them by trial and error, editing a number, re-running the cell and
looking at where the line fell, several times over. Routing that loop through a
second file taxes every iteration of the one step in the notebook that is
inherently iterative. It is also the step the audit deliberately left to human
judgement (B5, section 4): no check can confirm the panel spans the crop, so the
numbers belong next to the figure that shows whether it does.

This does not weaken A1. A1 was about `<<<=== You need to modify these ===>>>`
banners buried in undifferentiated code, with no way to tell a knob from
plumbing. These two cells are the opposite: named, narrated, and the only places
in the notebook the reader is asked to edit.

The companions' division of labour is the same one, read correctly:
`upwins-hsi-preprocessing` configures paths and stable processing parameters
(`smoothing_level`, `bbl_wl_ranges`) and leaves its by-eye step — drawing the
cal-panel ROIs — in the notebook, at the viewer.

**Also changed by this:**

- Notebook 01's old Part 3 cell is **split in two**. Loading the two cubes and
  plotting their raw means (now section 3) is separated from cropping and marking
  the white reference (now section 4), so the tuning loop re-crops the array
  already in memory instead of re-reading both cubes on every attempt. The save
  step becomes section 5. No computation changed and no value moved
  between cells; `image_dark_mean` is still bound in the loading cell and used by
  the conversion.
- `reflectance.check_geometry`'s messages name the variable and the notebook
  cell (`crop_rows = [...] (notebook 01, Part 2) ...`) instead of a
  `config.yaml` key. The checks themselves are untouched.
- `config.yaml`, `README.md`, `docs/data.md` and `docs/recording_runbook.md` say
  where the bounds now live. The runbook's pre-record checklist asks for
  known-good bounds ahead of time and suggests demonstrating the edit-and-re-run
  loop on camera, which is the point of the change.

**Re-verified:** both shipped collections' bounds still pass `check_geometry`,
and the same six malformed cases still raise `ValueError` naming the right
variable. Notebook 01 still round-trips byte-identically under the repo's JSON
convention and every code cell still parses.

### 8.2 Notebook 02's two screenshots removed

The two pasted PNGs showing the `ROI ClassProbs` control (1.27 MB of a 1.7 MB
repo) are deleted, and the instruction that referred to them — "as shown below" —
is now self-contained prose: click the `Name` column header rather than the rows,
then `ROI ClassProbs` at the bottom of the ROI panel. Section 4 recorded keeping
them as a decision worth revisiting; this is that decision, made the other way.
The notebook drops from 1.30 MB to 9.9 KB. Note the images stay in this repo's
git history, so this shrinks the working tree, not the clone.

### 8.3 Notebook 03 marked optional

Its title is now `03 (Optional) — ROI spectra and class separability`, with a
paragraph saying why: the notebook writes nothing, every cell produces a figure,
and the hand-off to `upwins-veg-classifier` is the ROI `.pkl` that notebook 02
already saved. It answers "are these ROIs any good" before you spend time
training on them. The README's step list and notebook table say the same.

### 8.4 Five explicit file keys; no directory search

**What changed.** `image_dir` and `dark_dir` are gone from `config.yaml`.
Notebook 01 now works from five keys, three of which you set:

```yaml
  raw_image_hdr:   .../raw_0_or.hdr      # required
  raw_image:                             # blank => raw_image_hdr minus '.hdr'
  dark_image_hdr:  .../raw_0_or.hdr      # required
  dark_image:                            # blank => dark_image_hdr minus '.hdr'
  preview_png:     .../raw_0_or.png      # required
```

A blank required key raises naming it, rather than being filled in from sort
order. `file_search.select` -- the blank-key fallback that printed candidates and
took `sorted()[0]` -- is deleted; nothing calls it.

**Why.** This is how `upwins-hsi-preprocessing` works, and the rule it removes
was only ever defending against ambiguity the search itself created. Naming the
file removes the ambiguity instead of managing it, and records which cube was
processed rather than letting sort order decide. B2's original bug was
`fnames.png[1]` / `fnames.hdr[0]` -- hardcoded indices into exactly this search.

**What was kept.** The orientation listing. `file_names` still lists every
`.png`/`.hdr` sitting alongside the configured files, so a collection folder
holding three cubes is visible rather than a surprise -- it just derives the two
directories from `os.path.dirname()` of the configured headers instead of from
config keys, and chooses nothing. Notebook 01's Part 1 keeps that beat.

**One divergence from the companion, deliberate:** blank `raw_image` /
`dark_image` still derive from the header name. That is a within-pair naming
convention, not a which-cube decision -- `same_cube` asserts the two halves
agree -- and it halves the typing on the long Headwall paths. The companion
spells both halves out.

### 8.5 Notebook 02 opens notebook 01's output by default

`roi_image` / `roi_image_hdr` left blank now mean "the reflectance pair notebook
01 wrote for `raw_image`", derived with `file_search.reflectance_paths` -- the
same mechanism, and the same shape of config comment, as
`upwins-hsi-preprocessing`'s `reflectance_image` keys. Set them only to label an
image that did not come from `raw_image`; a set value that disagrees with the
default **warns** rather than silently opening a different cube. This is 8.4's
payoff: with `raw_image` an explicit key, the default is derivable in one line
instead of re-running a directory search inside notebook 02.

Two cases the companion does not have to handle, both covered: `raw_image` may
itself be blank (derive from `raw_image_hdr` first), and notebook 02 may be run
standalone on a supplied reflectance image with no `raw_image_hdr` set at all
(then both `roi_image` keys are required, and the error says so). The `same_cube`
assert notebook 01 has on its pairs is now on this pair too, which notebook 02
previously lacked.

**Verified** for 8.4/8.5, against a synthetic collection directory: the listing
finds a second cube; the pairs resolve and assert; blank `roi_image` keys give
notebook 01's product; explicit keys matching the default warn **not at all**;
explicit keys naming a different cube warn once; a `.bin` data file still yields
`raw_0_or_ref.img`; the standalone case resolves; blank-everything raises the
error naming both options; and a mismatched pair trips the assert.

### 8.6 Comment and prose cleanup

`config.yaml` was rewritten end to end: the same content, roughly a third
shorter, with the per-key commentary cut back to what actually changes a
decision. `file_search.py`'s module docstring now describes what the module does
after 8.4. `docs/data.md` gains a *Naming the files* section replacing *Choosing
which cube gets processed*, and the runbook's *config.yaml in brief* is rewritten
around the five keys. Notebook 03 is marked optional in `config.yaml`, the
runbook and `docs/data.md` as well as in its own title (8.3).

### 8.7 The ROI viewer's dialogs open on `roi_pickle`

Notebook 02 passed no `roi_fname`, so the viewer's Save and Load ROI dialogs
opened in the working directory with no name filled in -- you saved wherever the
dialog happened to land, then edited `roi_pickle` to match before Part 3 could
read it back. It now passes the configured `roi_pickle`, so the Save dialog opens
there with that name pre-filled and Part 3 re-opens exactly what you saved. The
parent directory is created first (it may not exist in a fresh checkout), and a
blank `roi_pickle` still falls back to the viewer's own default of the working
directory.

This is `upwins-hsi-preprocessing`'s notebook 01 pattern, where `roi_fname` is
given the configured `cal_panel_rois` for the same reason: the cell that draws
the ROIs and the cell that reads them back name one file, not two. (Its notebook
03 passes a *directory* instead, since training-ROI pickles are named per
species; the viewer accepts either.) The `roi_fname` parameter has been there in
the vendored `hsi_viewer_ROI.py` all along -- this repo simply never used it.

### 8.8 Placeholder paths simplified

`config.yaml`'s example paths were the original research collections' real
names -- `data/100104_Allied_3_7_2025_2015_06_04_18_33_04/...`,
`data/4-10-2025/100124_HarrisMicro_.../raw_0_ref` -- which made the keys hard to
read at a glance and hid which parts you are meant to change. They are now
`data/my_collection/raw_0.hdr`, `data/my_collection_dark/raw_0.hdr`,
`data/my_collection/ROIs.pkl` and `data/other_collection/raw_0_ref.img`, matching
the companion's `data/my_collection/...` convention. `docs/data.md`'s suggested
layout uses the same names and now says what a real Headwall collection folder
looks like, so that naming is documented rather than merely implied by a
placeholder. The preserved 8-21-2025 Baccharis block at the foot of `config.yaml`
kept its real paths -- a record, not an example. **Superseded 2026-08-05 (8.15):
that block was deleted at the owner's request.**

### 8.9 Kernel metadata: `language_info.version` stripped

All three notebooks carried `metadata.language_info.version: "3.12.9"` -- the
Python patch level of whichever machine last saved them, written automatically by
Jupyter. It pinned nothing and was not true of any other machine: the devcontainer
builds on `python:3.12-bookworm`, whose patch differs, so the field was a standing
source of one-line diffs and of the impression that 3.12.9 was required.

It is removed from all three; the rest of `language_info` and the `kernelspec`
stay. All three notebooks' `metadata` blocks are now byte-identical to
`upwins-hsi-preprocessing`'s, which had already been cleaned this way -- so this
closes the gap C10 left rather than opening a new convention. (For the record,
`upwins-veg-classifier` still carries `version: "3.12.3"` in notebooks 01 and 02;
that is that repo's to fix.)

Re-checked at the same time, and clean in all three: no per-cell metadata, no
execution counts, no outputs.

### 8.10 Notebook 02's Part 3 marked optional

Part 3 re-opens the ROI pickle Part 2 just saved and draws the class masks back
onto the image. It writes nothing -- the `.pkl` from Part 2 is the deliverable and
what `upwins-veg-classifier` consumes -- so it is a check, not a step, and now
says so in its heading and in the notebook's intro. The runbook's Part 2 table
marks the same row optional. Same treatment as notebook 03 (8.3), one level down.

### 8.11 `hsi_viewer_array` re-synced with the `super().__init__()` fix

`hsi_viewer_array.viewer` -- the module notebook 01's two viewer cells call -- is a
`QMainWindow` subclass whose `__init__` never called `super().__init__()`. The Qt
base class was never constructed, so every inherited method raised *"super-class
`__init__()` of type viewer was never called"*. It went unnoticed because the
window you see is `pg.image()`'s, created in `show_RGB`, and no inherited method
was ever reached.

`hsi_viewer_ROI` (notebook 02's viewer), `hsi_viewer_layers` and `hsi_viewer_2`
all open with a `pg.plot()` / `close()` / `super().__init__()` preamble;
`hsi_viewer_array` and `hsi_viewer.py` did not. Fixed **in
`upwins-hsi-preprocessing` at `0692be3`** and re-synced here per decision 6c.1 --
not patched locally. All five modules are byte-identical to the source of truth
again; `__init__.py` remains the sole intended deviation. The order in that
preamble is load-bearing: constructing a `QWidget` before a `QApplication` exists
is a fatal Qt abort, and `pg.plot()` is what creates the application.

`hsi_viewer.py` still has the identical defect, deliberately: it is one of the
three unused modules in the companion's still-open **C4**, and pruning them would
make the fix moot. That decision stays where C3/C4 put it -- in the companion.

**Verified headless** (PyQt5 5.15.11, pyqtgraph 0.13.7, offscreen platform),
before and after: before, `isVisible()` raised the super-class error; after, the
base class is live. In both cases construction reached the blocking event loop and
dropping the object -- which the notebooks do, keeping no reference -- survived
garbage collection. So this was a latent defect, not the cause of the kernel
crashes seen during this session; those were a display/container problem and went
away when the container was restarted.

### 8.12 Comment and markdown pass; companion markdown style adopted

A full pass over every comment and markdown cell in the three notebooks. **No
executable code changed** — every code cell is AST-identical to its previous
version, verified cell by cell with `ast.dump`.

**Markdown now follows the companions' style**, since these cells double as the
narration script for the tutorial video:

- Paragraphs are **single unwrapped lines**, as in `upwins-hsi-preprocessing`
  and `upwins-veg-classifier`, rather than hard-wrapped at 80 columns.
- Headings are `## N. Title Case`, matching that repo's notebook 01. Notebook
  01's `Part 0`–`Part 5` become `1.`–`5.` (the imports heading becomes a bold
  lead-in, as the companion has it); notebooks 02 and 03 lose their `Part N:`
  prefixes the same way. **Every cross-reference followed** — `config.yaml`,
  `check_geometry`'s four error messages, `docs/data.md`, the runbook and this
  document now say "notebook 01, section 2" where they said "Part 2". The
  runbook's own "Part 1/2/3" headings are unchanged: those mean the three
  *videos*, not notebook sections.
- Each code cell keeps a markdown cell above it opening with a bolded lead-in
  (`**Interactive.**`, `**Load the cube into memory**`, …), which is the
  companion's pattern and reads as a spoken cue.
- Warnings that were plain paragraphs are now `> ⚠️` callouts, again as the
  companion does it.

**Comments were cut back to what the code does not already say:**

- The ~10-line `config.yaml`-loading comment, repeated verbatim in all three
  notebooks, is 5 lines and identical in all three — it is boilerplate and now
  reads as boilerplate.
- Comments that restated the markdown cell directly above them are gone
  (`# One panel per class, showing where that ROI is`, `# Examine the
  dataframe`, `# Plot an RGB image of the hyperspectral image`, and others).
- **Audit archaeology is gone from the notebooks.** Comments explaining what the
  research repo did wrong and how it was fixed — the `NameError` in notebook
  02's title, `Path().stem` versus `envi_basename`, the mean line inside versus
  outside notebook 03's loop, the bit-identical vectorization — were narrating
  this document to a client who has no reason to care. They are all still
  recorded here, which is where they belong. What stays in the notebooks is the
  live hazards: the `mu` rebinding note (section 4), the near-zero denominator,
  the `im.List` memory note.
- The four scatterplot cells in notebook 03 repeated `# get the ROI name` /
  `# get the indices for the spectra for this class` / `# scatterplot the class
  spectra at this band` on every loop. Each block now carries one header comment.
- **Commented-out code removed:** notebook 01's two `#im_wr[...] = 10000` debug
  lines. Nothing else in the three notebooks was commented-out code.

**Two pre-existing figure-labeling defects were found during this pass** and
flagged rather than fixed, since each changes what a cell draws. **The owner
then approved both fixes — see 8.13.**

### 8.13 Two inherited figure labels corrected

Both were found by the 8.12 pass, both are inherited from the research notebook,
and both were **wrong on the figure itself** — which matters more than usual
here, because these figures are what the tutorial video shows. Approved by the
owner and fixed. These are output changes: the numbers plotted are untouched,
only the words around them.

**1. The all-class-means plots were captioned with one class's name.** Notebook
03's two "every class mean on one axis" cells ended with

```python
plt.title(f'ROI Spectra for {name}')            # and the Normalized to Mean=1 variant
```

where `name` was simply whatever the `for name in roi_names:` loop just above
had left bound — the last class in the list. A plot of *all* the class means was
therefore titled as though it showed one species. Now `'ROI Class Mean Spectra'`
and `'ROI Class Mean Spectra, Normalized to Mean=1'`.

Note the same `f'ROI Spectra for {name}'` title **is correct** in the two cells
above these, where it sits *inside* the per-class loop, and it is left alone
there.

**2. The whitened and LDA scatterplots labelled component axes as wavelengths.**
All three cells set `i1, i2 = 0, 1` — the first two *components* of the
transform — and then labelled the axes

```python
plt.xlabel(f'Reflectance at {wl[i1]:.1f} nm')   # wl[0], wl[1]: two arbitrary band centers
```

so a PCA-whitened or LDA-transformed axis was captioned with the wavelengths of
the cube's first two bands, which have nothing to do with what is plotted. Now
`f'Whitened Component {i1+1}'` in the PCA cell and `f'LDA Component {i1+1}'` in
the two LDA cells.

The identical-looking labels in the **raw two-band scatterplot** are correct and
untouched: there `i1`/`i2` come from `np.argmin(np.abs(wl-550))` and
`np.argmin(np.abs(wl-680))`, so they really are band indices and the axes really
are reflectance at those wavelengths.

**Also in this commit:** the inherited f-string with no placeholders in the
two-band scatterplot title (`f'ROI Class Mean Spectra\n Vertical Lines…'`) loses
its `f`. Section 4 recorded it as harmless and left as-is; removing it changes no
output and clears the last `pyflakes` warning that was not the deliberate
side-effect import.

**Verified:** exactly six code cells differ from the previous commit at AST level
— the two titles, the three axis-label pairs and the f-string — and every
`plt.title` / `plt.xlabel` / `plt.ylabel` in the notebook was re-read to confirm
the per-class loops kept the labels that were right for them.

### 8.14 The viewers no longer leave the kernel busy

**The symptom:** open notebook 02, run the first cell, and it never finishes —
until you restart the kernel, after which the same cell runs instantly. Reported
against this repo's notebook 02 and, earlier, against the companion's notebooks
01 and 03. It looked like a stale kernel pin in the notebook metadata; it is not.
Notebook 02 carries no outputs, no execution counts, no per-cell metadata, and a
generic `python3` kernelspec.

**The cause:** every viewer ends `__init__` with `pg.exec()`, which runs the Qt
event loop **inside the kernel** and returns only when the *last* Qt window
closes. Clicking a pixel opens `self.specPlot = pg.plot()` as a separate
top-level window. Close the viewer with a spectrum plot still open and the loop
keeps running: the cell never finishes and the kernel stays busy. Jupyter keeps
kernels alive across tab closes, so reopening the notebook reconnects to that
same busy kernel and the next cell you run queues behind it — the "stall". The
restart clears it, which is also why removing the metadata pins appeared to fix
it in the companions: the restart did.

**The fix**, made in `upwins-hsi-preprocessing` at `ecef3d6` and re-synced here,
never patched locally (decision 6c.1): `hsi_viewer_ROI` and `hsi_viewer_layers`
close `self.specPlot` in a `closeEvent`; `hsi_viewer_array` never shows its
`QMainWindow` (`self.imv` is the window you close) so it wraps `imv.closeEvent`
instead. All five vendored modules are byte-identical to the source of truth
again, `__init__.py` still the sole intended deviation.

**Verified headless** for all three viewers, before and after: with a spectrum
plot open, closing only the main window returned control after the change and
hung before it. The underlying rule was confirmed separately — two pyqtgraph
windows open, close one and `pg.exec()` keeps running; close both and it returns.

**Not narrated, deliberately.** A `⚠️` callout explaining the busy-kernel
mechanism was drafted for the three viewer cells and then removed: the fix covers
every window these viewers can create — the bootstrap `pg.plot()` is closed in
`__init__`, `imv` is re-parented into the layout (or is itself the main window),
`box_ROIs_frame` is a `QFrame` in a layout, and `specPlot` is now closed with the
viewer — so closing the viewer window is sufficient and the existing "close it to
return control to the notebook" line is the whole story. Since these cells are
the video script, an explanation of a fixed problem would only raise a doubt that
has to be talked back down.

---

### 8.15 Docs/comment consistency pass (2026-08-05, branch `claude/client-repo-docs-consistency-fehfiy`)

All three client repos were reviewed together for consistency with each other and
with their codebases. **This subsection is the current state and supersedes
anything above where they disagree.** Two owner decisions reframe several
entries: **the working audit documents are removed before delivery**, and **the
recording runbooks are removed before delivery**.

**What changed here:**

| Change | Why | Supersedes |
|---|---|---|
| Every citation of this file removed from the shipped tree — `config.yaml` (A5/D8), `requirements.txt` (D7), `src/upwins_microscene/reflectance.py` (B4), and the README's Layout entry | This document is removed before delivery; a client cannot resolve the reference. The comments now state their point directly instead of pointing here | The "flagged in the docstring, see B4" framing of B4, D7, D8 |
| The real-collection example block deleted from the foot of `config.yaml` | Owner request, 2026-08-05 | **D8 and §8.8 — see the correction below** |
| Every reference to `docs/recording_runbook.md` removed from `README.md` and `docs/windows_native_setup.md` | The runbook is removed before delivery | A6, §8.1's last bullet |
| README: added the up-front warning that nb01/02 need a display and that nothing ships, and a note that the markdown cells make the notebooks a written walkthrough | Both companions carried the equivalent; this one did not | A6 |
| `src/hsiViewer/__init__.py`: the note on how `upwins-veg-classifier` differs no longer reads as a changelog ("despite what this note used to say") | — | §8.12 |
| `requirements.txt`: dropped the trailing `# install with:` line | Neither companion carries it; the README covers it | §8.12 |
| `docs/recording_runbook.md`: static-export step matched to the companions and its research-repo aside dropped | Moot on delivery, but correct while the file exists | — |

**Corrections to statuses recorded above:**

- **D8 (§3) and §8.8** — both say the duplicate notebook 1's five second-collection
  values are "preserved verbatim as a labelled commented block at the foot of
  `config.yaml`". **That block was deleted on 2026-08-05 at the owner's request.**
  The duplicate notebook is still not carried over, so D8's *decision* stands, but
  the values no longer live in this repo. They remain recoverable from
  `research_UPWINS_Microscene` history at `6032500`, which is now the only copy.
  §8.8's closing sentence ("The preserved 8-21-2025 Baccharis block … keeps its
  real paths") no longer describes the tree.
- **A6** — "README, `docs/data.md`, `docs/recording_runbook.md`, and narration
  above every code cell." The runbook is being removed; the other three stand, and
  the narration is complete in all three notebooks (verified: every code cell in
  all nine notebooks across the three repos has a markdown cell directly above it).
- **§2 shipped-tree listing** — `docs/` will hold `data.md` and
  `windows_native_setup.md` on delivery. `recording_runbook.md` and this file are
  removed; `docs/windows_native_setup.md` was added on branch
  `claude/windows-python-setup-runbook-pzlwma` and merged here.
- **Inherited C4** — worth a warning for whoever acts on it. This repo imports
  `hsi_viewer_ROI` and `hsi_viewer_array`; `upwins-hsi-preprocessing` imports
  `hsi_viewer_ROI` and `hsi_viewer_layers`. The unused sets are therefore
  *different*, and deleting an unused module in one repo must not be mirrored into
  the other.

### Deferred — owner decisions still outstanding

Carried forward from §5 and added to on 2026-08-05.

- [ ] **The `LICENSE` copyright line.** This repo says
      `Copyright (c) 2025 William F Basener`; both companions say
      `Copyright (c) 2025 upwins`. Explicitly deferred again 2026-08-05 along with
      the rest of the attribution question. One answer closes it in all three repos.
- [ ] **Attribution / NSF grant wording** (the companions' P2-9 / D) — same
      deferral, same single confirmation.
- [ ] **Whether a microscene tutorial video is recorded.** Still open, but it no
      longer blocks the cross-repo naming below: the owner settled that
      separately on 2026-08-12. What still depends on it is the video numbering
      item further down.
- [x] **Cross-repo naming.** ✅ **Done (2026-08-12).** The owner decided that
      this repo is a companion to both others, so the naming is now reciprocal in
      all three. `upwins-hsi-preprocessing`'s README drops "the first half" for a
      `Companion repos:` paragraph naming this repo as the benchtop sibling
      producer, and its `src/hsiViewer/__init__.py` names this repo as the holder
      of the vendored copy. `upwins-veg-classifier` credits both producers in
      `README.md`, `docs/data.md`, `src/hsiViewer/__init__.py` and
      `src/hsiViewer/hsi_viewer_ROI.py`. Nothing changed in this repo — its
      README, `docs/data.md` and `src/hsiViewer/__init__.py` already named both
      companions, and that wording is what the other two were matched to.
- [ ] **Video numbering, if the videos are recorded.** The runbooks are being
      removed, and they were the only statement of the series order (this repo
      "Video 3", `upwins-hsi-preprocessing` "Video 1", `upwins-veg-classifier`
      "Video 2" — though the veg runbook never claimed a number itself). If the
      ordering is still wanted it needs a home outside the runbooks.
- [ ] **Notebook structure — no action needed here.** Recorded so it is not
      mistaken for an omission: this repo's notebooks are the house style the other
      two were measured against (an H1 title + intro cell on each, numbered
      `## N.` sections throughout). Restructuring the companions to match was
      deferred on 2026-08-05.
- [ ] **`docs/data.md`'s `TODO (data owner)`** — the imagery download link or DOI.
      Until it is filled in, a fresh clone has no way to obtain the data.
- [ ] **Delete this file** before delivery, along with `docs/recording_runbook.md`.
      Nothing that ships references either.
