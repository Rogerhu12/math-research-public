"""Freeze the finite angular parameter polynomial and prove a positive radial speed for the entire smooth band."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import numpy as np


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def up(x):return math.nextafter(float(x),math.inf)
def low(x):return math.nextafter(float(x),-math.inf)
def sqrt_up(x):
    y=up(math.sqrt(float(x)))
    while Q(y)**2<x:y=up(y)
    return Q(y)
def sqrt_down(x):
    y=low(math.sqrt(float(x)))
    while Q(y)**2>x:y=low(y)
    return Q(y)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--seed',type=Path,help='Optionally derive the defining polynomial from the sampled position return. Otherwise verify the supplied exact polynomial.')
    for n in ('registered','positions','physical','tensor','shoulder-summary','params','out'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args()
    reg=read(a.registered);pos=read(a.positions);sh=read(a.shoulder_summary);phys=read(a.physical)
    assert pos['registration']==sha(a.registered)
    assert reg['tensor']==pos['tensor']==sh['tensor']==sha(a.tensor)
    assert sha(a.physical)==sh['certificates']['physical'] and reg['metric']==sh['metric']
    if a.seed:
        rec=read(a.seed.with_suffix('.json'));assert rec['arrays']==sha(a.seed)
        assert rec['registration']==sha(a.registered) and rec['tensor']==sh['tensor']
        with np.load(a.seed) as z:
            T=z['parameters'];N=len(T);angles=z['theta'];assert angles[0]==0 and N%4==0
            assert z['field'].item()==reg['field'] and z['cap'].item()==reg['cap']
        q=np.fft.rfft(T,axis=0)/N;rows=[]
        for k in range(0,len(q),2):
            c=(1 if k==0 or 2*k==N else 2)*q[k]
            rows.append([k,float(c[0].real).hex(),float(c[1].real).hex(),float(-c[2].imag if k else 0.).hex()])
        physical_inputs=dict(field=reg['field'],cap=reg['cap'],metric=reg['metric'],tensor=reg['tensor'],
                             seed=sha(a.seed),spans=rec['spans'],model='even cosines for the two meridian controls and even sines for the azimuthal control')
        a.params.parent.mkdir(parents=True,exist_ok=True)
        a.params.write_text(json.dumps(dict(**physical_inputs,coefficients_hex=rows),indent=2,allow_nan=False)+'\n')
    else:
        physical_inputs=read(a.params);rows=physical_inputs.pop('coefficients_hex')
        assert all(physical_inputs[k]==reg[k] for k in ('field','cap','metric','tensor'))
        assert physical_inputs['spans']==240
    assert [row[0] for row in rows]==list(range(0,65,2))
    ps=[sum(abs(Q(float.fromhex(row[k]))) for row in rows) for k in (1,2,3)]
    with np.load(a.tensor) as z:
        k=z['knots'];w=Q(k[-1])-Q(k[-physical_inputs['spans']-1]);L=Q(k[-1]);rs=abs(Q(z['radius_jets'][1,0,-1]))
        assert z['radius_jets'][2,0,-1]==0 and Q(k[-physical_inputs['spans']-1])>Q(z['lift_width'].item())
        D=sum(abs(Q(x)) for x in z['jets'][2,:,-1]);warp=abs(Q(z['chart_warp'].item()))
    eps=Q(sh['physical_metric_upper']);hp0,hp1=map(Q,phys['profile']['coordinate_derivative_interval'])
    b=sqrt_down((1-eps)*hp0**2);radius=Q(sh['physical_radius_upper'])
    # u_s=-e'(s)sin(2 theta)/2 and |e'|<=4/L * 15/8 * |warp|.
    M=sqrt_up((1+eps)*(hp1**2+(radius*warp*Q(15,4)/L)**2))
    dV=rs*Q(reg['full_cartesian_sup_upper']['r']);dA=rs**2*Q(reg['full_cartesian_sup_upper']['rr'])
    am=b-dV;assert am>0
    gap=2*dV/am;den=2-gap**2/2
    qend=gap/den
    # Normalized velocity u'=P_u D/|T|. Bound |P_v-P_u| by 2 |u-v|.
    unit_der_diff=dA/am+D*(dV/(am*b)+2*gap/am)
    dnumer=(D/b)*gap+unit_der_diff;qd=(1+qend)*dnumer/den
    le=dV/b;ld=(1+le)*(dA/am+D*dV/(am*b))
    change=le+Q(4,27)*w*ld;assert change<1
    qmax=qend+Q(4,27)*w*qd+sum(ps)/16
    dvmax=M*(change+2*(1+change)*qmax)
    pad=Q(pos['cartesian_position_sup_upper'])+w*dvmax
    speed=(1-change)*b-Q(15,8)*pad/w;assert speed>0
    result=dict(**physical_inputs,parameters_sha256=sha(a.params),registration=sha(a.registered),position=sha(a.positions),
        physical=sha(a.physical),summary=sha(a.shoulder_summary),source=sha(Path(__file__)),material_width=str(w),
        coefficient_l1_upper=list(map(up,ps)),shoulder_speed_bounds=[low(b),up(M)],terminal_rotation_denominator_lower=low(den),
        terminal_half_angle_upper=up(qend),terminal_half_angle_derivative_upper=up(qd),relative_speed_factor_change_upper=up(change),
        full_half_angle_upper=up(qmax),actual_position_padding_upper=up(pad),entire_corrected_radial_speed_lower=low(speed),
        scope='For all material angles and all radial coordinates of the concrete C2 band with the exact cap endpoint and exact quintic position correction. Positive radial speed alone does not give area, the transverse metric, curvature or global embedding.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
