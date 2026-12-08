"""Hard pointwise Gauss equation and spectral cap on the same real fixed metric.

The signs on elliptic components are shared by every phase. Spatial sample
components and the support-area count are numerical, with separate held data.
"""
import json
import math
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
import r940_fit_the_real_shape_operators_of_the_repaired_torus_to_one_cartan_system_and_reconstruct_their_complete_periodic_world_gradients as old
co=old.co
CAP=1/old.saved.R

def components(system):
    n,m=system.n,system.m;A,B,C,s,u,K=system.geom;keep=K>0
    ids=np.arange(n*m);parent=ids.copy()
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]];i=parent[i]
        return i
    for dj in (np.roll(ids.reshape(n,m),1,0).ravel(),np.roll(ids.reshape(n,m),1,1).ravel()):
        for i in ids[keep&keep[dj]]:
            parent[root(i)]=root(dj[i])
    keys,g=np.unique([root(i) for i in ids[keep]],return_inverse=True)
    comp=np.full(n*m,-1,int);comp[keep]=g
    area=np.bincount(g,weights=(A*C*K)[keep]/(n*m))
    return comp,area

def unpack(s):
    a,q,c=s.reshape(3,-1);return (a+c)/2,(a-c)/2,q

def project(x,K,sg):
    H,p,q=unpack(x);g=K>=0;rr=np.hypot(p,q)
    ang=np.arctan2(q,p);mx=(CAP**2-abs(K))/(2*CAP)
    if np.min(mx)<0:raise ArithmeticError('prescribed curvature violates focal feasibility')
    r=np.minimum(rr,mx);h=np.clip(H,-mx,mx)
    H=np.where(g,sg*np.sqrt(np.maximum(0,K+r*r)),h)
    r=np.where(g,r,np.sqrt(np.maximum(0,h*h-K)))
    p=r*np.cos(ang);q=r*np.sin(ang)
    return np.concatenate([H+p,q,H-p])

def joint_signs(system,fields):
    comp,mass=components(system);K=system.K;N=len(K);w=np.array([1.,2.,1.])[:,None]
    cost=np.zeros((len(mass),2))
    for idx,sig in enumerate((1,-1)):
        g=np.full(N,sig)
        for x in fields:
            q=(project(x,K,g)-x).reshape(3,-1)
            c=(q*q*w).sum(0);sel=comp>=0
            cost[:,idx]+=np.bincount(comp[sel],weights=c[sel],minlength=len(mass))
    baseline=np.where(cost[:,0]<=cost[:,1],1,-1)
    choices=[]
    for target in (1,-1):
        s=baseline.copy();a=mass[s==target].sum()
        for j in np.argsort(abs(cost[:,0]-cost[:,1])/np.maximum(1e-15,mass)):
            if a>=4*np.pi:break
            if s[j]!=target:s[j]=target;a+=mass[j]
        choices.append((float(cost[np.arange(len(s)),(s<0).astype(int)].sum()),s,a))
    possible=[x for x in choices if x[2]>=4*np.pi]
    if not possible:raise ArithmeticError(('unresolved finite support-area condition',mass.sum()))
    best=min(possible,key=lambda x:x[0]);s=np.ones(N);s[comp>=0]=best[1][comp[comp>=0]]
    return s,dict(sample_components=len(mass),positive_curvature_mass=mass.tolist(),sign=best[1].tolist(),convex_orientation_mass=float(best[2]),candidate_cost=[v[0] for v in choices])

def coordinates(x,K,sg):
    H,p,q=unpack(x);g=K>=0;r=np.hypot(p,q);ang=np.arctan2(q,p)
    return np.where(g,p,H),np.where(g,q,ang)

def shape(v,w,K,sg,jac=False):
    g=K>=0;mx=(CAP*CAP-abs(K))/(2*CAP)
    rr=np.hypot(v,w)
    f=np.minimum(1,mx/np.maximum(rr,1e-30))
    p=v*f;q=w*f;h=np.clip(v,-mx,mx)
    H=np.where(g,sg*np.sqrt(np.maximum(0.,K+p*p+q*q)),h)
    rn=np.sqrt(np.maximum(0,h*h-K))
    p=np.where(g,p,rn*np.cos(w));q=np.where(g,q,rn*np.sin(w))
    x=np.concatenate([H+p,q,H-p])
    if not jac:return x
    # This differential is taken on the feasible surface. The candidate uses
    # a retraction to enforce the boundary of the principal-curvature interval.
    hv=np.where(g,p/np.where(abs(H)>1e-18,H,1.),1.)
    hw=np.where(g,q/np.where(abs(H)>1e-18,H,1.),0.)
    pv=np.where(g,1.,h*np.cos(w)/np.maximum(rn,1e-18))
    pw=np.where(g,0.,-q)
    qv=np.where(g,0.,h*np.sin(w)/np.maximum(rn,1e-18))
    qw=np.where(g,1.,p)
    A=sparse.bmat([[sparse.diags(hv+pv),sparse.diags(hw+pw)],[sparse.diags(qv),sparse.diags(qw)],[sparse.diags(hv-pv),sparse.diags(hw-pw)]],format='csr')
    return x,A

