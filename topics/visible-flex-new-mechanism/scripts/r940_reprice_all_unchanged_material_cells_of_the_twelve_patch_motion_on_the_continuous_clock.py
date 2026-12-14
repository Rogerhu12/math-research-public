"""Keep the twelve physical patches and test the full complement at two tighter prices."""
import hashlib
import json
import multiprocessing as mp
import os
import sys
from collections import Counter
from pathlib import Path

import r940_cover_the_initial_axis_and_every_time_of_the_new_physical_quartic_pressure_field as base

# Half-open panel rectangles in the common angular half and radial coordinates.
# The preceding certificates already cover both physical sides on their closures.
RECTANGLES = [[91,101,69,74],[32,42,48,53],[56,68,69,74],[101,109,69,74],[104,112,74,79],[58,66,48,53],[112,120,76,81],[104,112,48,53],[93,101,48,53],[102,110,56,61],[16,24,58,63],[2,10,48,53]]
EXCLUDED = {(j, k) for j0, j1, k0, k1 in RECTANGLES
            for j in range(j0, j1) for k in range(k0, k1)}
assert len(EXCLUDED) == 520


def verify_sector(sector):
    base.cache.clear()
    rows = []
    for j in range(6 * sector, 6 * sector + 6):
        left = base.full(j)
        right = base.full(239 - j)
        for k in range(102):
            if (j, k) in EXCLUDED:
                continue
            first = base.quartics(left, j, k)
            second = base.quartics(right, 239 - j, k)
            data = base.m.derivs(first[0], k, False)
            for side, physical in enumerate((first, second)):
                for link in physical[2]:
                    for control in link:
                        data.extend(base.m.derivs(control, k, side))
            assert len(data) == 711 * 36
            price = 0
            for trial in (74.6, 74.73, 74.7482):
                passed, stats = base.m.verify(data, trial)
                if passed:
                    price = trial
                    break
            rows.append([j, k, price])
            if price != 74.6:
                print('MATERIAL_PRICE', j, k, price, flush=True)
        print('COLUMN', j, Counter(row[2] for row in rows), flush=True)
        del left, right
    return rows


def main():
    base.initialize(sys.argv[4])
    base.sharpen()
    part = int(os.environ['PART'])
    assert 0 <= part < 5
    sectors = range(part, 20, 5)
    rows = []
    with mp.get_context('fork').Pool(4) as pool:
        for records in pool.imap_unordered(verify_sector, sectors):
            rows.extend(records)
    expected = {(j, k) for j in range(120) if (j // 6) % 5 == part
                for k in range(102)} - EXCLUDED
    assert len(rows) == len(expected) and {(j, k) for j, k, _ in rows} == expected
    data = json.dumps(sorted(rows), separators=(',', ':')).encode()
    Path('rechecked.json').write_bytes(data)
    print('COVER', part, len(rows), Counter(row[2] for row in rows),
          'unresolved', sorted((j, k) for j, k, level in rows if not level),
          'sha256', hashlib.sha256(data).hexdigest(), flush=True)


if __name__ == '__main__':
    main()
