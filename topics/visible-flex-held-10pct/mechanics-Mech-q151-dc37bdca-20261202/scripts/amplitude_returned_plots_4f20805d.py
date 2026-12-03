"""Plot signed, already returned K17 fields; no shell solve or reintegration."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

import amplitude_thickness_competitors_4f20805d as saved

BASE = Path(__file__).resolve().parents[1]
HELPER_SHA = 'a4b178b64cf2ed5fa0fd4e35b215d988a0a820e29493d966e30c142dd11ef952'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def replay_summary(out):
    path = BASE/'parameters/free_shell_H150_h020_K17_summary_4f20805d.json'
    p = json.loads(path.read_text())
    script = BASE/p['script']
    if digest(script) != p['script_sha256']:
        raise ValueError('Summary script differs from its recorded input')
    args = list(p['argv'])
    for i in (2, 3):
        args[i] = str(out/Path(args[i]).name)
    version = subprocess.check_output(['node', '--version'], text=True).strip()
    subprocess.run(['node', str(script), *args], cwd=BASE, check=True, capture_output=True, text=True)
    actual = {'summary': digest(args[2]), 'states_csv': digest(args[3])}
    if actual != p['output_sha256']:
        raise ValueError('Actual Node replay differs from the saved V8 summary: '+repr(actual))
    return {'node': version, 'parameter_sha256': digest(path), 'script_sha256': digest(script),
            'output_sha256': actual, 'physical_solves': 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--tags', default='010,020,060')
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    if digest(saved.__file__) != HELPER_SHA:
        raise ValueError('Signed-source loader changed')
    replay = replay_summary(out)
    tags = args.tags.split(',')
    if len(set(tags)) != len(tags) or not all(x in ('010', '020', '040', '060', '080') for x in tags):
        raise ValueError('Expected distinct H150 thickness tags')
    plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False,
                         'figure.facecolor': 'white', 'axes.grid': True, 'grid.alpha': .18})
    colors = {a: c for a, c in zip((0, 30, 45, 60, 90), ('#242f40', '#007f86', '#dc7c1c', '#b23868', '#6557ae'))}
    records, inputs, figures = [], {}, []
    phase_figure, phase_axes = plt.subplots(1, len(tags), figsize=(4.2*len(tags), 4.3), squeeze=False, sharey=True)
    for col, tag in enumerate(tags):
        by_kind, provenance = saved.load_case(tag)
        inputs[tag] = provenance
        doc, fine = by_kind['amplitude']
        h = doc['h_mm']
        if len(doc['states']) != 250:
            raise ValueError('Expected complete five-angle two-history 25-point amplitude paths')
        fig, axes = plt.subplots(1, 3, figsize=(12.8, 4.6))
        for ax, key, label in zip(axes, ('total_J', 'membrane_J', 'bending_J'), ('Total', 'Membrane', 'Bending')):
            for angle, color in colors.items():
                for branch, linestyle in (('from-full', '-'), ('from-revolution', '--')):
                    curve = [s for s in doc['states'] if s['degree']==angle and s['branch']==branch]
                    if len(curve) != 25:
                        raise ValueError('Missing amplitude controls')
                    ax.plot([s['C_over_C0'] for s in curve], [1000*s[key] for s in curve],
                            color=color, ls=linestyle, lw=1.45, marker='.', ms=3.2,
                            label=f'{angle} deg' if branch=='from-full' else None)
            ax.set(xlim=(1.01, -.01), xlabel='Lobe amplitude C / C0', ylabel=f'{label} energy (mJ)')
        axes[0].legend(frameon=False, ncol=2, fontsize=8)
        fig.suptitle(f'H150, h = {h:g} mm | Native K17 samples; spatial convergence not accepted', fontsize=12)
        fig.text(.5, .025, 'Solid: from full amplitude. Dashed: from revolution. Lines connect saved controls; no interpolation extrema.',
                 ha='center', fontsize=8.5)
        fig.tight_layout(rect=(0, .06, 1, .92))
        path = out/f'q151_amplitude_H150_h{tag}_K17_4f20805d.png'
        fig.savefig(path, dpi=160)
        plt.close(fig)
        figures.append(path)
        cycle, fine_cycle = by_kind['cycle']
        if len(cycle['states']) != 74:
            raise ValueError('Expected complete 37+37 phase controls')
        ax = phase_axes[0, col]
        for branch, linestyle, color in (('forward', '-', '#007f86'), ('return', '--', '#b23868')):
            curve = [s for s in cycle['states'] if s['branch']==branch]
            ax.plot([s['degree'] for s in curve], [s['C_over_C0'] for s in curve], color=color,
                    ls=linestyle, lw=1.5, marker='.', ms=4, label=branch)
        ax.set(title=f'h = {h:g} mm', xlabel='Controlled azimuth alpha (deg)', xlim=(0, 180), ylim=(-.025, 1.055))
        ax.set_xticks((0, 45, 90, 135, 180))
        ax.legend(frameon=False, fontsize=8)
        if col==0:
            ax.set_ylabel('Lobe amplitude C / C0')
        for kind in ('amplitude', 'cycle'):
            native, dense = by_kind[kind]
            for i, (row, readback) in enumerate(zip(native['states'], dense, strict=True)):
                records.append({'h_mm': h, 'kind': kind, 'ordinal': i, 'branch': row['branch'],
                                'alpha_deg': row['degree'], 'C_over_C0': row['C_over_C0'],
                                'total_J': row['total_J'], 'membrane_J': row['membrane_J'],
                                'bending_J': row['bending_J'], 'torque_Nm': row['torque_Nm'],
                                'mid_abs': row['mid_abs'], 'surface_abs': row['surface_abs']})
    phase_figure.suptitle('Phase-only loading and return | Native K17; fine-quadrature stationarity not accepted', fontsize=12)
    phase_figure.text(.5, .018, '15-degree trial snapshots; 5-degree loading steps. Saved branch variations are not accepted physical jumps or hysteresis.',
                      ha='center', fontsize=8.5)
    phase_figure.tight_layout(rect=(0, .055, 1, .91))
    path = out/'q151_phase_only_returned_K17_4f20805d.png'
    phase_figure.savefig(path, dpi=160)
    plt.close(phase_figure)
    figures.append(path)
    table = out/'amplitude_returned_plot_data_4f20805d.csv'
    with table.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)
    for path in figures:
        if path.stat().st_size >= 5_000_000:
            raise ValueError('Figure exceeds repository file limit')
    receipt = {'schema': 'q151-signed-returned-plots-v1', 'source_revision': saved.REV, 'source_run': saved.RUN,
               'inputs_sha256': inputs, 'plot_script_sha256': digest(__file__), 'loader_sha256': HELPER_SHA,
               'tags': tags, 'python': platform.python_version(), 'matplotlib': matplotlib.__version__,
               'h020_summary_actual_node_replay': replay, 'new_equilibrium_solves': 0,
               'accepted_complete_physical_case': False, 'plotted_records': len(records),
               'files': {p.name: {'bytes': p.stat().st_size, 'sha256': digest(p)} for p in [*figures, table]}}
    (out/'amplitude_returned_plots_4f20805d.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps({'plotted_records': len(records), 'figures': len(figures), 'h020_node_replay': 'byte-identical'}))


if __name__=='__main__':
    main()
