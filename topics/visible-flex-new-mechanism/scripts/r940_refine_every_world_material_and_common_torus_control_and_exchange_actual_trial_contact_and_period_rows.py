"""Refine all three fields without changing the parent, then exchange independent physical and intrinsic constraints in the full-log solve."""
from pathlib import Path
import json
import math
import numpy as np
from scipy.spatial import cKDTree
import geometry as E
import joint_all as old
import physical_periods as phys
import log_gn as gn

original_objective=gn.objective_rows
failures={'curves':set(),'pairs':set(),'periods':set()}

def refine(c,axis):
    a=np.moveaxis(c,axis,0)
    d=np.zeros((2*len(a),)+a.shape[1:]);base=2*np.arange(len(a))
    for j in range(7):d[(base+j-3)%len(d)]+=math.comb(6,j)/32*a
    return np.moveaxis(d,0,axis)
def twice(x):return refine(refine(x,0),1)
def time_value(c,t):
    z=t*(len(c)-1);i=min(int(z),len(c)-2);q=z-i
    return (1-q)*c[i]+q*c[i+1]
def refine_fields(C,h):
    coarse=[C[:,:240].reshape(7,8,10,3),C[:,240:].reshape(7,8,10,2)]
    f=[np.stack([twice(time_value(c,t)) for t in np.linspace(0,1,13)]) for c in coarse]
    h0=h.reshape(8,10,3);h1=twice(h0)
    x=np.random.default_rng(128).uniform(-.25,1.25,(83,2))
    a=E.Basis(x,8,10);b=E.Basis(x,16,20);err=np.zeros(6)
    for t in (.0,.137,.39,.71,.923,1.):
        for q,z in zip(coarse,f):err=np.maximum(err,np.max(abs(a.jets(time_value(q,t))-b.jets(time_value(z,t))),axis=(0,2)))
    err=np.maximum(err,np.max(abs(a.jets(h0)-b.jets(h1)),axis=(0,2)))
    if err.max()>2e-10:raise ArithmeticError('true common knot refinement '+str(err))
    return np.column_stack([q.reshape(13,-1) for q in f]),h1.ravel(),err.tolist()

