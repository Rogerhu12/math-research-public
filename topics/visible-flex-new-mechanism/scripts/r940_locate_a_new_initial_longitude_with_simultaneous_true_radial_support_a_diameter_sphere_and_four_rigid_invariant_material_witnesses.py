"""Move the initial time only after jointly pricing the real equator's star kernel and the diameter sphere."""
import json,sys,time
from functools import lru_cache
from pathlib import Path
from fractions import Fraction as F
from flint import ctx,arb
import numpy as np
from scipy.optimize import minimize_scalar,linprog
import r940_enclose_the_whole_rolling_roof_opening_and_the_strong_convex_support_condition_on_every_physical_shoulder_and_phase as old
import r940_roll_the_complete_inner_parallel_of_the_shortened_longitude_against_a_convex_dome_and_measure_its_two_sided_normal_caps_and_marked_path as reg
g=old.g;Q=old.Q;I=old.I
def boxes(lam,center,roof,N=660):
    old.ctx.prec=144;h=Q(lam)*g.P;c=(1-g.sq(h)).sqrt();a=b=lam;A1,B,d,z,parts,turns,eta=g.pose(a,b)
    mn=None;radius=None;bad=[];nt=0
    def check(X,Z,tx,tz,name):
        nonlocal mn,nt,radius
        v=tz*X-tx*(Z-Q(center));nt+=1
        rad=(g.sq(X-Q(old.r)*tz)+g.sq(Z+Q(old.r)*tx-Q(roof))+Q(F(23,50)**2)).sqrt().upper()
        if radius is None or radius<rad:radius=rad
        if mn is None or v.lower()<mn:mn=v.lower()
        if not v>0:bad.append((name,str(v)))
    for sg,lim in ((-1,g.END),(1,g.CUT)):
        mesh=sorted(set(F(n,N)*lim for n in range(N+1))|{g.E,g.E+F(1,50)})
        for j,(lo,hi) in enumerate(zip(mesh,mesh[1:])):
            x,zz,p=old.coords(lo,hi,sg,a,b);p=Q(lam)*p;u=(1-g.sq(p)).sqrt()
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
            check(X,Z,tx,tz,'straight'+str(j));X+=dist*tx;Z+=dist*tz;check(X,Z,tx,tz,'straight-end'+str(j))
    return dict(N=N,lam=str(lam),center=str(center),roof_center=str(roof),sphere_radius_upper=str(radius),sphere_float=float(radius),lowest=str(mn),strict_lower=float(mn.lower()),bad_count=len(bad),examples=bad[:3],cells=nt)
def old_obstruction():
    # Native mark x=-E and the first return straight. At a star center both supports must be positive.
    l=F(1);h=g.P;c=(1-g.sq(h)).sqrt();A,B,d,z,parts,turns,eta=g.pose(l,l)
    x,zz=g.coords(g.E,l,l);X=-c*x+h*zz-eta;Z=h*x+c*zz
    tx=c*c-h*h;tz=-2*h*c;f=X*tz-Z*tx;nz=-tx
    le,dx,dz=turns[0];X=d+dx;Z=z+dz;theta=parts[0][1];tx=theta.cos();tz=theta.sin();p=X*tz-Z*tx;mz=-tx
    assert nz>0 and mz<0
    # f/nz is a strict upper limit on center height, and p/mz a strict lower limit.
    return dict(upper_center=str(f/nz),lower_center=str(p/mz),gap=str((p/mz-f/nz).lower()),infeasible=bool(p/mz>f/nz))
@lru_cache(None)
def scan(t):
    body=reg.g.Body(t);l=np.unique(np.r_[np.linspace(0,reg.g.PERIOD,2200,endpoint=False),reg.g.LH+np.array(body.end_r),reg.g.PERIOD-np.array(body.end_r),reg.g.END-reg.g.E])
    X,T,U,k,Q0=reg.profile(body,l);N=-U
    A=np.column_stack((N[:,2],np.ones(len(N))));h=(N*X).sum(axis=1)
    fit=linprog([0.,-1.],A_ub=A,b_ub=h,bounds=[(None,None),(None,None)],method='highs');assert fit.success
    x,z=Q0[:,0],Q0[:,2];q=minimize_scalar(lambda v:np.max(x*x+(z-v)**2+.46**2),bounds=(min(z),max(z)),method='bounded',options={'xatol':1e-11})
    return dict(lam=t,star=float(fit.x[1]),star_center=float(fit.x[0]),sphere=float(np.sqrt(q.fun)),roof_center=float(q.x))
def main(out):
    ctx.prec=144;clock=time.perf_counter();a=F(7,8);b=F(1);rounds=[]
    # Locate a small strictly positive support margin, retaining an overlap with the new sphere.
    # Targets are ordered from readily certifiable to small. Each candidate is priced jointly before interval work.
    approved=None;checks=[]
    for target in [.04,.018,.008,.0035,.0015]:
        left,right=a,b
        for i in range(15):
            mid=(left+right)/2;q=scan(float(mid))
            if q['star']>=target:left=mid
            else:right=mid
        cand=left;q=scan(float(cand));rounds.append([str(cand),target,q])
        if q['sphere']>=3.991 or q['star']<=0:continue
        cz=F(round(q['star_center']*100000),100000);rz=F(round(q['roof_center']*100000),100000)
        for N in (520,1180,2800):
            rec=boxes(cand,cz,rz,N);checks.append(rec)
            if rec['bad_count']==0 and arb(rec['sphere_radius_upper'])<Q(F(3991,1000)):
                S=F(3991,1000);P0,_=g.marks(cand);P1,chord=g.marks(F(1,50))
                amp=sum(g.sq(x-y) for x,y in zip(P0,P1)).sqrt().lower();D=2*(S+old.r)
                if Q(S-abs(cz-rz))>Q(old.r) and amp>Q(3*D/10):
                    approved=dict(lam=str(cand),star_center=str(cz),roof_center=str(rz),R=str(S),shell_D=str(D),macro_lower=str(amp),last_chord_lower=str(chord.lower()),root_support=str(min(arb(rec['lowest']).lower(),Q(old.r).lower(),Q(S-abs(cz-rz)).lower())),sphere_capacity_margin=str((Q(S)-arb(rec['sphere_radius_upper'])).lower()))
                break
        if approved:break
    oldstar=old_obstruction()
    rec=dict(old_initial_two_true_rays=oldstar,finite_comparisons=rounds,directed=checks,approved=approved,unique_finite_phase_inputs=scan.cache_info().currsize,scientific_seconds=time.perf_counter()-clock)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('REINITIALIZED_ROLLING_STAR',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
