"""Independent spatial corrections on each saved two-point frame, penalizing the genuine focal and contact failures."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import solve_triangular
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import entire


def mult(B,w):
    return B.multiply(np.asarray(w)[:,None]).tocsr()


def weighted_vectors(rows,vectors):
    return sparse.hstack([sum((mult(A,V[:,j]) for A,V in zip(rows,vectors)),start=sparse.csr_matrix(rows[0].shape))
                          for j in range(3)],format='csr')


def picked(value,n,mesh):
    # Take each spatial sector's worst value before filling remaining active slots.
    cell=np.repeat(np.linspace(0,8,mesh.nx,endpoint=False).astype(int),mesh.nu)*8+np.tile(np.arange(mesh.nu)*8//mesh.nu,mesh.nx)
    got=[]
    for j in np.unique(cell):
        jj=np.flatnonzero(cell==j);got.append(int(jj[np.argmax(value[jj])]))
    return np.unique(np.r_[got,np.argpartition(value,-min(n,len(value)))[-min(n,len(value)):]])


def basic(jet,mesh):
    X,P,Q,xx,xu,uu=jet.transpose(1,0,2);T=np.stack([P,Q],axis=-1);H=np.stack([xx,xu,uu],axis=1)
    D=np.stack([P/mesh.h[:,None],Q/mesh.p[:,None]],axis=-1)
    G=T.swapaxes(1,2)@T;Grel=D.swapaxes(1,2)@D-np.eye(2)
    cr=np.cross(Q,P);sn=np.linalg.norm(cr,axis=1);N=cr/sn[:,None]
    l,m,n=np.einsum('nki,ni->nk',H,N).T
    II=np.stack([l,m,m,n],axis=-1).reshape(-1,2,2)
    L=np.linalg.cholesky(G);W=np.linalg.inv(L)
    k,v=np.linalg.eigh(W@II@W.swapaxes(1,2));v=W.swapaxes(1,2)@v
    e,U=np.linalg.eigh(Grel);return X,T,H,N,G,D,k,v,e,U


def bands(source,c,mesh,static,r,take,columns,probe=False):
    dat=source+np.stack([b@c for b in mesh.B],axis=1)
    X,T,H,N,G,D,k,v,e,U=basic(dat,mesh)
    top=np.max(abs(e),axis=1);bend=np.max(abs(k),axis=1)*r-1.
    I=np.linalg.inv(G);P0=X;N0=N;X=np.vstack([X,static[0]]);N=np.vstack([N,static[1]])
    total=len(X);tr=cKDTree(X);tgt=[];sg=[];src=[];qc=[]
    for sign in [1.,-1.]:
        # Drop the identity pair. One ordered nearest target from the entire closed cloud suffices to find the peak.
        d,j=tr.query(X+sign*r*N,k=2)
        sel=(j[:,0]==np.arange(len(X))).astype(int);jj=j[np.arange(len(X)),sel];d=d[np.arange(len(X)),sel]
        val=(r*r-d*d)/r**2
        cut=np.argpartition(val,-take)[-take:]
        src.extend(cut);tgt.extend(jj[cut]);sg.extend([sign]*len(cut));qc.extend(val[cut])
    src=np.array(src);tgt=np.array(tgt);sg=np.array(sg);qc=np.array(qc)
    stat=np.array([top.max(),max(0.,bend.max()),max(0.,qc.max())]);data=dict(gram=stat[0],kmax=np.max(abs(k)),ball_squared=stat[2])
    if not columns:return stat,data,dat
    blocks=[];rhs=[];owner=[];checks=[]
    if probe:
        zz=np.sin(.37+np.arange(c.size).reshape(c.shape)*.207)
        dd=np.stack([q@zz for q in mesh.B],axis=1);eps=3e-7
        both=[basic(dat+sign*eps*dd,mesh) for sign in [-1,1]]
    def add(mat,v,group):
        blocks.append(mat);rhs.extend(-v);owner.extend([group]*len(v))
    for a in range(2):
        idx=picked(abs(e[:,a]),take,mesh);ray=U[idx,:,a];sign=np.sign(e[idx,a]);sign[sign==0]=1.
        dv=(D[idx]@ray[:,:,None]).squeeze(-1)
        add(weighted_vectors([mesh.D[0][idx],mesh.D[1][idx]],
                  [2*(sign*ray[:,0])[:,None]*dv,2*(sign*ray[:,1])[:,None]*dv]),abs(e[idx,a]),0)
        if probe:
            vals=[sign*(np.linalg.norm((z[5][idx]@ray[:,:,None]).squeeze(-1),axis=1)**2-1) for z in both]
            checks.extend((vals[1]-vals[0])/(2*eps))
        idx=picked(abs(k[:,a]),take,mesh);u=v[idx,:,a];u0,u1=u.T
        hh=H[idx,0]*u0[:,None]**2+2*H[idx,1]*(u0*u1)[:,None]+H[idx,2]*u1[:,None]**2
        par=(I[idx]@T[idx].swapaxes(1,2)@hh[:,:,None]).squeeze(-1)
        d=(T[idx]@u[:,:,None]).squeeze(-1);kk=k[idx,a];sign=np.where(kk>=0.,r,-r)
        vec=[-N0[idx]*par[:,0,None]-2*(kk*u0)[:,None]*d,-N0[idx]*par[:,1,None]-2*(kk*u1)[:,None]*d,
             N0[idx]*u0[:,None]**2,2*N0[idx]*(u0*u1)[:,None],N0[idx]*u1[:,None]**2]
        add(weighted_vectors([w[idx] for w in mesh.B[1:]], [z*sign[:,None] for z in vec]),abs(kk)*r-1,1)
        if probe:
            vals=[]
            for z in both:
                hh=z[2][idx,0]*u0[:,None]**2+2*z[2][idx,1]*(u0*u1)[:,None]+z[2][idx,2]*u1[:,None]**2
                vals.append(sign*np.sum(z[3][idx]*hh,axis=1)/np.linalg.norm((z[1][idx]@u[:,:,None]).squeeze(-1),axis=1)**2)
            checks.extend((vals[1]-vals[0])/(2*eps))
    Z=sparse.csr_matrix((len(static[0]),mesh.B[0].shape[1]))
    B=[sparse.vstack([z,Z],format='csr') for z in mesh.B[:3]]
    tangent=np.concatenate([I@T.swapaxes(1,2),np.zeros((len(static[0]),2,3))],axis=0)
    chord=X[tgt]-X[src];proj=(tangent[src]@chord[:,:,None]).squeeze(-1)
    V=2*(sg[:,None]*r*N[src]-chord)/r**2
    add(weighted_vectors([B[0][tgt]-B[0][src],B[1][src],B[2][src]],
         [V,-2*(sg*proj[:,0]/r)[:,None]*N[src],-2*(sg*proj[:,1]/r)[:,None]*N[src]]),qc,2)
    J=sparse.vstack(blocks,format='csr');S=sparse.coo_matrix((-np.ones(len(owner)),(np.arange(len(owner)),owner)),shape=(len(owner),3))
    if probe:
        vals=[]
        for z in both:
            y=np.vstack([z[0],static[0]]);n=np.vstack([z[3],static[1]])
            d=y[tgt]-y[src]
            vals.append(2*sg*np.sum(n[src]*d,axis=1)/r-np.sum(d*d,axis=1)/r**2)
        checks.extend((vals[1]-vals[0])/(2*eps))
        exact=J@zz.T.ravel();err=np.max(abs(exact-np.asarray(checks))/(1+abs(exact)))
        print('TRUE_FIXED_RAY_AND_BOTH_PAIR_DIFFERENTIALS',float(err),flush=True)
        if err>2e-4:raise ValueError(('fixed physical derivative',err))
    return stat,data,dat,sparse.hstack([J,S],format='csr'),np.asarray(rhs)


def scalar(v,s):
    return float(np.sum(v/s))


def run(cfg,old,out):
    out.mkdir(parents=True,exist_ok=True)
    base=entire.Body(cfg['old']);par=dict(cfg['old'],modes=cfg['modes'],radial_knots=cfg['radial_knots'])
    o=entire.Body(par);work=o.layout(cfg['work_gauss'],cfg['work_angles'],.231)
    hold=o.layout(cfg['held_gauss'],cfg['held_angles'],.777);static=entire.complements(o,cfg['held_angles'])
    basework=entire.Mesh(base,work.x,work.u);baseheld=entire.Mesh(base,hold.x,hold.u)
    hard=o.hard();E=sparse.vstack([h.B[0] for h in hard],format='csr')
    EQ=sparse.hstack([sparse.block_diag([E]*3,format='csr'),sparse.csr_matrix((6,3))],format='csr')
    r=cfg['old']['ball_radius'];take=cfg['active'];reports=[]
    for t in cfg['times']:
        f=np.load(next(old.rglob(f'actual-two-points-frame-{t:.8f}.npz')))
        original=f['coeff'];sw=basework.evaluate(original);sh=baseheld.evaluate(original);c=np.zeros((o.n,3))
        initial=full0=None;steps=[];fd=None
        for it in range(cfg['iterations']):
            a,data,dat,J,b=bands(sw,c,work,static,r,take,True,probe=(it==0))
            hh,dh,_=bands(sh,c,hold,static,r,take,False)
            if initial is None:initial=np.maximum(a,hh);full0=[data,dh]
            floor=np.array([max(t*.025,1.e-6),.012,.007])
            weights=np.maximum(initial,floor)*np.array([1.,1.,.80])
            p=np.r_[np.zeros(c.size),1/weights];tau=cfg['trust']*min(1.,max(.003,t*8))
            # Correct the two actual points exactly, including during all subsequent line searches.
            upper=np.maximum(a,np.maximum(floor*1.35,hh))+.005*weights
            sol=linprog(p,A_ub=J,b_ub=b,A_eq=EQ,b_eq=np.zeros(6),
                  bounds=[(-tau,tau)]*c.size+[(0,float(v)) for v in upper],method='highs',
                  options={'dual_feasibility_tolerance':2e-8,'primal_feasibility_tolerance':2e-8})
            if not sol.success:steps.append(dict(lp=sol.message));break
            delta=sol.x[:-3].reshape(3,-1).T;cost=scalar(np.maximum(a,hh),weights);opts=[]
            for scale in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125]:
                cc=c+scale*delta
                try:
                    nw,wd,_=bands(sw,cc,work,static,r,take,False)
                    nh,hd,_=bands(sh,cc,hold,static,r,take,False)
                except np.linalg.LinAlgError:continue
                score=scalar(np.maximum(nw,nh),weights)
                if score<cost*(1-2e-5):opts.append((score,scale,cc,wd,hd))
            if not opts:steps.append(dict(lp=sol.message,finite_step=0));break
            score,am,c,g,h=min(opts,key=lambda v:v[0])
            steps.append(dict(lp=sol.message,finite_step=am,score=score,work=g,held=h,
                              fixed_points=float(np.max(abs(E@c)))))
        w,wd,WX=bands(sw,c,work,static,r,take,False);h,hd,HX=bands(sh,c,hold,static,r,take,False)
        end=dict(t=t,before=full0,after=[wd,hd],steps=steps,points=float(np.max(abs(E@c))))
        reports.append(end);print('ACTUAL_CLOSED_CONTACT_STEP',json.dumps(end),flush=True)
        np.savez_compressed(out/f'joint-curvature-metric-two-mark-frame-{t:.8f}.npz',
            old_coeff=original,coeff=c,x0=work.x,u0=work.u,x1=hold.x,u1=hold.u,actual0=WX,actual1=HX)
        (out/'true-bend-and-contact-response.json').write_text(json.dumps(reports,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