def physique(raw,g,r):
    W=raw.jets(g);X=W[:,0];T=W[:,1:3];G=T@T.swapaxes(-1,-2)
    normal=np.cross(T[:,1],T[:,0]);N=normal/np.linalg.norm(normal,axis=1)[:,None]
    S=W[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pijd,pd->pij',S,N)
    I=np.linalg.inv(np.linalg.cholesky(G));u,v=np.linalg.eigh(I@B@I.swapaxes(-1,-2))
    ii=np.arange(len(X));which=np.argmax(abs(u),axis=1);d=np.einsum('pji,pj->pi',I,v[ii,:,which])
    k=u[ii,which];return W,X,T,G,N,S,d,k
def sphere_pairs(raw,g,r,limit):
    W,X,T,G,N,S,d,k=physique(raw,g,r);ii=np.arange(len(X));ordinary=cKDTree(X);out=[]
    for kind in (-1,1,2):
        tree=cKDTree(X-r*N) if kind==2 else ordinary;c=X+(r if kind>=1 else -r)*N
        _,j=tree.query(c,k=6);a=np.repeat(ii,6);b=j.ravel();use=a!=b;a=a[use];b=b[use]
        z=X[a]-X[b];n=N[a]+N[b] if kind==2 else kind*N[a];w=z+r*n
        ev=(np.sum(w*w,axis=1)-(4 if kind==2 else 1)*r*r)/np.sum(z*z,axis=1)
        for l in np.argsort(ev)[:limit]:out.append((kind,int(a[l]),int(b[l])))
    return np.argsort(abs(k))[-limit:],out

def exchange(B,H,J):
    A,b,M,w=original_objective(B,H,J);rows=[];bounds=[];r=H.cap/10
    def world(t,row):return old.ext(t,np.r_[row,np.zeros(E.NR)])
    dc=world(0.,H.dcap)
    times=np.argsort([s['focal'] for s in H.ds])[-6:]
    cv=set(failures['curves']);ps=set(failures['pairs'])
    for i in times:
        ids,pa=sphere_pairs(H.raw[i],H.geo,r,5)
        cv.update((int(i),int(j)) for j in ids)
        ps.update((int(i),k,a,b) for k,a,b in pa)
    for i in sorted({z[0] for z in cv|ps}):
        t=H.t[i];raw=H.raw[i];g=H.geo
        W,X,T,G,N,S,d,k=physique(raw,g,r)
        def add(z,u):rows.append(z);bounds.append(float(u))
        for _,j in (v for v in cv if v[0]==i):
            dr=d[j];curve=np.einsum('i,j,ijd->d',dr,dr,S[j]);v=np.linalg.solve(G[j],T[j]@curve);p=dr@T[j]
            L=np.zeros((1,6,3))
            for a in range(2):L[0,1+a]=-v[a]*N[j]-2*k[j]*dr[a]*p
            L[0,3:]=np.array([dr[0]**2,2*dr[0]*dr[1],dr[1]**2])[:,None]*N[j]
            v=abs(k[j]);q=r*v
            tol=max(.9964,q-.00055);add(r*world(t,np.sign(k[j])*raw.load(g,[j],L,W))+v*dc/10,tol-q)
        for _,kind,a,b0 in (v for v in ps if v[0]==i):
            z=X[a]-X[b0];d2=z@z;n=N[a]+N[b0] if kind==2 else kind*N[a];q=z+r*n
            double=4 if kind==2 else 1;score=(q@q-double*r*r)/d2
            force=2*(q-score*z)/d2;L=np.zeros((2,6,3));L[:,0]=[force,-force]
            for idx,(j,sg) in enumerate(((a,1 if kind==2 else kind),(b0,1 if kind==2 else 0))):
                coef=-2*r*sg*np.linalg.solve(G[j],T[j]@q)/d2
                L[idx,1:3]=coef[:,None]*N[j]
            dr=2*(q@n-double*r)/d2
            add(-world(t,raw.load(g,[a,b0],L,W))-dr*dc/10,score-.0009)
    extra=set(failures['periods'])
    for k in range(3):extra.add((int(np.argmax(H.inv[:,k])),int(np.argmin(H.inv[:,k])),k))
    iv={}
    for i,j,k in extra:
        for t0 in (i,j):
            if t0 not in iv:iv[t0]=phys.physical_invariants(H.raw[t0],H.ig,True)[1]
        val=H.inv[i,k]-H.inv[j,k]
        rows.append(world(H.t[i],iv[i][k])-world(H.t[j],iv[j][k]));bounds.append(max(.00016,.86*H.band[k])-val)
    return np.vstack([A,rows]),np.r_[b,bounds],M,w

def remember(H,Z):
    for i in np.argsort([v['focal'] for v in Z.ds])[-2:]:
        ids,pa=sphere_pairs(Z.raw[i],Z.geo,Z.cap/10,3)
        failures['curves'].update((int(i),int(j)) for j in ids)
        failures['pairs'].update((int(i),k,a,b) for k,a,b in pa)
    for k in range(3):failures['periods'].add((int(np.argmax(Z.inv[:,k])),int(np.argmin(Z.inv[:,k])),k))
def main():
    out=Path('world');out.mkdir(exist_ok=True);src=Path('previous')
    p=np.load(src/'latest-complete-log-metric-torus-fields.npz')
    C,h,refine_error=refine_fields(p['controls'],p['common_controls'])
    E.NU,E.NV,E.NK=16,20,13;E.NCTRL=320;E.NW,E.NR=960,640;E.K=1600;E.NTOTAL=21760
    E.Raw=phys.BudgetRaw;gn.objective_rows=exchange;world0=E.World(src)
    ts=np.linspace(0,1,13);ht=np.linspace(0,1,25)
    ag=(E.grid(23,29,.221),E.grid(61,71,.217),E.grid(35,41,.191))
    bg=(E.grid(33,41,.313),E.grid(83,91,.291),E.grid(47,55,.273))
    B=phys.BudgetBatch(world0,C,h,ts,*ag,True);H=phys.BudgetBatch(world0,C,h,ht,*bg)
    report=dict(initial=H.info,refinement_six=refine_error,accepted=[],attempts=[])
    oldrep=json.loads((src/'true-full-symmetric-log-gram-jacobian-and-geometry.json').read_text())
    counts={}
    for it in oldrep['attempts']:
        for a in it['trials']:counts[a[1]]=counts.get(a[1],0)+1
    report['previous_trial_rejections']=counts
    print('exact 8 to 16 and 7 to 13 union refinement',refine_error,'old rejected trials',counts,'new full parent',H.info,flush=True)
    def save():
        (out/'refined-full-physical-registration-tensor-and-contact-exchange.json').write_text(json.dumps(report,indent=1))
        np.savez_compressed(out/'refined-spatiotemporal-complete-torus.npz',controls=C,common_controls=h)
    save();trust=.015
    for n in range(7):
        d,e,rec=gn.direction(B,H,C,h,trust,n==0);steps=[];trial=None
        print('entire fine physical tensor contact direction',n,rec,flush=True)
        ok=False
        if d is not None:
            for a in (1.,.5,.25,.125,.0625,.03125,.015625):
                cc=C+a*d;hh=h+a*e
                if E.chart_bound(cc)>.65 or E.target_bound(hh)<.38:steps.append([a,'chart or target']);continue
                Z=phys.BudgetBatch(world0,cc,hh,ht,*bg);s=Z.info
                if s['D1']-Z.cap<.077 or s['focal']>.9996 or s['ball']< -1e-8 or min(s['macro_cap'])<.301:
                    steps.append([a,'physical',s['focal'],s['ball'],s['macro_cap']]);trial=Z;continue
                if np.any(Z.band>np.maximum(H.band*(1-.008*a),.00023)+3e-6):
                    steps.append([a,'physical invariant',Z.band.tolist()]);trial=Z;continue
                if s['log']>=H.info['log']-8e-7 or s['rms']>=H.info['rms']-1e-7:
                    steps.append([a,'full log tensor',s['log'],s['rms']]);continue
                if trial is not None:remember(H,trial)
                h,C,H=hh,cc,Z;B=phys.BudgetBatch(world0,C,h,ts,*ag,True);ok=True
                report['accepted'].append(dict(k=n,a=a,held=s,model=rec))
                print('real fine coefficient motion',n,a,s,flush=True);break
        if not ok:
            if trial is not None:remember(H,trial)
            trust*=.62
        report['attempts'].append(dict(model=rec,trials=steps,retained={k:len(v) for k,v in failures.items()}));save()
        if trust<.0016:break
    end=phys.BudgetBatch(world0,C,h,np.linspace(0,1,65),E.grid(47,53,.324),E.grid(103,113,.273),E.grid(61,69,.211))
    report['final']=end.info;save()
    print('independent full genuine fine torus 65 phases',end.info,flush=True)
if __name__=='__main__':main()