def signal(s,x,p):
    cod=s.cod@x;per=s.periods(x,False)[0];cost=np.mean(cod**2)*2+.35*per@per+.0003*np.mean((x-p)**2)
    H,v,w=unpack(x);K=H*H-v*v-w*w
    return [float(cost),float(np.sqrt(np.mean(cod**2))),float(np.max(abs(cod))),float(np.linalg.norm(per[:12])),float(np.linalg.norm(per[12:])),float(np.max(abs(K-s.K))),float(np.max(abs(H)+np.hypot(v,w)))]
def optimize(s,p,sg):
    x=project(p,s.K,sg);v,w=coordinates(x,s.K,sg);h=[]
    for it in range(12):
        x,A=shape(v,w,s.K,sg,True);per,J=s.periods(x,True);N=s.N;pw=np.sqrt(.35*N)
        R=sparse.vstack([s.cod,pw*sparse.csr_matrix(J),.01*sparse.eye(3*N)],format='csr')
        RR=R@A;y=np.r_[s.cod@x,pw*per,.01*(x-p)]
        n=np.sqrt(np.asarray(RR.power(2).sum(0)).ravel()+.0001);d=lsmr(RR@sparse.diags(1/n),-y,damp=.006,maxiter=200,atol=2e-5,btol=2e-5)[0]/n
        dv,dw=d.reshape(2,-1);d0=max(np.max(abs(dv)),np.max(abs(dw)));gain=min(1.,.45/(1e-12+d0))
        f0=signal(s,x,p);used=0.
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            z=shape(v+alpha*gain*dv,w+alpha*gain*dw,s.K,sg)
            if signal(s,z,p)[0]<f0[0]-1e-11:
                x=z;v,w=coordinates(x,s.K,sg);used=alpha*gain;break
        h.append([used,*f0])
        if not used:break
    return x,h
