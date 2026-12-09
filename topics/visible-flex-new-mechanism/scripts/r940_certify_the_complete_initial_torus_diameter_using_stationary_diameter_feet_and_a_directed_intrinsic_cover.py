"""Certify the complete initial diameter for the latest accepted real torus, independently of a candidate metric."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
from inspect import getsource
import os, json, subprocess, tarfile
import numpy as np
import r940_enclose_the_same_two_material_witnesses_after_the_certified_centered_chart_and_the_actual_full_affine_world_step as marked
from flint import ctx
import r940_enclose_the_two_actual_released_material_markers_in_their_straight_guides_and_every_following_torus_world_map as marks

base=marks.base
chain=marks.chain


def compile_kernel():
    code=getsource(base.write_cpp).split("    Path('prove-new-endpoint-pair.cpp')")[0]
    code=code.replace('def write_cpp():','def common():')+'    return core+cc+geom\n'
    scope={'chain':chain,'Path':Path,'__file__':base.__file__}
    exec(code,scope)
    previous=Path(base.__file__).with_suffix('.cpp').read_text()
    previous=previous[:previous.index('J actual(')].replace('groups[3]','groups[4]')
    text=scope['common']()+previous+Path(__file__).with_suffix('.cpp').read_text()
    Path('initial-diameter-net.cpp').write_text(text)
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off',
                    'initial-diameter-net.cpp','-o','whole-net'],check=True)


def write_fourth(d):
    exact=marks.jets.exact
    rows=[];M=[[F(0) for i in range(3)] for j in range(3)];o=[F(0)]*3
    def row(degree,c,e,n,w,r):
        vals=[*map(exact,c),*map(exact,e),*map(exact,n),exact(w),exact(r)]
        return str(degree)+' '+' '.join(base.dyadic(y) for y in vals)
    if 'world_controls' in d:
        f=[d[f'field_0_{i}'] for i in range(4)]
        vals=d['world_controls'][0];n=len(f[0])
        if len(vals)!=n+12:raise ValueError('physical support schema')
        for (c,e,b,q),w in zip(zip(*f),vals[:n]):rows.append(row(2 if q else 1,c,e,b,w,1.13))
        for j,c in enumerate(d['pins'][0]):
            for i,b in enumerate(np.eye(3)):
                rows.append(row(0,c,[0]*3,b,vals[n+3*j+i],1.40))
        for w,(j,k) in zip(vals[-6:],((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))):
            M[j][k]=M[k][j]=exact(w)
        o=list(map(exact,d['affine_centers'][0]))
    Path('extra-ambient-stage.txt').write_text('\n'.join([str(len(rows)),*rows,' '.join(base.dyadic(x) for x in o),
                         ' '.join(base.dyadic(x) for row in M for x in row)])+'\n')


def save_reusable_oracle():
    import hashlib,re
    src=Path("initial-diameter-net.cpp")
    word=src.read_text()
    names=sorted(set(re.findall(r'"([^"/\n]+\.(?:txt|bin))"',word)))
    physical={Path(n) for n in names if Path(n).is_file()}
    physical.update(Path(".").glob("*.bin"))
    physical.update(Path(".").glob("*.txt"))
    inputs=[src]+sorted(physical)
    manifest={x.name:dict(bytes=x.stat().st_size,sha256=hashlib.sha256(x.read_bytes()).hexdigest()) for x in inputs}
    manifest_path=Path("initial-focal-input-manifest.json")
    manifest_path.write_text(json.dumps(manifest,indent=2))
    with tarfile.open("actual-initial-focal-oracle-and-verified-world-inputs.tgz","w:gz") as pack:
        for x in [*inputs,manifest_path]:pack.add(x,arcname=x.name)


def main():
    ctx.prec=144;os.environ.update(TRUE_STATE='0',TRUE_PART='0')
    read=base.read
    model=read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
    raw=read('released-endpoint-parabolic-shape-controls.npz')
    saved=read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')
    first=read('joint-released-marker-torus-world-and-positive-metric-step.npz')
    second=read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
    third=read('world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz')
    from r940_select_the_genuine_physical_torus_after_the_original_49_phase_job_without_substituting_any_unreturned_coefficients import select_checkpoint
    saved_fourth=select_checkpoint()
    fourth={} if saved_fourth is None else saved_fourth
    chain.ep.prepare(include_marks=False,all_rows=True);chain.add_fields(saved,0)
    with tarfile.open(next(Path('original-directed-scales').rglob('terminal-gradient-oracle.tgz'))) as archive:
        Path('all-terminal-scale-factors.txt').write_bytes(archive.extractfile('all-terminal-scale-factors.txt').read())
    marked.run(fourth)
    marks.prepare_groups(0,model,raw,first,second,third);write_fourth(fourth);compile_kernel()
    save_reusable_oracle()
    subprocess.run(['./whole-net'],check=True)
    cells,leaves,unresolved,depth,cfail,ncalls,tested,lo,hi,den=map(int,Path('actual-integer-intrinsic-net-bounds.txt').read_text().split())
    d0=F(isqrt(lo),den);d1=F(isqrt(hi)+1,den)
    stations=np.fromfile('directed-initial-position-normal-and-material-grid.bin',dtype='<i8').reshape(-1,17)
    focal=np.fromfile("directed-initial-focal-bounds.bin",dtype="<i4").reshape(-1,2)
    unit=2**20
    if len(stations)!=leaves or len(focal)!=leaves:raise ValueError("unrecorded cover station or curvature bound")
    if np.min(focal[:,0])<unit//2 or np.any(focal[:,1]<=focal[:,0]):raise ArithmeticError("inconsistent actual focal enclosures")
    speeds=list(map(int,Path('whole-grid-parameter-speeds.txt').read_text().split()))
    np.savez_compressed('directed-initial-position-normal-and-material-grid.npz',integer_stations=stations,
                        coordinate_denominator=den,derivative_upper_millionths=np.array(speeds),
                        focal_bounds=focal,focal_radius_unit=unit,
                        unresolved=unresolved,curvature_upper=2,net_radius=np.array([3,125]))
    # At either true diameter foot the ambient chord direction is normal.
    # A global bound 2 on the principal curvatures thus costs at most
    # (2/2) * ell^2 on each of the two tangent geodesics to a net station.
    dmax=d1+2*F(3,125)**2
    fourth_L=F(0)
    if 'world_controls' in fourth:
        allw=fourth['world_controls'];q=marks.jets.stage(fourth,'field_',allw[:,:-6],2)
        c=list(map(marks.jets.exact,allw[0,-6:]))
        A=max(abs(c[0])+abs(c[3])+abs(c[4]),abs(c[1])+abs(c[3])+abs(c[5]),abs(c[2])+abs(c[4])+abs(c[5]))
        fourth_L=q[0][0]+A
    out=dict(stage=3+int('world_controls' in fourth),visited=cells,complete=not unresolved,
             embedded_initial_certified=bool(fourth_L<1),initial_fourth_world_derivative_upper=str(fourth_L),
             leaves=leaves,unresolved=unresolved,maxdepth=depth,intermediate_point_retries=cfail,
             compared_spatial_tree_nodes=ncalls,tested_point_pairs=tested,net_diameter=[str(d0),str(d1)],
             global_curvature_upper=2 if not unresolved else None,cover_radius='3/125',
             diameter_upper=str(dmax) if not unresolved else None,passes_9_54=not unresolved and dmax<F(477,50))
    lower=F(int(focal[:,0].min()),unit);upper=None
    hit=int(focal[:,1].min())
    if hit<=8*unit:upper=F(hit,unit)
    desired=max(F(477,500),dmax/10) if not unresolved else F(477,500)
    id_up=int(focal[:,1].argmin())
    need=-(-(desired.numerator*unit)//desired.denominator)
    out["direct_focal_bounds"]=dict(entire_initial_lower=str(lower) if not unresolved else None,
        true_station_upper=None if upper is None else str(upper),upper_station=id_up,
        upper_raw_patch=stations[id_up,:5].tolist(),desired_radius=str(desired),
        target_uncertain_cells=int(np.sum(focal[:,0]<need)),
        strictly_below_required_from_true_initial_chord=bool(upper is not None and upper<d0/10),
        initial_diameter_lower=str(d0))
    if not unresolved:out['centered_marks_on_same_D0']=marked.run(fourth,dmax)['both_proved']
    Path('entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
