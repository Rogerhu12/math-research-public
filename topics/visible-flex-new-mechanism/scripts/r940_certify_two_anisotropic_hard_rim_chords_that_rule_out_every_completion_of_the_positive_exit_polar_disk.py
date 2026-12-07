"""Integer inequalities on two true hard points, both complete orientations and zero new ODE steps."""
from pathlib import Path
import json
import numpy as np
from math import isqrt

def norm2(a):return sum(x*x for x in a)
def node(t,ip,rows):
    i,=np.flatnonzero(t==ip)
    a=rows[i,-1].tolist()
    assert a[0]==35680
    return a[1:4],a[4:7],a[10],a[11]
def main():
    out=Path('out');out.mkdir(exist_ok=True)
    d=np.load(next(Path('retained').rglob('enclosed-disk-00.npz')));m=int(d['scale']);assert m==10**8
    ix=d['theta_index'];table=d['int_X_N_T_error']
    assert int(d['Pden'])==16000 and int(d['NPHI'])==256
    X,N,ex,en=node(ix,128,table);U,V,eu,ev=node(ix,256,table)
    # theta=pi/4 and pi/2. Half turn about z gives their true other ends.
    # Every raw norm error supplied by this table is Euclidean, so is also valid after projection.
    d2=norm2(X[:2]);th=7*m//5+ex
    h2=norm2(U[:2]);hu=8*m//25-eu
    margins=dict(diagonal_rho_exceeds_1p4=d2-th*th,high_rho_below_p32=hu*hu-h2)
    for sg in (-1,1):
        z=[25*X[j]+sg*7*N[j] for j in (0,1)] # 25*(F_h +/- .28 N_h)
        b=25*133*m//100+25*ex+7*en
        margins['both_inside_orientations_'+str(sg)]=norm2(z)-b*b
    if not hu>0 or min(margins.values())<=0:raise ArithmeticError(margins)
    report=dict(diagonal_point=X,diagonal_N=N,point_error=ex,normal_error=en,axis_point=U,axis_N=V,
                axis_position_error=eu,scale=m,strict_integer_margins=margins,
                lower_initial_diameter_1=2.80,bootstrapped_lower_initial_diameter=3.22,
                available_radius=.32,initial_mark_chord_upper=.64,terminal_mark_chord_lower=2.80)
    (out/'two-original-hard-labels-integer-contradiction.json').write_text(json.dumps(report,indent=2))
    print('TWO_HARD_LABELS_EXCLUDE_ALL_REACH_COMPLETIONS',json.dumps(report),flush=True)
if __name__=='__main__':main()
