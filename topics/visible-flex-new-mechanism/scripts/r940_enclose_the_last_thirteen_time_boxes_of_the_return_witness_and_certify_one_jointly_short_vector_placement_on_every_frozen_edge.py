"""Verify only the previously open terminal-time boxes and blend the already solved two interior placements."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from fractions import Fraction as F
from flint import arb,ctx
from r940_verify_the_saved_short_path_across_the_actual_new_crown_with_directed_world_points_and_an_inner_roof_winding_number import *
class RangedLongitude(Longitude):
    def __init__(self,l):
        self.lam=l;self.h=self.lam*P;self.c=(1-self.h**2).sqrt()
        ac,zc,*_=native(CUT,self.lam);ae,ze,*_=native(END,self.lam)
        self.eta=self.c*ac+self.h*zc+q(L/2)
        d=self.eta+self.c*ae-self.h*ze;z=self.h*ae+self.c*ze
        phi=2*self.h.asin();rel=phi/(2*P.asin());psi=q(F(21,50))*rel;b=q(F(7,20))*rel
        turns=[Turn(a,c) for a,c in ((phi,psi),(psi,arb.pi()+b),(arb.pi()+b,arb.pi()))]
        ev=[t.field(F(1)) for t in turns]
        spare=q(H)-sum(t.length for t in turns)
        D=(spare*b.cos()-d-sum(x[0][0] for x in ev))/(b.cos()+psi.cos())
        self.segments=[];x=[d,z]
        for i,t in enumerate(turns):
            self.segments.append((t.length,t,x));x=add(x,ev[i][0])
            if i<2:
                dline=(D,spare-D)[i];tv=ev[i][1]
                self.segments.append((dline,tv,x));x=add(x,scale(dline,tv))
        self.lengths=[q(LC),q(L),q(LC)]+[v[0] for v in self.segments]+[v[0] for v in self.segments[::-1]]
        self.starts=np.r_[0.,np.cumsum([nominal(i) for i in self.lengths])]

def point(obj,lf):
    j,u=obj.nearest_label(float(lf));p,v=obj.loc(j,u)
    er=abs(sum(obj.lengths[:j])+q(u)*obj.lengths[j]-q(lf)).upper()
    return [x+(-er).union(er) for x in p]
def cover(src,out):
    report=json.loads((src/'return-interval-summary.json').read_text())
    assert len(report['undecided_intervals'])==13
    w=report['witnesses'][-1];labels=list(map(F,w['true_labels']));limit=arb(w['common_ppm_upper']).upper()
    pending=[(F(a),F(b),0) for a,b in report['undecided_intervals']];done=[]
    while pending:
        a,b,depth=pending.pop();curve=RangedLongitude(q(a).union(q(b)))
        A,B=[point(curve,l) for l in labels];chord=length2(diff(A,B)).sqrt()
        if chord>limit:
            done.append([str(a),str(b),str((chord-limit).lower())]);continue
        if depth>=14:raise ArithmeticError(('unresolved time box',str(a),str(b),str(chord),str(limit)))
        m=(a+b)/2;pending.extend([(a,m,depth+1),(m,b,depth+1)])
    width=sum(F(b)-F(a) for a,b,_ in done)
    assert width+F(report['verified_width'])==F(37,50)
    (out/'last-thirteen-time-box-cover.json').write_text(json.dumps(done)+'\n')
    return dict(new_time_cells=len(done),prior_cells=report['total_fixed_label_intervals'],coverage=str(width),total_verified='37/50',bad=0,minimum_new_margin=min(float(arb(x[2]).lower()) for x in done))
def check_edges(src,out):
    v=np.load(src/'physical-vertices-and-every-original-labelled-edge-budget.npz');safe=np.load(src/'minimum-scale-primal-dual-active-edges-and-full-violations.npz')['Y'];fit=np.load(src/'closest-short-spatial-extension-primal-dual-active-edges-and-full-violations.npz')['Y']
    # The delivered binary64 positions are interpreted as exact rational numbers in this finite check.
    yy=.996*fit+.004*safe;allxyz=np.vstack((yy,v['hard']));i=v['i'];j=v['j'];sg=v['mirror_y'];U=v['U']
    def exact(x):return q(F.from_float(float(x)))
    table=[[exact(x) for x in row] for row in allxyz]
    maximum=0.;maxid=None;minmargin=None;bad=0
    for k,(a,b,s,u) in enumerate(zip(i,j,sg,U)):
        A=table[a];B=table[b];dx=A[0]-B[0];dy=A[1]-int(s)*B[1];dz=A[2]-B[2]
        u=exact(u);ratio2=(dx*dx+dy*dy+dz*dz)/(u*u);margin=1-ratio2
        if not margin>0:bad+=1
        if minmargin is None or margin.lower()<minmargin:minmargin=margin.lower();maxid=k
    if bad:raise ArithmeticError(('not strictly short',bad))
    p=out/'full-sampled-crown-one-coordinated-strictly-short-spatial-placement.npz'
    np.savez_compressed(p,X=yy,initial=v['initial'],hard=v['hard'],free_indices=v['free_indices'],part=v['part'],p1=v['p1'],p2=v['p2'],hard_l=v['l'],nominal_seed=v['seed'])
    return dict(rows=len(i),free=len(yy),hard=len(v['hard']),all_raw_finite_margins_positive=True,maximum_true_binary_ratio=str((1-minmargin).sqrt().upper()),minimum_squared_slack=str(minmargin),worst_edge=int(maxid),file=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
      scope='Exact inequality for the retained numerical edge budgets and vertex data. Geometric discretization and smooth isometric extension stay open.')
def main(src,out):
    ctx.prec=144;tic=time.perf_counter();a=cover(src,out);print('CROWN_TIME_CLOSED',json.dumps(a),flush=True)
    b=check_edges(src,out)
    # The horizontal center of the containing sphere is strictly inside the eroded cylinder.
    # Thus both true vertical poles lie on a literal spherical open patch. For the normalized
    # radial density (1-|h/epsilon|^2)^6 the smoothed sphere has root R+eps^2/(17R)=S+r.
    vert,clear,wind=boundary_cert(Longitude(F(261125,262144)),[[F(0),F(7803,2500)]])
    rr=S+R;eps0=q(F(1,10**9));diam=rr+(rr**2-4*eps0**2/17).sqrt()
    assert wind==1 and arb(clear)>q(F(1,100000)) and diam>q(F(9978,1000))-q(F(1,10**18))
    pole=dict(polygon_edges=vert,true_Q_center_clearance=clear,winding=wind,exact_analytic_diameter_witness=str(diam),diameter_lower=str(diam.lower()),orientation='opposed vertical poles on the actual fixed-epsilon spherical patch')
    rep=dict(directed_remaining_intervals=a,strictly_short_finite_mesh=b,new_initial_poles=pole,scientific_seconds=time.perf_counter()-tic)
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n');print('CROWN_BOTH_STRICT_RETURNS',json.dumps(rep),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
