"""All three log-metric variations in a co-moving orthonormal target frame, with independent shape, registration and target controls."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import hstack,vstack,csr_matrix,diags,triu
from scipy.sparse.linalg import LinearOperator,cg
from scipy.linalg import qr
import osqp
import geometry as E
import joint_all as old
import physical_periods as phys

def interleave(cols):
    n=cols[0].shape[1];d=len(cols)
    order=np.arange(n*d).reshape(d,n).T.ravel()
    return hstack(cols,format='csr')[:,order]

def scaled(A,v):
    return A.multiply(v[:,None]).tocsr()

def bilinear(m,g,common,d,f):
    k=np.einsum('pij,pj->pi',m.K,d);l=np.einsum('pij,pj->pi',m.K,f)
    h=np.einsum('pij,pj->pi',m.inv,k);j=np.einsum('pij,pj->pi',m.inv,l)
    u=np.einsum('pi,pia->pa',d,m.Ty);v=np.einsum('pi,pia->pa',f,m.Ty)
    A=scaled(m.local.b[1],h[:,0])+scaled(m.local.b[2],h[:,1])
    B=scaled(m.local.b[1],j[:,0])+scaled(m.local.b[2],j[:,1])
    world=interleave([scaled(A,v[:,a])+scaled(B,u[:,a]) for a in range(3)])
    a=np.einsum('pa,pija,pj->pi',v,m.H,k)+np.einsum('pa,pija,pj->pi',u,m.H,l)
    av=np.einsum('pia,pa->pi',m.T,v);au=np.einsum('pia,pa->pi',m.T,u)
    grad1=scaled(g.b[1],d[:,0])+scaled(g.b[2],d[:,1])
    grad2=scaled(g.b[1],f[:,0])+scaled(g.b[2],f[:,1])
    chart=interleave([scaled(g.b[0],a[:,i])+scaled(grad1,av[:,i])+scaled(grad2,au[:,i]) for i in range(2)])
    z=np.einsum('pji,pj->pi',common.L,d);w=np.einsum('pji,pj->pi',common.L,f)
    components=[z[:,0]*w[:,0],z[:,0]*w[:,1]+z[:,1]*w[:,0],z[:,1]*w[:,1]]
    target=interleave([scaled(g.b[0],v0) for v0 in components])
    return hstack([world,chart],format='csr'),target

def log_rows(batch):
    matrices=[];r=[];tags=[]
    for it,t in enumerate(batch.t):
        m=batch.st[it];eig=np.exp(batch.spect[it]);d=batch.dv[it];w=E.hats(t)
        first=len(r);phase=[]
        for a,b in ((0,0),(0,1),(1,1)):
            A,B=bilinear(m,batch.mat,batch.common,d[:,:,a],d[:,:,b])
            if a==b:
                fac=1/eig[:,a]
                r.append(batch.spect[it,:,a])
            else:
                diff=(eig[:,1]-eig[:,0])/eig[:,0]
                fac=np.empty_like(diff);nz=abs(diff)>1e-8
                fac[nz]=np.log1p(diff[nz])/(diff[nz]*eig[nz,0])
                fac[~nz]=(1-.5*diff[~nz]+diff[~nz]**2/3)/eig[~nz,0]
                fac*=np.sqrt(2.);r.append(np.zeros_like(diff))
            A=scaled(A,fac);B=scaled(B,-.5*(eig[:,a]+eig[:,b])*fac)
            shape=A.shape
            phase.append(hstack([A*float(k) if k else csr_matrix(shape) for k in w]+[B],format='csr'))
        matrices.extend(phase)
    J=vstack(matrices,format='csr');J.eliminate_zeros()
    return J,np.concatenate(r)

def frechet_test(B,C,h,J):
    rng=np.random.default_rng(681);v=rng.normal(size=E.NTOTAL)
    v[E.NW:E.K]=0
    dc=v[:E.NK*E.K].reshape(E.NK,E.K);dh=v[E.NK*E.K:]
    n=len(B.mat.y);it=len(B.t)//2;t=B.t[it];p=47
    D=B.dv[it][p];z=(J@v).reshape(len(B.t),3,n)[it,:,p];out=[]
    for step in (8e-7,2e-7):
        vals=[]
        for sign in (-1,1):
            G=E.Registered(B.w,t,E.hats(t)@(C+sign*step*dc),B.mat).G[p]
            g=E.Common(B.w,B.mat,h+sign*step*dh).G[p];y,V=np.linalg.eigh(D.T@g@D)
            Q=(V*(1/np.sqrt(y)))@V.T;y,V=np.linalg.eigh(Q@(D.T@G@D)@Q)
            L=(V*np.log(y))@V.T
            vals.append(np.array([L[0,0],np.sqrt(2)*L[0,1],L[1,1]]))
        fd=(vals[1]-vals[0])/(2*step)
        out.append(float(np.max(abs(fd-z))))
    if min(out)>1e-5:raise ArithmeticError('full material log rotation and metric derivative '+str(out))
    return out

def objective_rows(B,H,J):
    ts=len(B.t);n=len(B.mat.y)
    A,b=B.fixed(0);A=np.stack(A);b=np.asarray(b);ids=set()
    for p in range(n):
        for k in (0,1):
            i=np.argmax(abs(B.spect[:,p,k]));ids.add((int(i),p,k))
    for it in range(ts):
        for p in np.argsort(abs(B.spect[it]).max(1))[-20:]:ids.add((it,int(p),int(np.argmax(abs(B.spect[it,p])))))
    sel=sorted(ids)
    idx=np.array([(3*i+2*k)*n+p for i,p,k in sel])
    vals=np.array([B.spect[i,p,k] for i,p,k in sel])
    M=scaled(J[idx],np.sign(vals))
    ii=np.unravel_index(np.argsort(abs(H.spect).ravel())[-85:],H.spect.shape)
    hr=[];hv=[]
    for i,p,k in zip(*ii):
        x=H.spect[i,p,k];hr.append(np.sign(x)*H.row(int(i),int(p),int(k)));hv.append(abs(x))
    return A,b,vstack([M,csr_matrix(hr)],format='csr'),np.r_[abs(vals),hv]

def direction(B,H,C,h,trust,do_test):
    J,r=log_rows(B);den=len(B.mat.y)*len(B.t)
    tests=frechet_test(B,C,h,J) if do_test else []
    reg=old.regular()[:-1,:-1].tocsr();reg=reg+reg.T-diags(reg.diagonal())
    reg=reg*.09+diags(np.full(E.NTOTAL,.0005))
    diag=np.asarray(J.power(2).sum(0)).ravel()/den+reg.diagonal()
    active=np.ones(E.NTOTAL);active[E.NW:E.K]=0
    def hv(x):
        v=active*x
        return active*(J.T@(J@v)/den+reg@v)+(1-active)*x
    grad=active*(J.T@r)/den
    retained=[];ctr=[0]
    def retain(v):retained.append(active*np.asarray(v).ravel())
    def track(x):
        ctr[0]+=1
        if ctr[0] in (1,2,4,7,12,20,34,55,80,110):retain(x.copy())
    op=LinearOperator((E.NTOTAL,E.NTOTAL),matvec=hv,dtype=float)
    pc=LinearOperator(op.shape,matvec=lambda x:x/diag,dtype=float)
    v,status=cg(op,-grad,M=pc,rtol=5e-4,atol=1e-8,maxiter=125,callback=track)
    retain(v);A,b,M,w=objective_rows(B,H,J)
    scale=np.minimum(1.,.9*trust/max(1e-9,abs(v).max()))
    # Add known geometric and physical-period directions omitted by a pure least-squares search.
    for i in np.argsort(A@(scale*v)-b)[-65:]:retain(A[i]/diag)
    for i in np.argsort(w+M@(scale*v))[-90:]:retain(M.getrow(i).toarray().ravel()/diag)
    for t,z in zip(B.t,B.inv_rows):
        for row in z:retain(old.ext(t,np.r_[row,np.zeros(E.NR)])/diag)
    for k in range(E.NK):
        for start,stop in ((k*E.K,k*E.K+E.NW),(k*E.K+E.NW,(k+1)*E.K)):
            q=np.zeros(E.NTOTAL);q[start:stop]=v[start:stop];retain(q)
    pool=np.column_stack(retained);norm=np.linalg.norm(pool,axis=0);pool=pool[:,norm>1e-12]/norm[norm>1e-12]
    P,U,ordering=qr(pool,mode='economic',pivoting=True)
    rank=int(np.sum(abs(np.diag(U))>2e-7));P=P[:,:rank];P[E.NW:E.K]=0
    Y=J@P;K=Y.T@Y/den+P.T@(reg@P)
    l=np.r_[P.T@grad,.50]
    obj=csr_matrix(np.pad(K,((0,1),(0,1))))
    caps=np.r_[np.tile(np.r_[np.full(E.NW,trust),np.full(E.NR,.43*trust)],E.NK),np.full(3*E.NCTRL,2.9*trust)]
    # All original geometry, invariant, metric and coefficient inequalities stay in the reduced solve.
    coef=np.vstack([A@P,M@P,P,np.zeros((1,rank))])
    ep=np.r_[np.zeros(len(b)),-np.ones(len(w)),np.zeros(len(caps)),1.]
    T=csc(np.column_stack([coef,ep]));lo=np.r_[np.full(len(b)+len(w),-np.inf),-caps,0.]
    hi=np.r_[b,-w,caps,2.]
    solver=osqp.OSQP();solver.setup(P=triu(obj,format='csc'),q=l,A=T,l=lo,u=hi,eps_abs=1e-5,eps_rel=1e-5,
                                     max_iter=13000,polishing=False,adaptive_rho=True,verbose=False)
    o=solver.solve();rec=dict(reduced_rank=rank,least_squares_cg=int(status),iterations=ctr[0],rows=J.shape[0],
                              jacobian_nnz=J.nnz,fd=tests,status=o.info.status,qp_iterations=int(o.info.iter))
    if o.x is None or o.info.status_val not in (1,2,7) or not np.isfinite(o.x).all():return None,None,rec
    d=P@o.x[:-1];rec['model_peak']=float(o.x[-1]);rec['predicted_full_square']=float(np.linalg.norm(r+J@d)**2/den)
    return d[:E.NK*E.K].reshape(E.NK,E.K),d[E.NK*E.K:],rec

def csc(a):return csr_matrix(a).tocsc()
def main():
    out=Path('world');out.mkdir(exist_ok=True);E.Raw=phys.BudgetRaw;world=E.World(Path('previous'))
    saved=np.load(Path('previous')/'actual-diameter-torus-shape-registration-and-target.npz')
    C=saved['controls'].copy();h=saved['common_controls'].copy();ts=np.linspace(0,1,11);ht=np.linspace(0,1,27)
    ag=(E.grid(21,27,.182),E.grid(63,71,.227),E.grid(35,39,.183))
    bg=(E.grid(31,41,.331),E.grid(83,93,.389),E.grid(45,53,.287))
    B=phys.BudgetBatch(world,C,h,ts,*ag,True);H=phys.BudgetBatch(world,C,h,ht,*bg)
    report=dict(initial=H.info,accepted=[],attempts=[])
    def save():
        (out/'true-full-symmetric-log-gram-jacobian-and-geometry.json').write_text(json.dumps(report,indent=1))
        np.savez_compressed(out/'latest-complete-log-metric-torus-fields.npz',controls=C,common_controls=h)
    save();trust=.021
    print('true complete symmetric log tensor initial field',H.info,flush=True)
    for k in range(7):
        d,e,rec=direction(B,H,C,h,trust,k==0);attempts=[]
        print('three-component co-moving log Gauss Newton',k,rec,flush=True)
        accepted=False
        if d is not None:
            for a in (1.,.6,.35,.2,.1,.05,.025):
                cc=C+a*d;ch=h+a*e
                if E.chart_bound(cc)>.64 or E.target_bound(ch)<.38:attempts.append([a,'chart or SPD']);continue
                Z=phys.BudgetBatch(world,cc,ch,ht,*bg);s=Z.info
                if s['D1']-Z.cap<.077 or s['focal']>.9995 or s['ball']< -1e-8 or min(s['macro_cap'])<.301:
                    attempts.append([a,'physical',s['focal'],s['ball'],s['macro_cap']]);continue
                if np.any(Z.band>np.maximum(H.band*(1-.012*a),.00023)+5e-6):
                    attempts.append([a,'invariants',Z.band.tolist()]);continue
                if s['log']>=H.info['log']-8e-7 or s['rms']>=H.info['rms']-1e-7:
                    attempts.append([a,'true tensor',s['log'],s['rms']]);continue
                h,C,H=ch,cc,Z;B=phys.BudgetBatch(world,C,h,ts,*ag,True);accepted=True
                report['accepted'].append(dict(k=k,a=a,model=rec,held=s))
                print('new complete log and geometry step',k,a,s,flush=True);break
        report['attempts'].append(dict(model=rec,trials=attempts));save()
        if not accepted:trust*=.55
        if trust<.002:break
    end=phys.BudgetBatch(world,C,h,np.linspace(0,1,65),E.grid(45,53,.291),E.grid(101,109,.147),E.grid(59,69,.241))
    report['final']=end.info;save()
    print('independent complete 65-time full-log cost',end.info,flush=True)
if __name__=='__main__':main()
