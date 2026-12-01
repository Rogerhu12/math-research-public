"""Apply the original whole-disk Bernstein certificate using row tiles.

All sample extrema are merged before computing the published geometric
quantities. The preliminary tile calculations never write a certificate.
"""
from functools import lru_cache
import sys

import numpy as np

from refine_q151 import CAP

sys.path.insert(0, str(CAP))
import regular_tensor_certificate as original


def main():
    base = original.Audit
    source_convert = original.convert
    decoded = {}
    def convert(row, mode, axis, kind, degree, *, radius):
        key = (id(row), mode, axis, kind, degree, radius)
        if key not in decoded:
            decoded[key] = source_convert(row, mode, axis, kind, degree, radius=radius)
        return decoded[key]

    original.convert = convert
    original.polynomials = lru_cache(maxsize=1)(original.polynomials)
    original.trig = lru_cache(maxsize=2)(original.trig)
    extrema = []
    counts = []
    tile = 0
    finish = False
    total_rows = None
    class RowTile(base):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            nonlocal total_rows
            if total_rows is None:
                total_rows = len(self.radial)
            assert total_rows == len(self.radial)
            rows = slice(tile, tile+192)
            self.radial = self.radial[rows]
            self.cosrad = self.cosrad[rows]
            self.x = original.Box(self.x.l[rows], self.x.h[rows])
            self.index = 0
            counts.append(self)

        def bound(self, value, degree, frequency):
            i = self.index
            self.index += 1
            if i == len(extrema):
                assert tile == 0 and not finish
                extrema.append([degree, frequency, np.inf, -np.inf])
            row = extrema[i]
            assert row[:2] == [degree, frequency]
            if finish:
                # The existing bound needs the extrema of the entire verified grid.
                value = original.Box(np.asarray(row[2]), np.asarray(row[3]))
            else:
                row[2] = min(row[2], value.l.min())
                row[3] = max(row[3], value.h.max())
            return super().bound(value, degree, frequency)

    original.Audit = RowTile
    original_write = original.write
    original.write = lambda *a, **k: None
    original.print = lambda *a, **k: None
    while total_rows is None or tile < total_rows:
        original.main()
        assert counts.pop().index == len(extrema)
        tile += 192
    tile, finish = 0, True
    original.write = original_write
    original.print = print
    original.main()
    assert counts.pop().index == len(extrema)


if __name__ == "__main__":
    main()
