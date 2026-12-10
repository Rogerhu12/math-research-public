"""Move four independent opposite pairs of true physical centers; recover a positive smooth material clock on the selected cap."""
import hashlib,json,sys,math
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.special import comb
from flint import arb,ctx
from r940_raise_actual_convex_ridges_on_the_whole_flux_closed_chiral_cap_by_marked_disk_energy_and_directed_spatial_support import check_gap,prepare,price,fib
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import witnesses,certify,fem,ar
def opposite(A):return np.vstack((A,A*np.array([-1,-1,1])))
def energy_grad(X,m,Q,T,Z):
    F=m['faces'];H,U=fem(X,F,T);ev,V=eigh(H,Z)
    E=X[F[:,1:]]-X[F[:,:1]];G=E@E.transpose(0,2,1);gi=np.linalg.inv(G);area=.5*np.sqrt(np.linalg.det(G))
    loads=[]
    for j in [0,1,-2,-1]:
        f=U@V[:,j];D=f[F[:,1:]]-f[F[:,:1]];p=np.einsum('fij,fj->fi',gi,D)
        M=area[:,None,None]*(.5*np.sum(p*D,axis=1)[:,None,None]*gi-p[:,:,None]*p[:,None,:])
        dy=2*M@E;L=np.zeros_like(X)
        np.add.at(L,F[:,0],-dy.sum(axis=1));np.add.at(L,F[:,1],dy[:,0]);np.add.at(L,F[:,2],dy[:,1]);L[:len(T)]=0
        loads.append(np.sum(L*m['w'],axis=1)/ev[j]*(1 if j<0 else -1))
    return np.array([-np.log(ev[0]),-np.log(ev[1]),np.log(ev[-2]),np.log(ev[-1])]),np.array(loads)
def posmap(Q,C):
    n=len(C)-1;k=np.arange(n+1);xx=(Q+1)/2;P=[comb(n,k)*v**k*(1-v)**(n-k) for v in (xx[:,0,None],xx[:,1,None])]
    b=np.einsum('ni,nj->nij',*P).reshape(len(Q),-1);D=(1-np.sum(Q**2,axis=1))[:,None]*b;return D
def mapped_gram(X,F,Q):
    d=Q[F[:,1:]]-Q[F[:,:1]];det=np.linalg.det(d);sg=np.sign(np.median(det))
    if np.min(sg*det)<=0:return dict(valid=False,oriented_det_min=float(np.min(sg*det)))
    A=np.linalg.solve(d,X[F[:,1:]]-X[F[:,:1]]);mid=Q[F].mean(axis=1);r=np.linalg.norm(mid,axis=1);v=mid/np.maximum(r[:,None],1e-14);W=np.stack((v,np.c_[-v[:,1],v[:,0]]),axis=1);D=W@A;G=D@D.transpose(0,2,1)
    nodes=np.linspace(0,1,33);K=np.exp(-.5*((r[:,None]-nodes)/.025)**2)*abs(det)[:,None];means=np.einsum('iu,ijk->ujk',K,G)/K.sum(axis=0)[:,None,None]
    means[0]=np.eye(2)*np.trace(means[0])/2
    z=np.minimum(r,1)*32;i=np.minimum(z.astype(int),31);v=(z-i)[:,None,None];H=(1-v)*means[i]+v*means[i+1]
    tr=np.trace(np.linalg.solve(H,G),axis1=1,axis2=2);dd=np.linalg.det(G)/np.linalg.det(H);dr=np.sqrt(np.maximum(0,tr*tr-4*dd));ev=(tr+dr)/2
    return dict(valid=True,lo=float((dd/ev).min()),hi=float(ev.max()),score=float(max(np.log(ev.max()),-np.log((dd/ev).min()))))
