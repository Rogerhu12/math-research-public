"""Interval-propagate the physical positions and Gauss vectors themselves.
Return a sufficient half line of endpoint expansion scales from all signed
branches and the actual endpoint chord. No aggregate displacement is charged
at a foot outside a support.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from true_changed_terminal_and_parallel_motion import qa,ev
from certify_complete_areas_and_material_motion import at,quadratic

def aq(x):
    x=F(x);return arb(x.numerator)/x.denominator

def pospart(x):
    if x<=0:return arb(0)
    if x>=0:return x
    return arb(0).union(arb(x.upper()))
def norm(x):return sum(z**2 for z in x).sqrt()
def dot(x,y):return sum(z*w for z,w in zip(x,y))
def cross(x,y):return np.array([x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)],object)
def field(P,N,rows):
    J=np.array([[arb(i==j) for j in range(3)] for i in range(3)],object)
    Y=P.copy();active=0
    for kind,c,u,d,w,v in rows:
        dx=P-c;rr=w*w;e=pospart(1-dot(dx,dx)/rr)
        if e==0:continue
        e3=e**3;e4=e3*e;g=dot(u,dx)
        if kind==0:
            du=u
        elif kind==1:
            du=np.array([g*z/w for z in u],object);g=g*g/(2*w)
        else:
            du=np.array([arb(0) for _ in range(3)],object);g=w
        for i in range(3):
            Y[i]=Y[i]+v*d[i]*g*e4
            for j in range(3):J[i,j]=J[i,j]+v*d[i]*(du[j]*e4-8*g*e3*dx[j]/rr)
        active+=1
    C=np.stack([cross(J[:,1],J[:,2]),cross(J[:,2],J[:,0]),cross(J[:,0],J[:,1])],axis=1)
    z=C@N
    return Y,z/norm(z),active
def main():
    ctx.prec=224;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
    v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    n=np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz')
    b=np.load(p/'registered_normal_neighbors_and_true_harmonic_amplitudes_on_the_rolling_torus.npz')
    z=np.load(p/'real_second_parallel_midpoint_on_the_four_normal_steps.npz')
    g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    f=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    q=f['exact_material_labels'];labels=q+a['raw_chord_labels'].tolist();K=a['controls'];D=int(a['denominator'])
    X=np.array([at(K[0],u,D) for u in q],object)
    raw=[(int(j),c,u,h,n,z) for j,c,u,h,n,z in zip(k['kind'],k['center'],k['axis'],k['width'],k['direction'],v['reference_controls'][-1]) if z!=0]
    A0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]))
    area=arb('14.81202073239').union(arb('14.81256167864'));M=arb('23.23671535277').union(arb('23.25784037636'))
    S=(A0/area).sqrt();d=qa(v['offset'][-1]);w=1/(1-2*d*M/(S*area)).sqrt()
    att=aq(min([F(1)]+[F(float(c))+22*(1-F(float(t))) for t,c in zip(b['attenuation_times'],b['attenuation_caps'])]))
    vec=lambda x:np.array([qa(i) for i in x],object)
    f1=[(int(i[10]),vec(i[1:4]),vec(i[4:7]),vec(i[7:10]),qa(i[11]),qa(c)*att) for i,c in zip(n['spec'],n['control']) if int(i[0])==7 and c]
    f2=[(2,vec(i[1:4]),vec([0,0,0]),vec(i[4:7]),qa(i[7]),qa(c)) for i,c in zip(b['spec'],b['controls']) if int(i[0])==7 and c]
    d2=qa(z['offset'][-1]);Y=[];active=[]
    for pt in labels:
        x,no=ev(K[-1],D,pt,raw);x=np.array([(S*y+d*u)*w for y,u in zip(x,no)],object)
        x,no,nc=field(x,np.asarray(no,object),f1);x,no,nb=field(x,no,f2)
        Y.append([y+d2*u for y,u in zip(x,no)]);active.append([nc,nb])
    Y=np.asarray(Y,object);midy=np.array([[qa(float(y.mid())) for y in x] for x in Y],object)
    err=[arb(sum((y-m)**2 for y,m in zip(x,mx)).upper()).sqrt().upper() for x,mx in zip(Y,midy)]
    coeff=[]
    for wr in f['signed_measures']:
        A,B,C=quadratic(X,midy[:len(q)],wr)
        wt=[qa(t) for t in wr['weights']];ids=wr['labels']
        er=(sum(w*err[i]**2 for w,i in zip(wt,ids))/sum(wt)).sqrt().upper()
        if not A*B>C*C:raise ArithmeticError('strict convexity of witness')
        coeff.append((A,B,C,er))
    diam=aq(F('2.63241983'));ch=norm(midy[-1]-midy[-2])-err[-1]-err[-2]
    def safe(i):
        s=aq(F(i,10**8))
        for A,B,C,e in coeff:
            val=(A+B*s*s-2*C*s).sqrt()
            if not val-s*e>aq(F(3,10))*diam or not (s*B-C)/val-e>0:return False
        return ch*s>diam
    low,high=90_000_000,100_000_000
    if not safe(high):raise ArithmeticError('signed terminal motion at unit scale')
    while high-low>1:
        i=(low+high)//2
        if safe(i):high=i
        else:low=i
    lo=aq(F(high,10**8));metrics=[]
    for s in [lo,aq(F('0.9995')),aq(1)]:
        vals=[((A+B*s*s-2*C*s).sqrt()-s*e)/diam for A,B,C,e in coeff]
        metrics.append([str(s),*[str(j.lower()) for j in vals],str(((s*ch-diam)/2).lower())])
    ans=dict(terminal_attenuation=str(att),terminal_second_offset=str(d2),activity=active,
             position_radii=[str(e) for e in err],scale_lower_numerator=high,scale_denominator=10**8,
             branch_then_unmarked_bounds=metrics)
    (out/'exact-second-parallel-terminal-landmarks-and-motion-scale.json').write_text(json.dumps(ans))
    print('actual-second-parallel-scale-threshold',ans,flush=True)
if __name__=='__main__':main()
