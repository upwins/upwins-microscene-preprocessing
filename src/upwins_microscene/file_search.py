"""Locate the files that make up a microscene collection.

A collection directory holds the raw hyperspectral cube (an ENVI ``.hdr`` header
plus its data file) and usually a ``.png`` quicklook written by the Headwall
software when the image was captured. The dark frame -- an image acquired with
the lens cap on, immediately before the collection -- lives in its own directory
and is subtracted before the reflectance conversion.

`file_names` finds the candidates; `select` decides which one to use, from
`config.yaml` where you have said so and from sort order where you have not.
"""
import os


class file_names:
    """The filenames of each supported type found in a collection.

    Supported types:

    - ``.png`` -- an RGB quicklook created by the Headwall software when the
      hyperspectral image is captured. Used only to preview the crop bounds.
    - ``.hdr`` -- an ENVI header (a text file) holding a cube's metadata.
    - dark ``.hdr`` -- the same, for the collection's dark image.

    Every list holds absolute paths and is empty when nothing of that type is
    present. (The version of this class in the research repo appended the string
    ``'None'`` instead, which surfaced much later as ``FileNotFoundError: 'None'``;
    `select` raises immediately instead, naming the directory it searched.)
    """

    def __init__(self, dir, dir_dark):
        self.dir = dir
        self.dir_dark = dir_dark
        self.png = []
        self.hdr = []
        self.dark_hdr = []

    def find_files(self):
        """Search the two directories and record what was found.

        Safe to call more than once, and on more than one instance: every list
        is rebuilt from scratch and written to `self`. (The research repo's copy
        appended to a module-level `fnames` global instead, so a second instance
        silently extended the first one's lists.)
        """
        self.png = sorted(os.path.join(self.dir, f)
                          for f in os.listdir(self.dir) if f.endswith('.png'))
        self.hdr = sorted(os.path.join(self.dir, f)
                          for f in os.listdir(self.dir) if f.endswith('.hdr'))
        self.dark_hdr = sorted(os.path.join(self.dir_dark, f)
                               for f in os.listdir(self.dir_dark) if f.endswith('.hdr'))
        return self

    def print_all(self):
        """Print every filename found, grouped by type."""
        for label, found in (('png images', self.png),
                             ('hdr files', self.hdr),
                             ('dark hdr files', self.dark_hdr)):
            print(label + ':')
            if not found:
                print('    (none found)')
            for fname in found:
                print('    ' + fname)


def select(candidates, configured, key, kind, directory):
    """Return the one file to use, and say out loud which one that is.

    `configured` is the value of `config.yaml`'s `key`. When it is set, it wins.
    When it is blank, the alphabetically first candidate is used and every
    candidate is printed with the chosen one marked -- so a directory holding
    more than one cube never silently decides for you.

    Raises `FileNotFoundError` naming `directory` (or `key`) rather than letting
    a missing file surface later as a confusing open() failure.
    """
    if configured:
        if not os.path.exists(configured):
            raise FileNotFoundError(
                f"config.yaml key '{key}' points at {configured!r}, which does not exist.")
        print(f"{kind}: {configured}   (config.yaml key '{key}')")
        return configured

    if not candidates:
        raise FileNotFoundError(
            f"No {kind} found in {directory!r}. Either point that directory at a "
            f"collection that contains one, or set config.yaml key '{key}' to the "
            f"file you want.")

    ordered = sorted(candidates)
    chosen = ordered[0]
    print(f"{kind}: config.yaml key '{key}' is blank, so the first of "
          f"{len(ordered)} candidate(s) in {directory} is used:")
    for candidate in ordered:
        print(('  --> ' if candidate == chosen else '      ') + candidate)
    return chosen
