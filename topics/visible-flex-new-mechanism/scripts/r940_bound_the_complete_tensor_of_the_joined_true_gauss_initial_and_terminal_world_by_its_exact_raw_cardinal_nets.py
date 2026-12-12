"""Certify the continuum ratio to the actual physical initial tensor on the joined torus."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import numpy as np
import joined_cap_and_cartesian_world as joint
from joined_parameter_identity import RUN,HASH

OUT='complete_relative_metric_intervals_over_the_whole_joined_gauss_and_cartesian_world.json'


def prefix():
    src=Path('original_registered_tensor.cpp').read_text()
    card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    def part(text,start,end):
        if text.count(start)!=1 or text.count(end)!=1:raise ValueError('unrecognized pinned common interval source')
        return text[text.index(start):text.index(end)]
    out=src[:src.index('V3 eval_cell(')]
    out+=part(card,'struct PowerNet {','V3 eval_cell(')
    out+=part(src,'I ip(const V3&','struct BadDirection{')
    out+=part(src,'void read_values(','void prepare_slopes(')
    Path('joined_cardinal_prefix.hpp').write_text(out)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    data,rec,a0,end,axes,cut,res,oldlaws,Y,early,late=joint.restore(p)
    d=json.loads((p/joint.OUT).read_text())
    if not d['finished'] or d['early_zip']!=joint.EARLY_ZIP or d['late_zip']!=joint.LATE_ZIP or d['late_choice']!=12:raise ValueError('wrong joined physical movie')
    with np.load(p/joint.PAR,allow_pickle=False) as z:
        i=int(z['chosen']);i=1 if i<0 else i
        if int(z['physical_late_choice'])!=12 or not np.array_equal(z['old_cubic'],a0):raise ValueError('different attained normal field')
        a=z['normal_laws'][i].copy();unit=int(z['unit'])
    if not all(10*n>3*w for _,n,w in d['signed'][i]):raise ArithmeticError('both directional motion bounds required')
    K,tk,den,ep,R,cap,guards,cells,nodes,scale,_=data
    if not np.array_equal(K[0],Y[0]) or den<=0 or den&(den-1) or int(np.max(abs(Y)))>=2**53:raise ArithmeticError('inexact raw spline')
    rho=F(2*sum(abs(int(x)) for x in a0),joint.early.UNIT)+F(sum(abs(int(x)) for x in a),unit)
    # These denominators are powers of two. The bounds on the old supported collar come from the actual focal proof.
    if F(float(rho))!=rho or not 0<rho<F(1,8):raise ArithmeticError('unexpected radius tensor budget')
    tol=next(e for e in (F(13,16),F(27,32),F(7,8),F(15,16)) if 1+e>F(179,100)/(1-rho)**2)
    if scale[0]!=joint.old.UNIT:raise ArithmeticError('initial raw world already rescaled')
    bounds=[]
    for k in range(len(tk)-1):
        leaf=[(lo,hi,min(int(scale[z]),int(scale[z+1])),max(int(scale[z]),int(scale[z+1]))) for z,(j,lo,hi,_) in enumerate(cells) if j==k]
        if not leaf or leaf[0][0]!=0 or leaf[-1][1]!=1 or any(x[1]!=y[0] for x,y in zip(leaf,leaf[1:])):raise ArithmeticError('physical scale cells do not cover the raw knot interval')
        sl=F(min(x[2] for x in leaf),joint.old.UNIT);sh=F(max(x[3] for x in leaf),joint.old.UNIT)
        rt=rho if k==0 else F(0)
        if k and float(tk[k])<end:raise ArithmeticError('unaccounted support collar')
        if F(float(sl))!=sl or F(float(sh))!=sh:raise ArithmeticError('inexact scale bounds')
        bounds.append((float(sl),float(sh),float(rt)))
    nx,ny=Y.shape[1:3]
    Path('joined-cover.meta').write_text(f'{len(tk)} {nx} {ny} {float(tol)} {float(rho)}\n'+''.join(f'{sl} {sh} {rt}\n' for sl,sh,rt in bounds))
    binary=Path('joined-cover.f64')
    with binary.open('wb') as fp:
        for a in Y:(a.astype('<f8')/den).tofile(fp)
    report=dict(finished=False,source=RUN,zip=HASH,choice=i,physical_late_choice=12,total_radius_norm=[rho.numerator,rho.denominator],
                tolerance=[tol.numerator,tol.denominator],reference='induced tensor of the actual physical initial surface with both selected Gauss fields',
                directed_signs=d['signed'][i],unmarked=d['image'],radius=d['radius'],diameter=d['diameter'],shape=[len(tk),nx,ny])
    def save():(o/OUT).write_text(json.dumps(report))
    save();prefix()
    try:
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','joined_metric.cpp','-o','joined_metric'],check=True)
        stop=int(os.environ['BOUR_SCIENCE_START'])+285*60
        subprocess.run(['./joined_metric',str(stop)],check=True)
    finally:binary.unlink(missing_ok=True)
    a=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    if a.shape!=(nx*ny,5) or len(set((int(x),int(y)) for x,y in a[:,:2]))!=nx*ny:raise ArithmeticError('missing spatial tiles')
    if np.any(a[:,0]<0) or np.any(a[:,0]>=nx) or np.any(a[:,1]<0) or np.any(a[:,1]>=ny):raise ArithmeticError('invalid tile addr')
    counts=a[:,2:].sum(axis=0);report.update(finished=True,visits=int(counts[0]),leaves=int(counts[1]),left=int(counts[2]),complete=counts[2].item()==0)
    save();print('attained whole material metric proof',i,float(tol),float(rho),report['shape'],counts.tolist(),flush=True)


if __name__=='__main__':main()
