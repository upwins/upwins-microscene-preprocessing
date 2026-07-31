# Audit / handoff — `upwins-microscene-preprocessing`

This repo was cut from **`upwins/research_UPWINS_Microscene`** @ `6032500` (`main`)
following that repo's `docs/CLEANUP_PLAN.md`. This document is the record of what
moved, what changed, what was deliberately left alone, and what could and could not
be verified here. It is the analogue of `upwins-hsi-preprocessing`'s
`AUDIT_HANDOFF.md` and `upwins-veg-classifier`'s `docs/temp_auditplan.md`.

Section 1 lands with the phase-1 (fidelity import) commit; the remaining sections
land with phase 8.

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
in phase 3), the three stale notebook PDF exports, the third-party IEEE paper, the
four `from_*/` per-person upload folders, `in_development_code/`, and the committed
5.8 MB ROI pickle `test_baccharis_ham_with_backgrounds.pkl` (§6a decision 1:
nothing ships).
