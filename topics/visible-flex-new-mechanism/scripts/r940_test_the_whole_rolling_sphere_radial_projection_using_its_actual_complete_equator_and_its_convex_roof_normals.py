"""Use retained true equatorial positions and normals to test one global star center and certify the initial longitude."""
import json,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
import r940_enclose_the_whole_rolling_roof_opening_and_the_strong_convex_support_condition_on_every_physical_shoulder_and_phase as old
g=old.g;Q=old.Q;I=old.I
def fit(rows):
    A=np.concatenate(rows);z=linprog([0.,-1.],A_ub=np.column_stack((A[:,1],np.ones(len(A)))),b_ub=A[:,0],bounds=[(None,None),(None,None)],method='highs')
    assert z.success;v=A[:,0]-z.x[0]*A[:,1];act=np.flatnonzero(abs(z.ineqlin.marginals)>1e-10)
    return dict(center=float(z.x[0]),margin=float(min(v)),active=A[act].tolist(),weights=(-z.ineqlin.marginals[act]).tolist())
def boxes(center,N=144):
    old.ctx.prec=144;h=g.P;c=(1-g.sq(h)).sqrt();a,b=F(1),F(1);A1,B,d,z,parts,turns,eta=g.pose(a,b)
    mn=None;bad=[];nt=0
    def check(X,Z,tx,tz,name):
        nonlocal mn,nt
        v=tz*X-tx*(Z-Q(center));nt+=1
        if mn is None or v.lower()<mn:mn=v.lower()
        if not v>0:bad.append((name,str(v)))
    for sg,lim in ((-1,g.END),(1,g.CUT)):
        mesh=sorted(set(F(n,N)*lim for n in range(N+1))|{g.E,g.E+F(1,50)})
        for j,(lo,hi) in enumerate(zip(mesh,mesh[1:])):
            x,zz,p=old.coords(lo,hi,sg,a,b);u=(1-g.sq(p)).sqrt()
            check(c*x+h*zz-eta,-h*x+c*zz,c*u+h*p,-h*u+c*p,'native'+str(sg))
    xx,zz=g.coords(g.CUT,a,b);check(I(-g.L/2,0),-h*xx+c*zz,Q(1),Q(0),'straight bridge')
    X=d;Z=z
    for j,((sa,sb),(le,dx,dz)) in enumerate(zip(parts,turns)):
        sign=(-1,1,-1)[j];startX=X;startZ=Z
        for a0,b0,count,kind in [(F(0),g.e,5,'a'),(g.e,1-g.e,N,'c'),(1-g.e,F(1),5,'b')]:
            Cx=X;Cz=Z;th0=sa+(sb-sa)*g.S(a0)
            for n in range(count):
                v0=a0+(b0-a0)*F(n,count);v1=a0+(b0-a0)*F(n+1,count)
                th=sa+(sb-sa)*g.hull(g.S(v0),g.S(v1));tx=th.cos();tz=th.sin()
                if kind=='c':
                    xx=Cx+sign*Q(g.R)*(tz-th0.sin());zz=Cz+sign*Q(g.R)*(th0.cos()-tx)
                else:
                    seg=le*Q(v1-v0);xx=X+seg*I(0,1)*tx;zz=Z+seg*I(0,1)*tz;X+=seg*tx;Z+=seg*tz
                check(xx,zz,tx,tz,'turn'+str(j)+kind)
            if kind=='c':
                th=sa+(sb-sa)*g.S(b0);X=Cx+sign*Q(g.R)*(th.sin()-th0.sin());Z=Cz+sign*Q(g.R)*(th0.cos()-th.cos())
        X=startX+dx;Z=startZ+dz
        if j<2:
            dist=(A1,B)[j];tx=sb.cos();tz=sb.sin()
            # Linear motion along current tangent leaves its normal support unchanged.
            check(X,Z,tx,tz,'straight'+str(j));X+=dist*tx;Z+=dist*tz
    return dict(center=str(center),lowest=str(mn),strict_lower=float(mn.lower()),bad_count=len(bad),examples=bad[:3],cells=nt)
def main(src,out):
    start=time.perf_counter();data=[];fits=[]
    for i in range(9):
        z=np.load(src/f'whole-rolling-cap-and-hard-collar-{i}.npz');mask=(z['patch']==0)&(z['X'][:,1]==0)
        X=z['X'][mask];N=-z['N'][mask];assert len(X)>120
        a=np.column_stack(((X*N).sum(axis=1),N[:,2],X[:,0],X[:,2],N[:,0]))
        data.append(a);fits.append(fit([a]))
    allf=fit(data);ch=F(round(fits[0]['center']*1000),1000)
    in0=boxes(ch);sphere=F(3987,1000)-abs(ch-F(29563,10000))
    # If O lies inside the roof and every supporting roof plane is more than r away,
    # a negative cylinder-center support a>−r increases initially along the cone arc.
    # Positive endpoints are handled by spherical interpolation over its angle < pi.
    lower=min(in0['strict_lower'],float(F(499,500)),float(sphere));solid=bool(in0['bad_count']==0 and sphere>F(499,500))
    rec=dict(initial=in0,initial_roof_support=str(sphere),entire_initial_closed_skin_has_strict_support=solid,initial_complete_lower_if_certified=lower if solid else None,phasewise=fits,common_nine_equators=allf,scientific_seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('COMPLETE_STAR_KERNEL',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
