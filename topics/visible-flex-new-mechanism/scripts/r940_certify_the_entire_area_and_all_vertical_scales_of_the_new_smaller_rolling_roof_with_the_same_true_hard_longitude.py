"""Certify a new complete initial crown with S=3.920 and its entire vertical-scale area budget.

The previous S=3.991 initial metric is not reused. The meridian, hard collar,
rolling radius, center and relative smoothing radius remain fixed.
"""
import json,sys,time
from pathlib import Path
from fractions import Fraction as F
from flint import arb,ctx
import r940_enclose_the_whole_rolling_roof_opening_and_the_strong_convex_support_condition_on_every_physical_shoulder_and_phase as old
g=old.g;Q=old.Q;I=old.I;r=old.r;R=Q(F(98,25));zc=Q(F(7803,2500));lam=F(261125,262144)
L=2*(g.CUT+g.END+g.L/2+g.H);belt=F(23,50)
def slope(t):
    if t<=0:return F(1)
    if t>=1:return F(0)
    v=2*t if t<=F(1,2) else 2*t-1
    p=v*v*(3-2*v)
    return 1-F(3,2)*p if t<=F(1,2) else -(1-p)/2
def spatial(N):
    h=Q(lam)*g.P;c=(1-g.sq(h)).sqrt();A1,B,d,z,parts,turns,eta=g.pose(lam,lam)
    cells=[]
    def add(X,Z,tx,tz,k,ds):
        qx=X-Q(r)*tz;qz=Z+Q(r)*tx-zc;rad2=g.sq(qx)+g.sq(qz);b=(g.sq(R)-rad2).sqrt()
        assert b>0
        # The unscaled sphere agrees with the entire initial roof.
        gt=-(qx*tx+qz*tz)/b;gu=(qx*tz-qz*tx)/b;ht=-(1+g.sq(gt))/b;A=1-Q(r)*k
        if not A>0:raise ArithmeticError(('inward tangent',str(A)))
        cells.append((b,gt,gu,ht,A,k,qx*tz-qz*tx,ds))
    for sg,lim in ((-1,g.END),(1,g.CUT)):
        mesh=sorted(set(F(n,N)*lim for n in range(N+1))|{g.E,g.E+F(1,100),g.E+F(1,50)})
        for lo,hi in zip(mesh,mesh[1:]):
            x,zz,p=old.coords(lo,hi,sg,lam,lam);v=Q(lam)*p;u=(1-g.sq(v)).sqrt()
            t0=(lo-g.E)/F(1,50);t1=(hi-g.E)/F(1,50);vals=[slope(t) for t in (t0,t1)];chi=I(min(vals),max(vals))
            # True unit-speed curvature of the new initial unrotated planar graph.
            add(c*x+h*zz-eta,-h*x+c*zz,c*u+h*v,-h*u+c*v,Q(lam)*Q(.99)*chi*(1-g.sq(p))/u,Q(hi-lo))
    xx,zz=g.coords(g.CUT,lam,lam);zb=-h*xx+c*zz
    for n in range(N//3):
        q=F(n,N//3);p=F(n+1,N//3);add(I(-g.L*(1-q)/2,-g.L*(1-p)/2),zb,Q(1),Q(0),Q(0),Q(g.L*(p-q)/2))
    X=d;Z=z
    def fun(t):return t**3*(10-15*t+6*t*t)
    for j,((sa,sb),(le,dx,dz)) in enumerate(zip(parts,turns)):
        sign=(-1,1,-1)[j];startX=X;startZ=Z
        for a0,b0,count,kind in [(F(0),g.e,10,'a'),(g.e,1-g.e,N,'c'),(1-g.e,F(1),10,'b')]:
            Cx=X;Cz=Z;th0=sa+(sb-sa)*g.S(a0)
            for n in range(count):
                v0=a0+(b0-a0)*F(n,count);v1=a0+(b0-a0)*F(n+1,count);ds=le*Q(v1-v0)
                th=sa+(sb-sa)*g.hull(g.S(v0),g.S(v1));tx=th.cos();tz=th.sin()
                if kind=='c':
                    xx=Cx+sign*Q(g.R)*(tz-th0.sin());zz=Cz+sign*Q(g.R)*(th0.cos()-tx);k=Q(sign/g.R)
                else:
                    seg=ds*I(0,1);xx=X+seg*tx;zz=Z+seg*tz;X+=ds*tx;Z+=ds*tz
                    args=[u/g.e if kind=='a' else (1-u)/g.e for u in (v0,v1)]
                    k=sign*I(min(fun(t) for t in args),max(fun(t) for t in args))/Q(g.R)
                add(xx,zz,tx,tz,k,ds)
            if kind=='c':
                th=sa+(sb-sa)*g.S(b0);X=Cx+sign*Q(g.R)*(th.sin()-th0.sin());Z=Cz+sign*Q(g.R)*(th0.cos()-th.cos())
        X=startX+dx;Z=startZ+dz
        if j<2:
            dist=(A1,B)[j];tx=sb.cos();tz=sb.sin()
            for n in range(N//3):
                q,p=F(n,N//3),F(n+1,N//3);seg=dist*I(q,p)
                add(X+seg*tx,Z+seg*tz,tx,tz,Q(0),dist*Q(p-q))
            X+=dist*tx;Z+=dist*tz
    return cells
def radial(b,s,s2,n):
    if s==Q(1):return g.sq(R+Q(r))/(R*(R+b))
    # F(rho)/rho^2. Monotonic endpoints bracket the single-variable primitive on every subinterval.
    v=b;acc=Q(0)
    for j in range(n):
        p=v;v=(b*(n-1-j)+R*(j+1))/n
        d0=s2*g.sq(R)+(1-s2)*g.sq(p);d1=s2*g.sq(R)+(1-s2)*g.sq(v)
        D=g.hull(d0,d1)
        if not D>0:raise ArithmeticError(('radial D',str(D)))
        acc+=D.sqrt()+Q(r)*s*g.sq(R)/D+Q(r)*s
    e=(s2*g.sq(R)+(1-s2)*g.sq(b)).sqrt()
    return acc/(n*(R+b))+Q(r*r)*s2/(e*(e+b))
def integrate(cells,s,n):
    s2=g.sq(s);wall=Q(0);canal=Q(0);roof=Q(0);low=None
    for b,mt,gu,h,A,k,dot,ds in cells:
        m=s*mt;u=s*gu;w=(1+g.sq(m)).sqrt();W=(1+g.sq(m)+g.sq(u)).sqrt();phi=arb.pi()/2-(u/w).atan()
        f=Q(r)*(A*w*phi+Q(r)*k/W-Q(r)*s*(A*h+k*gu)*(1-u/W)/g.sq(w))
        roof+=A*dot*radial(b,s,s2,n)*ds;canal+=f*ds;wall+=s*b*ds
        if low is None or low>b.lower():low=b.lower()
    return 2*(wall+roof+canal),low
def main(out):
    ctx.prec=144;start=time.perf_counter();cells=spatial(1860)
    base,low=integrate(cells,Q(1),1);pi=arb.pi();Lr=Q(L)-2*pi*Q(r)
    flat=Lr**2/(4*pi)+pi*Q(r)*Lr/2+2*pi*Q(r*r)+Q(L*belt)
    records=[];pending=[(F(j,16),F(j+1,16),0) for j in range(16)];neg=[];open_=[]
    while pending and time.perf_counter()-start<1200:
        a,b,d=pending.pop();area,_=integrate(cells,I(a,b),48)
        slack=(base-area)/Q(L)+Q(a)*low-Q(belt)
        if slack>0:records.append((str(a),str(b),str(slack.lower())))
        elif d<6:
            k=(a+b)/2;pending.extend([(a,k,d+1),(k,b,d+1)])
        else:open_.append((str(a),str(b),str(slack)))
    covered=sum((F(b)-F(a) for a,b,v in records),F())
    rec=dict(initial_skeleton_radius='98/25',initial_phase=str(lam),rolling_radius=str(r),center_z='7803/2500',whole_initial_diameter_upper='9.836+4e-18',relative_smoothing_epsilon='1e-9',old_initial_geometry_reused=False,meridian_is_unchanged=True,base_sphere_primitive_evaluated_exactly=True,half_area_initial=str(base),interval_cells=len(cells),base_low_b=str(low),uniform_all_phase_flat_crown_plus_belt_upper=str(flat.upper()),initial_area_minus_universal_flat_upper=str((base-flat).lower()),actual_complete_initial_scale_interval_certified=str(covered),passed=len(records),undecided=len(open_),queued=len(pending),min_normalized_height_slack_in_accepted=min((float(arb(v).lower()) for a,b,v in records),default=None),scientific_seconds=time.perf_counter()-start)
    (out/'full-initial-height-budget-scale-intervals.json').write_text(json.dumps(dict(accepted=records,undecided=open_,pending=[(str(a),str(b),d) for a,b,d in pending]))+'\n');(out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('REDUCED_ROOF_INITIAL_AREA_BUDGET',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