def main():
    st=time.monotonic();par=old.Parent();z=np.load(next(Path('stored-cartan').rglob('five-genuine-periodic-shape-fields-and-their-fourier-world-increments.npz')))
    if int(z['joint_parent'])!=48108074928:raise ArithmeticError('wrong shape parent')
    metric=co.target.Metric();n,m=49,35;fs=co.System(metric,n,m);hi=co.System(metric,83,61);ts=z['time']
    parent=[old.up(y,33,23,n,m) for y in z['shape']]
    sg,sig=joint_signs(fs,parent)
    tree=cKDTree(fs.p[fs.K>0],boxsize=1.);ids=tree.query(hi.p)[1];sgh=sg[fs.K>0][ids]
    steps=[];sh=[];increments=[];logs=[]
    for j,(h,src) in enumerate(zip(ts,parent)):
        x,hist=optimize(fs,src,sg);steps.extend(hist);sh.append(x.reshape(3,n,m))
        original=old.up(src,n,m,hi.n,hi.m);inter=old.up(x,n,m,hi.n,hi.m);held=project(inter,hi.K,sgh)
        ws=par.raw(h,hi.p);dz,rot=co.rotate_frame(ws,held,hi)
        cr,pt=old.anchors(ws,hi,h,j==0,j+1==len(ts),par.m.base.ms)
        C=old.fourier(dz);u,v=np.meshgrid(np.fft.fftfreq(hi.n)*hi.n,np.fft.fftfreq(hi.m)*hi.m,indexing='ij')
        # Rebuild the low-frequency part first; three genuine spectral windows
        # have separate physical coefficients and keep the anchor jets.
        batch=[]
        for a,b in ((3.,3.),(7.,6.),(13.,11.)):
            low=np.exp(-.5*((u/a)**4+(v/b)**4))
            coef,err=old.pin(C*low[:,:,None],cr,pt);batch.append(coef)
        increments.append(batch)
        logs.append(dict(h=float(h),source=signal(hi,original,original),start=signal(hi,project(original,hi.K,sgh),original),
                         training=signal(fs,x,src),held=signal(hi,held,original),held_unprojected=signal(hi,inter,original),
                         step=hist,frame=rot))
        print('CONSTRAINED COMPLETE SHAPE',j,logs[-1]['held'],flush=True)
    cs=np.asarray(increments);v0=par.m.base.ms
    # Every possible final blend here is an actual periodic world map at all time
    # parameters, with a linear interpolation of its five Fourier coefficient arrays.
    p=old.fix.pts(93,47,.523,.417);q=old.fix.pts(85,43,.317,.619);L=par.m.base.metric(p)
    times=np.unique(np.r_[np.linspace(ts[0],ts[-1],25),ts]);WB=[par.raw(t,q) for t in times];WM=[par.raw(t,p) for t in times]
    Bp=[];Bq=[]
    for k,t in enumerate(times):
        Cp=old.saved.blend(ts,cs,t);Bp.append(np.stack([old.f_eval(c,p)[:,1:3] for c in Cp]));Bq.append(np.stack([old.f_eval(c,q) for c in Cp]))
    marks=[par.raw(t,v0)[:,0] for t in (ts[0],ts[-1])]
    dmark=[[old.f_eval(c,v0)[:,0] for c in cs[k]] for k in [0,-1]]
    def audit(v):
        spec=[];geom=[]
        for k,h in enumerate(times):
            T=L@(WM[k][:,1:3]+np.tensordot(v,Bp[k],axes=1));ev=np.linalg.eigvalsh(T@T.swapaxes(1,2));spec.append([abs(np.log(ev)).max(),abs(ev-1).max(),np.mean(np.log(ev)**2)])
            w=WB[k]+np.tensordot(v,Bq[k],axes=1);geom.append([old.base.shape_data(w)[0].min(),old.base.far_sets(w,2)[0].min()])
        d=old.base.diameter_pairs((WB[0]+np.tensordot(v,Bq[0],axes=1))[:,0],3)[1]
        ma=old.base.macro([u+np.tensordot(v,z,axes=1) for u,z in zip(marks,dmark)],par.m.base.weights);a=np.array(spec);b=np.array(geom)
        return dict(coeff=v.tolist(),log=float(a[:,0].max()),relative=float(a[:,1].max()),rms=float(np.sqrt(a[:,2].mean())),D=float(d),focal=float(b[:,0].min()),remote=float(b[:,1].min()),macro=float(ma))
    # Price spectral loads cheaply before doing actual two-foot checks. This
    # permits signed combinations; the final selection uses only true geometry.
    G=np.stack([L@w[:,1:3] for w in WM]);V=np.asarray([np.stack([L@s for s in d]) for d in Bp])
    def peak(v):
        T=G+np.einsum('j,tjpab->tpab',v,V);a=np.sum(T[:,:,0]*T[:,:,0],axis=-1);c=np.sum(T[:,:,1]*T[:,:,1],axis=-1);b=np.sum(T[:,:,0]*T[:,:,1],axis=-1);d=np.hypot((a-c)/2,b)
        return max(abs(np.log((a+c)/2+d)).max(),abs(np.log(np.maximum(1e-15,(a+c)/2-d))).max())
    from scipy.optimize import minimize
    opt=minimize(peak,np.zeros(3),method='Powell',bounds=[(-.045,.045)]*3,options={'xtol':2e-5,'ftol':2e-5,'maxiter':10})
    ww=opt.x;line=[audit(f*ww) for f in (0.,1.,.5,.25,.125,.0625,.03125,.015625,.0078125)]
    ok=[v for v in line if v['D']<=old.saved.DMAX and min(v['focal'],v['remote'])>=old.saved.R and v['macro']>=.3*old.saved.DMAX+.01]
    best=min(ok or [line[0]],key=lambda v:v['log'])
    out=dict(joint_elliptic_components=sig,source_run=48114503463,accepted_nonlinear_shape_steps=int(sum(q[0]>0 for q in steps)),
             max_training_Gauss=max(q['training'][5] for q in logs),max_held_projected_Gauss=max(q['held'][5] for q in logs),
             max_training_abs_k=max(q['training'][6] for q in logs),max_held_abs_k=max(q['held'][6] for q in logs),
             held_Codazzi_before=max(q['start'][1] for q in logs),held_Codazzi_after=max(q['held'][1] for q in logs),
             initial=line[0],chosen=best,seconds=time.monotonic()-st)
    np.savez_compressed('gauss-exact-elliptic-branches-and-their-physical-world-increments.npz',shape=np.asarray(sh),world=cs,time=ts,phase_shared_sign=sg,selected_world_coeff=best['coeff'])
    Path('five-simultaneous-elliptic-branches-focal-constraints-and-physical-returns.json').write_text(json.dumps(dict(summary=out,shapes=logs,world_trials=line)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
