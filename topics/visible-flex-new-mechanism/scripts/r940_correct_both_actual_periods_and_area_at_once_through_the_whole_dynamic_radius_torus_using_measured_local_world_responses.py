"""World-space correction of the area and two independent period components.
The target is shared and free, including time zero. Every phase has its own
actual response, then an explicit periodic-material/time-spline movie is tested."""
import json,pathlib
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_register_the_full_dynamic_radius_torus_by_two_proved_positive_periodic_charts_and_price_its_unchanged_images_in_one_material_atlas as chart
pr,adj,reg=chart.pr,chart.adj,chart.reg
world=pr.world
class Station:
    def __init__(self,scene,h,n,m,sites,widths):
        self.sites=sites;self.width=widths;self.n=n;self.m=m
        self.raw=scene.six(h,chart.grid(n,m));self.T=self.raw[:,1:3];self.centers=scene.six(h,sites)[:,0]
        self.phi,self.grad,*_=world.phys(self.raw[:,0],self.centers,widths)
        self.DP=np.einsum('pid,pbd->pib',self.T,self.grad)
    def tensors(self,c):
        T=self.T+self.DP@c
        return T.reshape(self.n,self.m,2,3)
    def invariants(self,c,derivative=False):
        T=self.tensors(c);Hodge=adj.Periods(T);H=Hodge.H;det=np.linalg.det(H);root=np.sqrt(det)
        sig=np.array([np.log(H[0,0]/root),H[0,1]/root,np.log(Hodge.density.mean())]); 
        if not derivative:return sig
        M=np.linalg.inv(H);a=np.zeros((2,2));a[0,0]=1/H[0,0]
        b=np.array([[0.,.5],[.5,0.]])/root
        C=Hodge.C;D=Hodge.D;inv=Hodge.inverse;rho=Hodge.density;out=[]
        for B in (a-M/2,b-(H[0,1]/root)*M/2,None):
            if B is None:load=(C@T)/rho.mean()
            else:
                K=D@B@D.swapaxes(-1,-2)
                tr=np.sum(K*C,axis=(-1,-2))
                load=(tr[...,None,None]*inv-2*rho[...,None,None]*(inv@K@inv))@T
            g=np.einsum('pib,pij->bj',self.DP,load.reshape(-1,2,3))/len(self.T)
            out.append(g.ravel())
        return sig,np.asarray(out)
    def field(self,c):return world.composed_six(self.raw,c,self.centers,self.width)

def geo(states):
    logs=[];foc=[];rad=[];D=[];mark=[]
    for j,W in enumerate(states):
        X=W[:,0];T=W[:,1:3];G=T@T.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(G))
        n=np.cross(T[:,1],T[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]
        II=np.einsum('pij,pj->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
        foc.append(1/abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(1,2))).max())
        rr,_=world.collect_balls(X,n);rad.append(rr);logs.append(G[:,(0,0,1),(0,1,1)])
        if j in (0,len(states)-1):D.append(float(pdist(X[ConvexHull(X).vertices]).max()))
    return dict(two_time_log=float(reg.pa.pair_extrema(np.asarray(logs))[0].max()),focal=float(min(foc)),
                radii=np.min(rad,axis=0).tolist(),diameters=D)