def main():
    ctx.prec=160;cfg=json.loads(Path(sys.argv[1]).read_text());where=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    f=next(where.rglob('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz'));parent=next(where.rglob('actual-physical-convex-ridge-on-the-zero-period-positive-chiral-cap.npz'))
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['polygon'] and hashlib.sha256(parent.read_bytes()).hexdigest()==cfg['seed'];z=np.load(f);g={k:z[k] for k in z.files};O=g['O'];Y=g['Y'].mean(axis=2)
    rr=json.loads(next(where.rglob('flux-closed-center-polygon.json')).read_text());g['minimum_colatitude']=np.arctan2(rr['horizontal_chord'],1.410+abs(float(O[2])))
    P=np.load(parent);A=P['centers'][:4].copy();tau=float(P['tau']);eps=float(P['epsilon']);m,Q,T,Z=prepare(g,[20,64,9]);w=m['w'];n=len(T)
    N=np.concatenate((fib(2900),g['lanes'][::12,1].mean(axis=2)));N/=np.linalg.norm(N,axis=1)[:,None]
    den=w@N.T;den=np.where(den>1e-13,den,1e-30);Odot=N@O;h0=.30+(N@Y.T).max(axis=1)
    def evaluate(A):
        C=opposite(A);logs=N@C.T;top=logs.max(axis=1);e=np.exp((logs-top[:,None])/tau);weight=e/e.sum(axis=1)[:,None];hD=.30+top+tau*np.log(e.mean(axis=1));u=np.clip((hD-h0)/eps,0,1)
        hp=u**3*(10+u*(-15+6*u));soft=eps*(2.5*u**4-3*u**5+u**6)+np.maximum(0,hD-h0-eps)
        ray=(h0+soft-Odot)[None,:]/den;ix=ray.argmin(axis=1);row=np.arange(len(w));X=O+ray[row,ix,None]*w;X[:n]=g['X'][m['rimids']].mean(axis=2)
        val,load=energy_grad(X,m,Q,T,Z);wi=weight[ix];jac=(wi[:,:4,None]*N[ix,None,:]+wi[:,4:,None]*N[ix,None,:]*[-1,-1,1])*((hp[ix]/den[row,ix])[:,None,None])
        return val,load@jac.reshape(len(w),12)
    val,grad=evaluate(A);hist=[];rad=.10
    for it in range(cfg['steps']):
        # All actual size and contact constraints are evaluated after every proposal.
        # Near-active conservative affine constraints preserve movement along contact faces.
        rows=[list(v)+[-1.] for v in grad];rhs=list(-val)
        for i,x in enumerate(A):
            a=np.zeros(12);a[3*i:3*i+3]=x/np.linalg.norm(x);rows.append(list(a)+[0.]);rhs.append(1.1094-np.linalg.norm(x))
            lan=g['lanes'];y=lan[:,0].mean(axis=2);v=lan[:,1].mean(axis=2)
            for sig in [np.ones(3),np.array([-1,-1,1])]:
                margin=((y-x*sig)*v).sum(axis=1);worst=np.argsort(margin)[:48:4]
                for j in worst:
                    a=np.zeros(12);a[3*i:3*i+3]=sig*v[j];rows.append(list(a)+[0.]);rhs.append(margin[j]-.00035)
        lp=linprog(np.r_[np.zeros(12),1.],A_ub=np.array(rows),b_ub=np.array(rhs),bounds=[(-rad,rad)]*12+[(None,None)],method='highs')
        if not lp.success:rad*=.45;continue
        accepted=False
        for frac in [1,.5,.25,.125,.0625,.03125,.015625,.0078125]:
            B=A+frac*lp.x[:12].reshape(4,3);C=opposite(B)
            if np.min(B[:,2])<.05 or np.max(np.linalg.norm(B,axis=1))>1.10947 or check_gap(g['lanes'],C)<=2*eps:continue
            v,gg=evaluate(B)
            if v.max()<val.max()-1e-9:
                A=B;val=v;grad=gg;accepted=True;hist.append([it,frac,float(val.max())]);break
        if not accepted:rad*=.5
        if rad<.00015:break
    C=opposite(A);gap=check_gap(g['lanes'],C);assert gap>2*eps
    gg=dict(g);gg['Y']=np.concatenate((g['Y'],np.stack((C,C),axis=2)));gg['rho_inner']=min(float(g['rho_inner']),.30-tau*np.log(8))-eps-1e-12
    gg['rho_outer']=max(.30,float(g['rho_outer']))+1e-12;reports=[];layers=[]
    for grid in cfg['meshes']:
        m,Q,T,Z=prepare(g,grid);n=len(T);w=m['w'];ii,aa,norm=witnesses(gg['Y'].mean(axis=2),O,w,(gg['rho_inner']+gg['rho_outer'])/2);lo,hi,wn=certify(gg,w,ii,aa,norm);X=O+(.5*(lo+hi))[:,None]*wn;X[:n]=g['X'][m['rimids']].mean(axis=2)
        results=price(X,m,Q,T,Z,True);_,harm=fem(X,m['faces'],np.sqrt(np.pi)*T[:,:2]);F=m['faces'];before=mapped_gram(X,F,Q)
        if not layers:
            for step in range(32):
                ndeg=7;empty=np.zeros((ndeg+1,ndeg+1,2));D=posmap(Q,empty);c=np.linalg.lstsq(np.vstack((D,.02*np.eye(D.shape[1]))),np.vstack((harm-Q,np.zeros((D.shape[1],2)))),rcond=1e-11)[0].reshape(empty.shape)
                mag=np.linalg.norm(c,axis=2).max();ds=[ndeg/2*np.linalg.norm(np.diff(c,axis=d),axis=2).max() for d in [0,1]]
                lip=np.hypot(2*mag+ds[0],2*mag+ds[1])+1e-12;c*=min(1,.78/lip)
                current=mapped_gram(X,F,Q);old=np.linalg.norm(harm-Q);chosen=False
                for frac in [1,.5,.25,.125,.0625]:
                    update=frac*(D@c.reshape(-1,2));q=Q+update;b=mapped_gram(X,F,q)
                    if b.get('valid') and b['score']<current['score']-1e-6 and np.linalg.norm(harm-q)<old:
                        layers.append(frac*c);Q=q;chosen=True;break
                if not chosen:break
        else:
            for c in layers:Q+=posmap(Q,c)@c.reshape(-1,2)
        after=mapped_gram(X,F,Q);results.update(grid=grid,width=float((hi-lo).max()),free_radial_before=before,free_radial_after=after,harmonic_chart=mapped_gram(X,F,harm));reports.append(results)
        np.savez_compressed(out/f'actual-free-ridge-and-material-{grid[1]}.npz',X=X,lo=lo,hi=hi,Q=Q,F=F,mark=m['angle'],harmonic=harm)
    dst=out/'actual-optimized-eight-center-ridge-and-composed-positive-clock.npz'
    np.savez_compressed(dst,centers=C,layers=np.array(layers),tau=tau,epsilon=eps,parent=cfg['seed'],polygon=cfg['polygon'])
    ans=dict(physical_steps=len(hist),history=hist,contact_gap=gap,center_radius=float(np.linalg.norm(C,axis=1).max()+.3+1e-12),altitude=[float(A[:,2].min()),float(A[:,2].max())],registered_layers=len(layers),meshes=reports,sha=hashlib.sha256(dst.read_bytes()).hexdigest())
    print(json.dumps(ans),flush=True);(out/'whole-new-free-ridge-and-positive-clock.json').write_text(json.dumps(ans))
if __name__=='__main__':main()
