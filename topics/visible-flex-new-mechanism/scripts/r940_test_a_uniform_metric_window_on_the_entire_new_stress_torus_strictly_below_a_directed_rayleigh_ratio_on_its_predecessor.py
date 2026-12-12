"""Compare the fully certified harmonic-stress movie to its actual, unchanged initial support metric on the whole continuum."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import numpy as np
import sharper_supported_initial_cover as proof
import attained_joint_world_stresses as stress

RUN=48954085959
HASH='89c97752abf29b8372168dff08fb67629b1c9471446067e522c675a4eef6c72c'
OUT='universal_fixed_initial_metric_after_the_harmonic_and_rolling_radius_world_stress_step.json'

def main(residual_job=None):
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);joint=proof.joint
    datum,rec,a0,end,axes,cut,res,laws,old,early,late=joint.restore(p)
    K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=datum
    d=json.loads((p/stress.OUT).read_text());ob=json.loads((p/proof.OUT).read_text())
    if not d['finished'] or d['selected']!=14 or d['initial_choice']!=6 or not d['trial'][14]['tube']['complete'] or not ob['finished'] or ob['choice']!=6:raise ValueError('missing true parent, comparison witness or tube')
    with np.load(p/stress.PAR,allow_pickle=False) as z:
        new=z['net'].copy();aa=z['initial_cap_coefficients'].copy()
        if int(z['parent'])!=stress.RUN or str(z['zip'])!=stress.HASH or int(z['choice'])!=14 or int(z['denominator'])!=den or not np.array_equal(z['knots'],tk) or not np.array_equal(z['scale_knots'],nodes) or not np.array_equal(z['scales'],scales) or not np.array_equal(z['initial_cubic'],a0):raise ValueError('altered stress net')
    with np.load(p/joint.PAR,allow_pickle=False) as z:
        if int(z['chosen'])!=6 or not np.array_equal(aa,z['normal_laws'][6]):raise ArithmeticError('different frozen initial tensor')
        unit=int(z['unit'])
    if not np.array_equal(new[0],old[0]) or den&(den-1) or np.max(abs(new))>=2**53:raise ArithmeticError('lost the original supported initial world')
    eps=F(49,64);oldlower=max(a[2] for a in ob['directed_terminal_rayleigh'] if int(a[1])==1)
    # The saved decimal is the binary64 outward lower endpoint written with 17 significant digits.
    if F(float(oldlower))-1<=eps:raise ArithmeticError('chosen global comparison would not resolve the prior point')
    rho=F(2*sum(abs(int(x)) for x in a0),joint.early.UNIT)+F(sum(abs(int(x)) for x in aa),unit)
    if F(float(rho))!=rho:raise ArithmeticError('nondyadic support norm')
    r=cap/10;terms=[]
    for i,x in enumerate(a0):
        if x:terms.append([*joint.early.axes[i][:3],int(x),joint.early.UNIT,-1])
    for e,c,x in zip(axes,cut,aa):
        if x:terms.append([*map(int,e),int(x),unit,int(c)])
    Path('actual-initial-support.meta').write_text(f'{r.numerator} {r.denominator} {len(terms)}\n'+''.join(' '.join(map(str,row))+'\n' for row in terms))
    bounds=[]
    for k in range(len(tk)-1):
        s=[(lo,hi,min(int(scales[z]),int(scales[z+1])),max(int(scales[z]),int(scales[z+1]))) for z,(j,lo,hi,_) in enumerate(cells) if j==k]
        if s[0][0]!=0 or s[-1][1]!=1 or any(x[1]!=y[0] for x,y in zip(s,s[1:])):raise ValueError('physical clock not covered')
        bounds.append((min(v[2] for v in s)/joint.old.UNIT,max(v[3] for v in s)/joint.old.UNIT,float(rho) if k==0 else 0.))
    nx,ny=new.shape[1:3]
    Path('joined-cover.meta').write_text(f'{len(tk)} {nx} {ny} {float(eps)} {float(rho)}\n'+''.join(f'{a} {b} {v}\n' for a,b,v in bounds))
    q=np.asarray(d['actual']['14']['worst'])[:,1:];lines=[]
    for x,y in q:
        i,x0,x1=proof.relative_coord(x,nx);j,y0,y1=proof.relative_coord(y,ny);lines.append(f'{i} {j} {x0} {x1} {y0} {y1}\n')
    Path('terminal-comparison.txt').write_text(f'{len(lines)} {int(scales[-1])/joint.old.UNIT}\n'+''.join(lines))
    binary=Path('joined-cover.f64');older=Path('earlier-terminal.f64')
    with binary.open('wb') as fp:
        for x in new:(x.astype('<f8')/den).tofile(fp)
    (old[-1].astype('<f8')/den).tofile(older)
    ret=dict(finished=False,source=RUN,zip=HASH,body=14,tolerance=[49,64],initial_cap=6,old_directed_lower=oldlower)
    def save():(o/OUT).write_text(json.dumps(ret))
    if residual_job is None:save()
    if residual_job is not None:
        try:return residual_job(ret,o)
        finally:binary.unlink(missing_ok=True);older.unlink(missing_ok=True)
    try:
        proof.compile_source()
        subprocess.run(['./exact_joined_metric',str(int(os.environ['BOUR_SCIENCE_START'])+300*60)],check=True)
    finally:binary.unlink(missing_ok=True);older.unlink(missing_ok=True)
    a=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    v=np.loadtxt(o/'actual-terminal-rayleigh-intervals.txt',ndmin=2)
    if len(a)!=nx*ny or set(map(tuple,a[:,:2]))!={(i,j) for i in range(nx) for j in range(ny)} or (a[:,2:]<0).any() or len(v)!=2*len(q):raise ArithmeticError('incomplete returned spatial ledger')
    visits,leaves,left=map(int,a[:,2:].sum(axis=0));ret.update(finished=True,complete=left==0,visits=visits,leaves=leaves,left=left,terminal=v.tolist(),rigorous_sup_decrease=left==0)
    save();print('full fixed initial tensor of the new physical stress movie',eps,visits,leaves,left,oldlower,flush=True)

if __name__=='__main__':main()
