"""Plot relative differences at the eight measured common outgoing controls."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.colors import ListedColormap

ROWS = (
    ('C_mm', 'Lobe amplitude'),
    ('total_J', 'Total energy'),
    ('membrane_J', 'Membrane energy'),
    ('bending_J', 'Bending energy'),
    ('torque_Nm', 'Drive torque'),
    ('quadrature_mid_abs', 'Midsurface strain peak'),
    ('quadrature_exterior_abs', 'Outer-face strain peak'),
    ('quadrature_interior_abs', 'Inner-face strain peak'),
    ('maximum_surface_abs', 'Peak across both faces'),
)
DEGREES = range(5, 41, 5)


def read_values(summary_file, csv_file, expected_sha):
    summary = json.loads(summary_file.read_bytes())
    digest = lambda file: hashlib.sha256(file.read_bytes()).hexdigest()
    if digest(summary_file) != expected_sha or digest(csv_file) != summary['csv_sha256']:
        raise ValueError('The G5 comparison table or its source summary has changed')
    values = {}
    with csv_file.open(newline='') as f:
        for row in csv.DictReader(f):
            key = (row['quantity'], int(row['degree']))
            legacy, fixed = float(row['F15_G5']), float(row['F5_G5'])
            relative = abs(legacy - fixed) / abs(fixed)
            if (key in values or not math.isclose(relative, float(row['relative_to_abs_F5']), rel_tol=1e-12)
                    or int(row['within_2pct']) != (relative <= .02)):
                raise ValueError('Inconsistent source entry '+repr(key))
            values[key] = relative * 100
    if set(values) != {(name, angle) for name, _ in ROWS for angle in DEGREES}:
        raise ValueError('Expected nine observables at eight common angles')
    return [[values[name, angle] for angle in DEGREES] for name, _ in ROWS]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--table', type=Path, required=True)
    ap.add_argument('--summary', type=Path, required=True)
    ap.add_argument('--summary-sha', required=True)
    ap.add_argument('--png', type=Path, required=True)
    a = ap.parse_args()
    values = read_values(a.summary, a.table, a.summary_sha)
    fig, ax = plt.subplots(figsize=(9.8, 5.9))
    fig.subplots_adjust(left=.255, right=.974, top=.775, bottom=.175)
    colors = ['#dcebf0', '#f7d3a2']
    flags = [[int(value > 2) for value in row] for row in values]
    ax.imshow(flags, cmap=ListedColormap(colors), vmin=0, vmax=1, aspect='auto', interpolation='nearest')
    for i, row in enumerate(values):
        for j, value in enumerate(row):
            ax.text(j, i, f'{value:.3g}', va='center', ha='center', color='#172935',
                    fontsize=9.4, weight='semibold' if flags[i][j] else 'normal')
    ax.set_xticks(range(len(DEGREES)), [f'{angle}°' for angle in DEGREES])
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(ROWS)), [title for _, title in ROWS])
    ax.set_xticks([k-.5 for k in range(len(DEGREES)+1)], minor=True)
    ax.set_yticks([k-.5 for k in range(len(ROWS)+1)], minor=True)
    ax.grid(which='minor', color='white', linewidth=2)
    ax.tick_params(which='both', length=0, pad=6, labelsize=10)
    ax.spines[:].set_visible(False)
    fig.text(.05,.93,'H150, 0.6 mm wall · Effect of the material displacement space',fontsize=16,weight='semibold')
    fig.text(.05,.876,'G5 equilibria at equal prescribed outgoing angles. Cells show |F15 − fixed F5| / |fixed F5|, in percent.',fontsize=10)
    handles=[Patch(color=colors[0],label='≤ 2%'),Patch(color=colors[1],label='> 2%')]
    fig.legend(handles=handles,loc='lower left',bbox_to_anchor=(.047,.073),ncol=2,frameon=False,
               handlelength=1.2,columnspacing=1.7,fontsize=9)
    fig.text(.05,.048,'The 30° F15 well used to start the 35° step matches the loading branch to 6.15 × 10⁻⁷ mm registered RMS.',
             fontsize=8.7,color='#364750')
    a.png.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(a.png,dpi=160,metadata={'Software':'Matplotlib'})
    plt.close(fig)


if __name__=='__main__':
    main()
