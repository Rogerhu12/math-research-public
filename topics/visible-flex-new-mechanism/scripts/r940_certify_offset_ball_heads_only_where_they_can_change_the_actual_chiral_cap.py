"""Test genuinely off-axis physical heads against the frozen rim and against the anisotropic flow only where a head can be active."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,dot,diff_table
from r940_enclose_every_contact_normal_against_the_entire_actual_chiral_rolling_curve import vect,valdotlo,inf,sup

def pair(x):return np.array([inf(float(x.lower())),sup(float(x.upper()))])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    fn=next(root.rglob('true-horizontal-maximum-test-binary-spline-input.npz'));assert hashlib.sha256(fn.read_bytes()).hexdigest()==cfg['input']
    z=np.load(fn);degree=int(z['degree']);t=z['knots'];rad=ar(float(np.load(next(root.rglob('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')))['r0']))
    S=SimpleNamespace(X=BSpline(t,z['position_controls'],degree,extrapolate='periodic'),raw=BSpline(t,z['raw_normal_controls'],degree,extrapolate='periodic'),r0=float(rad))
    _,t,rec,_=diff_table(S);base=arb(29)/100;req=arb(143)/500;neg=[];heights=[];feet=[]
    for i,(k,table) in enumerate(rec.items()):
        st=(t[k+1]-t[k])/2
        if i%24==0:
            Y,N,*_=vect(table,t[k]+st,rad)
            feet.append(np.stack([pair(y+(rad-base)*n) for y,n in zip(Y,N)]))
        for j in (0,1):
            lo=t[k]+j*st;Y,N,*_=vect(table,box(lo,lo+st),rad)
            neg.append(np.stack([pair(v) for v in N]));heights.append(pair(rad+dot(Y,N)))
    neg=np.array(neg);heights=np.array(heights);feet=np.array(feet)
    minv=arb(min(inf(float(x)) for x in neg[:,2,0])).asin();pi=arb.pi()
    @lru_cache(maxsize=100000)
    def region(i,n,j,m):
        ph=2*pi*box(arb(i)/n,arb(i+1)/n);v=minv+(pi/2-minv)*box(arb(j)/m,arb(j+1)/m);co=v.cos();sv=v.sin()
        N=np.stack([pair(co*ph.cos()),pair(co*ph.sin()),pair(sv)])
        p=np.stack([N[0],N[1],pair(sv/100)]);q=(1-arb(99)/100*sv**2)
        rtl=inf(float(base.lower())+float(valdotlo(feet,N).max()))
        return N,p,q,rtl
    accepted=[];allrows=[];width=ar(cfg['width']);depthcap=cfg['depth'];goal=arb('0.000048')
    for idx,row in enumerate(cfg['centers']):
        cx,cy,cz,rb=map(ar,row);cc=np.stack([pair(v) for v in (cx,cy,cz)])
        ball=(cx**2+cy**2+cz**2).sqrt()+rb
        margin=inf(inf(heights[:,0]+valdotlo(-cc[...,::-1],neg))-float((rb+width).upper())).min()
        res=dict(id=idx,boundary=float(margin),ball=float(ball.upper()))
        if ball>arb('1.41267528') or margin<=0:
            res['status']='not_certified_at_global_precheck';allrows.append(res);continue
        todo=[(i,16,j,6,0) for i in range(16) for j in range(6)];mn=np.inf;count=0;excluded=0
        while todo:
            i,n,j,m,lev=todo.pop();N,P,q,rlo=region(i,n,j,m);count+=1
            cu=-valdotlo(-cc[...,::-1],N)
            if sup(cu+float((rb+width).upper()))<rlo:
                excluded+=1;continue
            flow=inf(valdotlo(cc,P)+float(((rb-req)*q).lower()))
            if flow>float(goal.upper()):
                mn=min(mn,float(flow));continue
            if lev>=depthcap:break
            if 4*m>=n:todo.extend((2*i+u,2*n,j,m,lev+1) for u in (0,1))
            else:todo.extend((i,n,2*j+u,2*m,lev+1) for u in (0,1))
        else:
            accepted.append(idx);res.update(status='certified',minimum_active_P=None if np.isinf(mn) else mn)
        res.update(visits=count,excluded=excluded);allrows.append(res)
    indices=np.array(accepted,int);centers=np.array(cfg['centers'])[indices]
    result=dict(accepted=accepted,rows=allrows,centers=cfg['centers'],width=cfg['width'],depth=depthcap)
    (out/'certified-offset-heads-on-the-same-positive-cap.json').write_text(json.dumps(result,separators=(',',':')))
    print(json.dumps(dict(total=len(allrows),certified=len(indices),max_horizontal=float(np.linalg.norm(centers[:,:2],axis=1).max()) if len(indices) else 0,
        radius_upper=max((r['ball'] for r in allrows if r.get('status')=='certified'),default=None),rim_lower=min((r['boundary'] for r in allrows if r.get('status')=='certified'),default=None),
        original_center_samples=len(feet),rim_boxes=len(heights),cached_regions=region.cache_info().currsize)),flush=True)
    if not len(indices):raise ArithmeticError('no certified active head')
if __name__=='__main__':main()