def read(n):return np.load(next(pathlib.Path('.').rglob(n)))
def main():
    base=read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    field=read('whole-torus-coupled-period-pressure-and-rolling-update.npz');scene=chart.Current(base,field)
    sites=np.array([((i+.37*(j-1))/10%1,(j/3+(i%2)/14+.092)%1) for i in range(10) for j in range(3)])
    widths=np.array([1.05 if i%3==0 else 1.52 for i in range(len(sites))])
    hs=np.linspace(0,.7,33);fit=[Station(scene,h,57,29,sites,widths) for h in hs]
    scaled=np.r_[np.full(3,.065),np.full(len(sites),.026)]
    unit=np.repeat(scaled,3);nb=len(sites)+3;controls=np.zeros((len(hs),nb,3))
    # Reference invariants minimize the linearized squared Euclidean control
    # norm in the actual per-phase response, releasing every initial quantity.
    R=[];S=[];raw=[]
    for j,B in enumerate(fit):
        val,G=B.invariants(controls[j],True);raw.append(val);D=G*unit[None]
        S.append(np.linalg.svd(D,compute_uv=False));R.append(np.linalg.inv(D@D.T))
    K=np.asarray(R);raw=np.array(raw);target=np.linalg.solve(K.sum(0),np.einsum('tij,tj->i',K,raw))
    rng=np.random.default_rng(418933);fd=[]
    for j in (4,21):
        st=fit[j];c=controls[j];sig,B=st.invariants(c,True)
        d=rng.standard_normal(c.shape);d*=.05/np.max(np.linalg.norm(d,axis=1))
        pred=B@d.ravel();out=[]
        for eps in (.01,.002,.0004):
            dv=(st.invariants(c+eps*d)-st.invariants(c-eps*d))/(2*eps)
            out.append([eps,float(np.max(abs(dv-pred)))])
        if out[-1][-1]>2e-7:raise ArithmeticError('wrong measured period/area response')
        fd.append(out)
    report=[]
    for j,st in enumerate(fit):
        c=controls[j];history=[]
        for it in range(7):
            v,B=st.invariants(c,True);q=v-target;b=B*unit[None]
            if np.max(abs(q))<2e-12:break
            sv=np.linalg.svd(b,compute_uv=False);d=-unit*(b.T@np.linalg.solve(b@b.T,q));accepted=None
            for frac in (1.,.55,.25,.10,.04):
                candidate=c+frac*d.reshape(nb,3)
                if pr.lip(candidate[None],widths)>=.44:continue
                nr=st.invariants(candidate)-target
                if np.linalg.norm(nr)<np.linalg.norm(q):
                    c=candidate;accepted=frac;break
            history.append([np.max(abs(q)),sv.tolist(),accepted])
            if accepted is None:break
        controls[j]=c;report.append(dict(steps=history,final=(st.invariants(c)-target).tolist()))
    print('MATCHED',np.max(np.abs(np.array([r['final'] for r in report]))),flush=True)
    finer=[];mid=controls.copy()
    for j,h in enumerate(hs):
        st=Station(scene,h,89,43,sites,widths);c=controls[j];start=st.invariants(c)-target
        for it in range(4):
            val,B=st.invariants(c,True);gap=val-target
            if np.max(abs(gap))<5e-12:break
            b=B*unit[None];d=(-unit*(b.T@np.linalg.solve(b@b.T,gap))).reshape(nb,3)
            accepted=False
            for a in (1.,.35,.1):
                z=c+a*d
                if pr.lip(z[None],widths)<.44 and np.linalg.norm(st.invariants(z)-target)<np.linalg.norm(gap):
                    c=z;accepted=True;break
            if not accepted:break
        controls[j]=c
        finer.append([float(np.max(abs(start))),float(np.max(abs(st.invariants(c)-target)))])
    smooth=CubicSpline(hs,controls,axis=0)
    # A cubic time polynomial has these four Bernstein controls on each
    # interval. Their envelope certifies the full ambient field stays regular.
    dt=hs[1]-hs[0];V=smooth(hs,1)
    bez=np.concatenate((controls[:-1],controls[1:],controls[:-1]+dt*V[:-1]/3,controls[1:]-dt*V[1:]/3))
    lip=pr.lip(bez,widths)
    if lip>=.99:raise ArithmeticError('cubic-time ambient map folds')
    ht=np.linspace(0,.7,65);hold=[];errors=[];states=[];marked=[];i0=chart.grid(176,48)
    for h in ht:
        c=smooth(h);H=Station(scene,h,121,57,sites,widths)
        hold.append(H.invariants(c));errors.append(H.invariants(np.zeros_like(c)))
        B=Station(scene,h,176,48,sites,widths);W=B.field(c);states.append(W)
        if h==0 or h==ht[-1]:
            key=np.array([[1/8,0.],[5/8,0.]])
            x=scene.six(h,key)[:,0];p=world.phys(x,B.centers,widths)[0];y=x+p@c
            marked.append(float(np.linalg.norm(y[0]-y[1])))
    ge=geo(states);ge['marked']=abs(marked[1]-marked[0])/2
    del states
    hsout=np.linspace(0,.7,57);full=[]
    for h in hsout:
        B=Station(scene,h,96,32,sites,widths);full.append(B.field(smooth(h)).reshape(96,32,6,3))
    hh=np.array(hold);original=np.array(errors)
    np.savez_compressed('physical-torus-after-matching-two-actual-periods-and-area.npz',six=np.asarray(full),phase=hsout,
        controls=controls,time_knots=hs,unit_coordinates=chart.grid(96,32),sites=sites,widths=widths,
        current_parent=field['controls'],target=target,independent_time=ht,independent_invariants=hh,
        independent_parent_invariants=original)
    stats=dict(coarse_rank_min=float(np.min(S)),reference=target.tolist(),fd=fd,coarse_matches=report,
        fine_refinements=finer,held_parent_span=np.ptp(original,axis=0).tolist(),held_new_span=np.ptp(hh,axis=0).tolist(),
        held_new_knot_max=np.max(abs(hh[::2]-target),axis=0).tolist(),held_new_interior_max=np.max(abs(hh[1::2]-target),axis=0).tolist(),
        cubic_global_ambient_slope=float(lip),geometry=ge)
    with open('actual-whole-periods-and-area-free-reference-correction.json','w') as fp:json.dump(stats,fp)
    print('RESULT '+json.dumps({k:v for k,v in stats.items() if k not in ('coarse_matches','fine_refinements')},separators=(',',':')))
if __name__=='__main__':main()
