"""Couple three physical scalar spectral traces to all three Gram components, and restore finite proposals at their actual failed geometry."""
from pathlib import Path
import json
import numpy as np
import osqp
from scipy.sparse import csr_matrix,eye,triu
import geometry as E
import joint_all as old
import physical_periods as phys
import log_gn as gn
import fine_space as fine
import cluster_shape as lap

class Waves:
    def __init__(self,world):
        self.grid=lap.SpectralGrid(71,77);self.frame=[]
        self.times=np.linspace(0,1,13)
        for t in self.times:self.frame.append(self.grid.parent.jets(E.knot_time(world.w,t))[:,1:3])
    def state(self,C,loads):
        val=[];rows=[]
        for i,t in enumerate(self.times):
            delta=(E.hats(t)@C)[:E.NW].reshape(E.NU,E.NV,3)
            T=self.frame[i]+self.grid.small.jets(delta)[:,1:3]
            v,R=lap.traces(T,self.grid,6,loads);val.append(v['log_traces'])
            if loads:rows.append(R)
        return np.asarray(val),np.asarray(rows)
def padworld(t,v):return old.ext(t,np.r_[v,np.zeros(E.NR)])
def spectral_rows(V,R,ts,ceil):
    rows=[];rhs=[]
    for k in range(V.shape[1]):
        order=np.argsort(V[:,k])
        for i in order[-2:]:
            for j in order[:2]:
                rows.append(padworld(ts[i],R[i,k])-padworld(ts[j],R[j,k]))
                rhs.append(ceil[k]-(V[i,k]-V[j,k]))
    return rows,rhs

def restore(Z,H,C,h,W,reference):
    # Differentiate the actual finite trial, including the initial-diameter scale in the focal and ball prices.
    rows=[];rhs=[];goals={}
    def add(a,b,k):
        norm=np.linalg.norm(a)
        if norm<=1e-12:return
        rows.append(a/norm);rhs.append(float(b/norm));goals[k]=goals.get(k,0)+1
    radius=Z.cap/10;dc=padworld(0.,Z.dcap)
    for i,t in enumerate(Z.t):
        raw=Z.raw[i]
        stat,(_,fc,bc)=raw.geometry(Z.geo,radius,True)
        for k,v in fc:
            slack=.9980-k*radius
            if slack<.0015:add(radius*padworld(t,v)+k*dc/10,slack,'focal')
        for gap,v,dr in bc:
            slack=gap-.0008
            if slack<.0015:add(-padworld(t,v)-dr*dc/10,slack,'ordered balls')
    for k in range(3):
        order=np.argsort(Z.inv[:,k]);cache={}
        for i in list(order[-2:])+list(order[:2]):
            if i not in cache:cache[i]=phys.physical_invariants(Z.raw[i],Z.ig,True)[1][k]
        for i in order[-2:]:
            for j in order[:2]:
                add(padworld(Z.t[i],cache[i])-padworld(Z.t[j],cache[j]),
                    max(.00019,.995*H.band[k])-(Z.inv[i,k]-Z.inv[j,k]),'period or area')
    V,R=W.state(C,True)
    qs=np.ptp(reference,axis=0)
    ww,bb=spectral_rows(V,R,W.times,.997*qs)
    for a,b in zip(ww,bb):add(a,b,'scalar spectrum')
    ids=np.unravel_index(np.argsort(abs(Z.spect).ravel())[-45:],Z.spect.shape)
    for i,p,k in zip(*ids):
        z=Z.spect[i,p,k];add(np.sign(z)*Z.row(int(i),int(p),int(k)),H.info['log']-.00012-abs(z),'whole log spectrum')
    if not rows:return C,h,dict(goals=goals)
    # Minimum-norm correction on the changing active gradients; positive dual box keeps the restoration finite.
    A=np.stack(rows);A[:,E.NW:E.K]=0
    scale=np.r_[np.tile(np.r_[np.ones(E.NW),np.full(E.NR,.50)],E.NK),np.full(3*E.NCTRL,1.30)]
    L=A*scale;Q=L@L.T
    solver=osqp.OSQP();solver.setup(P=triu(csr_matrix(Q+.00015*np.eye(len(Q))),format='csc'),q=np.asarray(rhs),
        A=eye(len(Q),format='csc'),l=np.zeros(len(Q)),u=np.full(len(Q),.025),verbose=False,
        eps_abs=2e-8,eps_rel=2e-7,max_iter=10000,polishing=False)
    v=solver.solve()
    if v.x is None:return C,h,dict(goals=goals,status=v.info.status)
    d=-scale*(L.T@np.maximum(0,v.x))
    alpha=min(1.,.006/max(1e-12,np.max(abs(d))))
    d*=alpha
    return C+d[:E.NK*E.K].reshape(E.NK,E.K),h+d[E.NK*E.K:],dict(goals=goals,status=v.info.status,
              correction_max=float(abs(d).max()),step=alpha,linear_remaining=float(np.max(A@d-np.asarray(rhs))))

