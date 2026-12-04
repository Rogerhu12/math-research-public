"""Plot the native 5-degree histories from the two measured fixed/synchronous archives."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_archive(folder, spec):
    archive = folder / f"{spec['artifact']}.zip"
    raw = archive.read_bytes()
    if len(raw) != spec['zip_bytes'] or digest(raw) != spec['zip_sha256']:
        raise ValueError(f"Different original archive {archive.name}")
    with zipfile.ZipFile(io.BytesIO(raw)) as handle:
        data = handle.read(spec['member'])
    if len(data) != spec['bytes'] or digest(data) != spec['sha256']:
        raise ValueError(f"Different history table {spec['member']}")
    rows = csv.DictReader(io.StringIO(data.decode('utf-8')))
    return [r for r in rows if r.get('group', 'loaded') == 'loaded']


def physical_rows(rows, start, torque):
    if [int(r['index']) for r in rows] != list(range(start, 145)):
        raise ValueError("Missing or repeated measured control")
    values = []
    for i, row in enumerate(rows, start):
        angle = 5*min(i, 144-i)
        if not math.isclose(float(row['theta_deg']), angle, abs_tol=1e-9) or row['stationary'] != 'True':
            raise ValueError(f"Different angle or unresolved native first variation at {i}")
        plus, minus = float(row['plus_force_N']), float(row['minus_force_N'])
        values.append([angle, (plus+minus)/2, float(row[torque]), float(row['amplitude_ratio'])])
    result = np.array(values)
    if not np.isfinite(result).all():
        raise ValueError("Nonfinite physical reading")
    return result


def draw(first, second, rms, path):
    navy, red, green = '#224f76', '#b6442c', '#166b62'
    fig, axes = plt.subplots(4, 1, sharex=True, figsize=(10.5, 7.8),
                            gridspec_kw={'height_ratios':[1,1,1,1.08]})
    fig.subplots_adjust(left=.172, right=.974, bottom=.105, top=.83, hspace=.24)
    fig.text(.172,.962,'Two successive turns of the 0.2 mm shell',size=20,weight='bold',color='#173549')
    fig.text(.172,.917,'Fixed finger separation  ·  Synchronous polar rotation  ·  F15 displacement space  ·  5° controls',
             size=11,color='#3e5361')
    index = np.arange(145)
    labels = ('Mean per-finger\nforce (N)', 'Total drive\ntorque (N·m)', 'Lobe amplitude\nratio')
    for column, (ax, ylabel) in enumerate(zip(axes[:3], labels), 1):
        ax.plot(index, first[:,column], color=navy, lw=2.3, label='First turn')
        ax.plot(index, second[:,column], color=red, lw=1.45, dashes=(4,2), label='Second turn')
        ax.set_ylabel(ylabel, rotation=0, ha='right', va='center', labelpad=10, fontsize=9)
    fig.legend(*axes[0].get_legend_handles_labels(),loc='upper left',bbox_to_anchor=(.162,.907),
               ncols=2,frameon=False,fontsize=10,handlelength=3)
    axes[3].semilogy(index[1:], rms, color=green, lw=1.4)
    axes[3].set_ylabel('Shape RMS\n(mm)', rotation=0, ha='right', va='center',labelpad=10,fontsize=9)
    axes[3].set_yticks([1e-6,1e-4,1e-2,1.],['10⁻⁶','10⁻⁴','10⁻²','1'])
    for ax in axes:
        ax.axvspan(72,144,color='#eff3f6',zorder=-3)
        ax.axvline(72,color='#8ca0ab',lw=.8)
        ax.grid(axis='y',color='#cad3d8',lw=.5)
        ax.spines[['top','right']].set_visible(False)
        ax.spines[['left','bottom']].set_color('#96a7af')
        ax.tick_params(labelsize=9, width=.6, colors='#394e59')
        ax.set_xlim(0,144)
    axes[3].set_xticks(np.arange(0,145,18), ['0°','90°','180°','270°','360°','270°','180°','90°','0°'])
    axes[3].set_xlabel('Commanded end angle in loading order', fontsize=10, labelpad=6)
    fig.text(.172,.032,'Shape RMS compares the two held material surfaces at the same step in the fixed hand frame.',
             size=9,color='#3e5361')
    fig.text(.172,.009,'Displacement-space convergence of these histories remains unverified.', size=9,color='#3e5361')
    path.parent.mkdir(parents=True,exist_ok=True)
    with io.BytesIO() as buffer:
        fig.savefig(buffer, format='png', dpi=128, facecolor='white')
        plt.close(fig)
        buffer.seek(0)
        with Image.open(buffer) as original:
            palette = original.convert('RGB').quantize(colors=96)
            palette.save(path, format='PNG', optimize=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--archives',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    plan=json.loads(args.plan.read_bytes())
    root=Path(__file__).resolve().parents[1]
    receipt=(root/plan['acceptance']['path']).read_bytes()
    if digest(receipt)!=plan['acceptance']['sha256']:
        raise ValueError('Changed published recurrence acceptance')
    measured=json.loads(receipt)['fixed_sync_second_turn']
    a=read_archive(args.archives,plan['first'])
    b=read_archive(args.archives,plan['second'])
    first=physical_rows(a,0,'drive_torque_Nm')
    continuation=physical_rows(b,1,'torque_Nm')
    second=np.vstack((first[-1],continuation))
    if a[-1]['x_sha256']!=measured['first_terminal_x'] or len(b)!=measured['physical_steps']:
        raise ValueError('The second turn did not start from the signed first endpoint')
    rms=np.array([float(r['full_native_material_position_RMS_mm']) for r in b])
    if not np.all(np.isfinite(rms)&(rms>0)):
        raise ValueError('Invalid measured same-control distance')
    for readings, key in ((first,'first_turn_trapezoidal_common_moment_work_J'),
                          (second,'second_turn_trapezoidal_common_moment_work_J')):
        angle=np.deg2rad(readings[:,0])
        work=float(np.sum(np.diff(angle)*(readings[1:,2]+readings[:-1,2])/2))
        if not math.isclose(work, measured[key],abs_tol=1e-13,rel_tol=1e-13):
            raise ValueError('The plotted controls or total moment differ from the accepted signed work')
    draw(first,second,rms,args.output)
    print(json.dumps(dict(output=str(args.output),first_rows=len(first),second_rows=len(second),
        final_RMS_mm=rms[-1],sha256=digest(args.output.read_bytes())),indent=2))


if __name__=='__main__':
    main()
