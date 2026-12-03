"""Compare actual and geometrically scaled feasible fields at ten common normalized amplitude controls."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
H='results/free_shell_H150_four_actual_L2_five_i1_to2_received_4f20805d.csv'
D='results/free_shell_D150_actual_L2_five_positive_i1_to3_received_4f20805d.csv'
GEOMETRY='parameters/amplitude_4f20805d.json'
SOURCES={H:'3a8b5c06928d474ac187a9dc898e8e6215310dbb7c1835073dd2f9714e07610b',
         D:'8d0f2deec8f719832296b15273e465346ed252be6406814afe9f1177a6675fbd',
         GEOMETRY:'3090e7a503803362931bba433070dd0f72f27045a5be98dbd2f841f36054d844'}


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def at_scale(row,length_scale,target_h):
    factor=target_h/float(row['h_mm'])
    return length_scale**2*factor*float(row['membrane_J'])+factor**3*float(row['bending_J'])


def calculate(base,out):
    if not all(checksum(base/k)==v for k,v in SOURCES.items()):raise ValueError('Different physical input table')
    s=json.loads((base/GEOMETRY).read_bytes())['D150_over_H150']
    def table(file):
        with (base/file).open() as inp:
            return {(int(r['degree']),int(r['index']),float(r['h_mm'])):r for r in csv.DictReader(inp)}
    Hfields,Dfields=table(H),table(D)
    rows=[]
    for a in (0,30,45,60,90):
        for i in (1,2):
            d=Dfields[a,i,.6];h4,h8=(Hfields[a,i,h] for h in (.4,.8))
            if not (d['size']=='D150' and float(d['scale'])==s and all(h['size']=='H150' and float(h['scale'])==1 for h in (h4,h8)) and
                    all(t['stationarity_both']=='true' and t['energy_force_amplitude_2pct']=='true' for t in (d,h4,h8))):
                raise ValueError('Noncomparable source solutions')
            for h in (h4,h8):
                if max(abs(float(d['C_over_C0'])-float(h['C_over_C0'])),abs(float(d['C_mm'])-s*float(h['C_mm'])),
                       abs(float(d['S_mm'])-s*float(h['S_mm'])))>1e-10:raise ValueError('Different material controls')
            dU=float(d['total_J']);h8U=float(h8['total_J'])
            Hd4,Hd8=at_scale(h4,s,.6),at_scale(h8,s,.6)
            Dh8=at_scale(d,1/s,.8)
            rows.append(dict(alpha_deg=a,i_from_full=i,C_over_C0=float(d['C_over_C0']),D150_C_mm=float(d['C_mm']),
                H150_C_mm=float(h8['C_mm']),D150_h060_actual_J=dU,H150_h040_scaled_to_D150_h060_J=Hd4,
                H150_h080_scaled_to_D150_h060_J=Hd8,H150_h080_actual_J=h8U,D150_h060_scaled_to_H150_h080_J=Dh8,
                H040_to_D_relative_excess=(Hd4-dU)/dU,H080_to_D_relative_excess=(Hd8-dU)/dU,
                D_to_H080_relative_excess=(Dh8-h8U)/h8U,D150_x_sha256=d['x_sha256'],H150_h080_x_sha256=h8['x_sha256'],
                H150_h040_x_sha256=h4['x_sha256']))
    out.mkdir(exist_ok=True,parents=True)
    stem='free_shell_D150_H150_feasible_near_full_4f20805d'
    csv_file=out/(stem+'.csv')
    with csv_file.open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    profiles={}
    for key in ('H040_to_D_relative_excess','H080_to_D_relative_excess','D_to_H080_relative_excess'):
        low=min(rows,key=lambda r:r[key]);high=max(rows,key=lambda r:r[key])
        profiles[key]=dict(minimum=low[key],minimum_alpha_i=[low['alpha_deg'],low['i_from_full']],
            maximum=high[key],maximum_alpha_i=[high['alpha_deg'],high['i_from_full']])
    summary=dict(inputs_sha256=SOURCES,count=len(rows),size_factor=s,D150_h060_equivalent_H150_wall_mm=.6/s,
        angular_grid=128,rules='original48 material-ring L2 equilibria; G5 readouts',
        control='equal C/C0 at equal alpha; target lengths and thickness held at their target values for both energies',
        energy_of_rescaled_field='lambda^2 (h_target/h_source) U_membrane + (h_target/h_source)^3 U_bending',
        excess_denominator='actual target-state total potential energy at the same C and angle',
        observed=profiles,source_fields_reoptimized=0,transferred_fields_assessed_for_stationarity=False,
        global_minima_or_history_connection_verified=False,table_sha256=checksum(csv_file))
    (out/(stem+'.json')).write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=BASE);p.add_argument('--out',type=Path,default=BASE/'results')
    a=p.parse_args();calculate(a.base,a.out)