def main():
    E.NU,E.NV,E.NK=16,20,13;E.NCTRL=320;E.NW,E.NR=960,640;E.K=1600;E.NTOTAL=21760;E.Raw=phys.BudgetRaw
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    y=np.load(src/'refined-spatiotemporal-complete-torus.npz');C=y['controls'].copy();h=y['common_controls'].copy()
    world=E.World(src);W=Waves(world)
    ts=np.linspace(0,1,13);hs=np.linspace(0,1,25)
    a=(E.grid(23,29,.221),E.grid(61,71,.217),E.grid(35,41,.191))
    b=(E.grid(33,41,.313),E.grid(83,91,.291),E.grid(47,55,.273))
    B=phys.BudgetBatch(world,C,h,ts,*a,True);H=phys.BudgetBatch(world,C,h,hs,*b)
    V,R=W.state(C,True);trust=.014
    def joint(b0,h0,j):
        A,b,M,w=fine.exchange(b0,h0,j)
        L,z=spectral_rows(V,R,W.times,.91*np.ptp(V,axis=0))
        return np.vstack([A,L]),np.r_[b,z],M,w
    gn.objective_rows=joint
    report=dict(initial=H.info,initial_clusters=np.ptp(V,axis=0).tolist(),attempts=[],accepted=[])
    def save():
        (out/'actual-spectral-world-restoration-and-common-metric.json').write_text(json.dumps(report,indent=1))
        np.savez_compressed(out/'whole-spectral-restored-world-material-and-target.npz',controls=C,common_controls=h)
    save()
    def check(Z,h1,C1):
        q=Z.info
        return (E.chart_bound(C1)<.65 and E.target_bound(h1)>.38 and q['focal']<.99960 and q['ball']>=-1e-8 and
                min(q['macro_cap'])>.301 and q['D1']-Z.cap>.077 and
                np.all(Z.band<=np.maximum(H.band,.00023)+.000003) and
                q['log']<H.info['log']-1e-6 and q['rms']<H.info['rms']-1e-6)
    for iteration in range(5):
        d,e,m=gn.direction(B,H,C,h,trust,iteration==0);attempts=[];accepted=False
        if d is not None:
            for step in (.5,.25,.125,.0625,.03125,.015625):
                C1=C+step*d;h1=h+step*e;trail=[]
                for correction in range(3 if step>=.125 else 1):
                    Z=phys.BudgetBatch(world,C1,h1,hs,*b);q=Z.info
                    V1=None;cs=None
                    if check(Z,h1,C1):
                        V1,_=W.state(C1,False);cs=np.ptp(V1,axis=0)
                    label=dict(correction=correction,log=q['log'],rms=q['rms'],focal=q['focal'],ball=q['ball'],
                               periods=Z.band.tolist(),clusters=None if cs is None else cs.tolist())
                    trail.append(label)
                    if cs is not None and np.all(cs<np.ptp(V,axis=0)-1e-8):
                        C,h,H=C1,h1,Z;V,R=W.state(C,True);B=phys.BudgetBatch(world,C,h,ts,*a,True)
                        report['accepted'].append(dict(iteration=iteration,step=step,correction=correction,
                                                       clusters=cs.tolist(),world=H.info))
                        print('accepted physical spectrum world and full metric',report['accepted'][-1],flush=True)
                        accepted=True;break
                    if correction<2 and step>=.125:
                        fine.remember(H,Z)
                        C1,h1,details=restore(Z,H,C1,h1,W,V);label['restoration']=details
                attempts.append(dict(step=step,states=trail))
                if accepted:break
        report['attempts'].append(dict(direction=m,trials=attempts));save()
        if not accepted:trust*=.6
    independent=phys.BudgetBatch(world,C,h,np.linspace(0,1,65),E.grid(47,53,.324),E.grid(103,113,.273),E.grid(61,69,.211))
    higher=lap.SpectralGrid(111,117);v=[]
    for t in np.linspace(0,1,25):
        shape=higher.shape(E.knot_time(world.w,t),(E.hats(t)@C)[:E.NW].reshape(E.NU,E.NV,3))
        v.append(lap.traces(shape,higher,9,False)[0]['log_traces'])
    report['independent']=independent.info;report['higher_cluster_ranges']=np.ptp(v,axis=0).tolist();save()
    print('independent restored joint physical spectra and common metric',report['independent'],report['higher_cluster_ranges'],flush=True)
if __name__=='__main__':main()
