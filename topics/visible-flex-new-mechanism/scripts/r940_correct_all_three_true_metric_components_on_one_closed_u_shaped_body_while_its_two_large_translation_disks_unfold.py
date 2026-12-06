"""Joint physical and fixed-material correction of the same two moving translation disks.
The primitive is an ambient field on actual initial XYZ.  Its tangent Jacobian is differentiated before fitting.
"""
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack,diags
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
import transport as tr
import body

def identity(x):
    return np.broadcast_to(np.eye(3),(len(x),3,3))
def norm(x):
    return np.linalg.norm(x,axis=-1)
def smooth(t):
    q=np.clip(t,0.,1.)
    return q**3*(10+q*(-15+6*q)),30*q*q*(1-q)**2
def safeguards(state):
    X,A,B,w,wy,D=state
    z=X[:,2]-body.HEIGHT
    d=D**2+z*z
    ratio=(z*z-D**2)/d
    dr=4*D*z/d**2
    gradD=np.column_stack((A['baseline'][3]*A['der'],B['baseline'][3]*B['der'],0*z))
    gr=dr[:,None]*(D[:,None]*np.array([0.,0.,1.])-z[:,None]*gradD)
    cx,cy=[body.planar_generator(k,e,r,al)[0] for k,e,r,al in [(3.3,body.X_SWITCH,body.K,1.),(1.,body.Y_SWITCH,body.BETA,body.EPS/body.BETA)]]
    ox,dx=smooth((abs(X[:,0])-cx)/.48);oy,dy=smooth((abs(X[:,1])-cy)/.48)
    go=np.column_stack((dx*np.sign(X[:,0])*(1-oy)/.48,dy*np.sign(X[:,1])*(1-ox)/.48,0*z))
    other=ox+oy-ox*oy
    nc,dnc=smooth((3.24-X[:,1])/.54);gn=np.column_stack((0*z,-dnc/.54,0*z))
    return [(v*nc,gv*nc[:,None]+v[:,None]*gn) for v,gv in ((ratio,gr),(other,go))]
def centers(spacing):
    xs=np.arange(0,2.7+.001,spacing);ys=np.arange(-2.15,3.31,spacing);zs=np.arange(0,4.7,spacing)
    return np.array(np.meshgrid(xs,ys,zs,indexing='ij')).reshape(3,-1).T
class Design:
    def __init__(self,X,axis,spacing):
        state=tr.active(X,.04,1.10)
        guards=safeguards(state)
        C=centers(spacing);nc=len(C);self.n=2*nc;self.shape=(len(X),self.n)
        self.blocks=[];self.values=[];self.spacing=spacing
        Xr=X.copy();Xr[:,2]-=body.HEIGHT
        rng=1.78*spacing
        tree=cKDTree(Xr)
        geometry=[]
        for sx,sz in ((1,1),(1,-1),(-1,1),(-1,-1)):
            sign=np.array([sx,1,sz]);D=C*sign
            lists=tree.query_ball_point(D,rng)
            i=np.concatenate([np.asarray(v,dtype=int) for v in lists])
            j=np.repeat(np.arange(nc),[len(v) for v in lists])
            # Mirror-plane centers occur only once in the orbit.
            keep=((C[j,0]!=0)|(sx==1))&((C[j,2]!=0)|(sz==1))
            i,j=i[keep],j[keep]
            diff=Xr[i]-D[j];r=norm(diff)/rng
            a=np.maximum(0.,1-r);v=a**4*(1+4*r);dv=-20*(a**3/rng**2)[:,None]*diff
            geometry.append((i,j,sign,v,dv))
        for d in range(3):
            I=[];J=[];Z=[];V=[]
            for g,(mask,dm) in enumerate(guards):
                for i,j,sign,v,dv in geometry:
                    # Odd components vanish identically for centers on their own mirror plane.
                    parity=((d!=0)|(C[j,0]!=0))&((d!=2)|(C[j,2]!=0))
                    ids=i[parity];js=j[parity]+g*nc;val=v[parity];dd=dv[parity]
                    tune=sign[d]
                    out=mask[ids]*val*tune
                    der=tune*(mask[ids,None]*dd+val[:,None]*dm[ids])
                    I.append(ids);J.append(js);V.append(out)
                    Z.append(np.einsum('ni,nik->nk',der,axis[ids]))
            i=np.concatenate(I);j=np.concatenate(J);vv=np.concatenate(V);zz=np.concatenate(Z)
            self.values.append(coo_matrix((vv,(i,j)),shape=self.shape).tocsr())
            self.blocks.append([coo_matrix((z,(i,j)),shape=self.shape).tocsr() for z in zz.T])
    def vector(self,c):
        return np.column_stack([b@t for b,t in zip(self.values,c)])
    def differential(self,c):
        return np.stack([np.column_stack([b@t for b in basis]) for basis,t in zip(self.blocks,c)],axis=1)
def coeffs(t):
    return np.array((1.,t,t*(1-t)))
def rowGram(U,V):
    return (np.sum(U[:,:,0]*V[:,:,0],axis=1),np.sum(U[:,:,1]*V[:,:,1],axis=1),
            np.sum(U[:,:,0]*V[:,:,1],axis=1))
def gram(P):
    return P.transpose(0,2,1)@P
def vector_gram(P,P0):
    e,f,b=rowGram(P,P);e0,f0,b0=rowGram(P0,P0)
    return np.concatenate((e-e0,f-f0,np.sqrt(2.)*(b-b0)))
def rows(basis,P):
    parts=[[],[],[]]
    for d in range(3):
        a,b=basis[d]
        parts[0].append(a.multiply((2*P[:,d,0])[:,None]))
        parts[1].append(b.multiply((2*P[:,d,1])[:,None]))
        parts[2].append(np.sqrt(2.)*(a.multiply(P[:,d,1,None])+b.multiply(P[:,d,0,None])))
    return vstack([hstack(v,format='csr') for v in parts],format='csr')
def price(P,P0):
    G0=gram(P0);difference=gram(P)-G0
    # Whiten the difference directly, including exact zero and repeated generalized eigenvalues.
    L=np.linalg.cholesky(G0)
    left=np.linalg.solve(L,difference)
    white=np.linalg.solve(L,left.transpose(0,2,1)).transpose(0,2,1)
    values=np.linalg.eigvalsh((white+white.transpose(0,2,1))/2)
    return np.max(abs(values),axis=1)
class Family:
    def __init__(self,X,F,spacing,times):
        self.X=X;self.F=F;self.times=times
        self.b=Design(X,F,spacing);self.state=tr.active(X,.04,1.10);self.base=[]
        for t in times:
            lam=max(.02,1.-.98*t);Y,M=tr.transform(self.state,lam,.2,True)
            self.base.append((Y,M@F))
    def all(self,C):
        d=[self.b.differential(c) for c in C];y=[self.b.vector(c) for c in C]
        return [(Y+sum(q*v for q,v in zip(coeffs(t),y)),P+sum(q*v for q,v in zip(coeffs(t),d))) for t,(Y,P) in zip(self.times,self.base)]
    def evaluate(self,C,fit=False):
        A=self.all(C);P0=A[0][1];allr=[];vals=[];J=[]
        if fit:J0=rows(self.b.blocks,P0)
        for t,(_,P) in zip(self.times[1:],A[1:]):
            vals.append(price(P,P0));r=vector_gram(P,P0)
            allr.append(r)
            if fit:
                j=rows(self.b.blocks,P)
                J.append(hstack([j-J0,t*j,(t*(1.-t))*j],format='csr'))
        return A,np.vstack(vals),np.concatenate(allr),vstack(J,format='csr') if fit else None
def lines(C):return (C[0],C[0]+C[1],C[0]+.5*C[1]+.25*C[2])
def workmask(X,spacing):
    q=np.where((X[:,0]>=-.07)&(X[:,2]>=body.HEIGHT-.07))[0]
    _,ii=np.unique(np.floor(X[q]/spacing),axis=0,return_index=True)
    return q[np.sort(ii)]
def fit(fam,mode,steps,out):
    b=fam.b;C=np.zeros((3,3,b.n));hist=[]
    for step in range(steps):
        A,pr,r,J=fam.evaluate(C,True);n=len(fam.X);factors=[]
        for p in pr:
            # Robust least squares still charges every material point, with additional emphasis on the high tail.
            f=np.minimum(2.8,.65+np.sqrt(p+.01)*.55)
            factors.extend((f,f,f))
        w=np.concatenate(factors);jw=J.multiply(w[:,None]).tocsr();rw=r*w
        col=np.sqrt(np.asarray(jw.power(2).sum(axis=0)).ravel()+.5)
        scales=np.repeat([.08 if mode else 0.,1.,.65],3*b.n)
        T=(scales/col)
        m=jw@diags(T);z=lsmr(m,-rw,damp=.085 if step<3 else .045,maxiter=145,atol=3.e-6,btol=3.e-6)
        delta=(z[0]*T).reshape(C.shape);passes=[]
        dx=max(norm(b.vector(v)).max() for v in lines(delta));factor=min(1.,.43/max(dx,1.e-12))
        prev=float(np.mean(rw**2))
        for level in range(7):
            a=factor*2**(-level);cand=C+a*delta
            if norm(b.vector(cand[0])).max()>.038:continue
            A1,p1,r1,_=fam.evaluate(cand);val=float(np.mean((r1*w)**2))
            if val<prev*(1-1.e-6):
                passes.append((val,a,p1,cand));break
        if not passes:break
        val,a,p1,C=passes[0]
        rec=dict(iteration=step,alpha=float(a),lsmr_stop=int(z[1]),lsmr_iterations=int(z[2]),
                 objective_before=prev,objective_after=val,work_peak=float(p1.max()),
                 work_q90=float(np.quantile(p1,.9)),initial_max_move=float(norm(b.vector(C[0])).max()))
        hist.append(rec);np.savez_compressed(out/f'accepted-{step+1:02}.npz',coeff=C)
        print('REAL_COMMON_METRIC_STEP',json.dumps(rec,separators=(',',':')),flush=True)
    return C,hist
def evaluate_world(X,N,C,spacing,times):
    y={t:[] for t in times};mats={t:[] for t in times}
    for i in range(0,len(X),3300):
        pts=X[i:i+3300];s=tr.active(pts,.04,1.10);b=Design(pts,identity(pts),spacing)
        V=[b.vector(c) for c in C];J=[b.differential(c) for c in C]
        for t in times:
            Y,M=tr.transform(s,max(.02,1-.98*t),.2,True);w=coeffs(t)
            y[t].append(Y+sum(q*v for q,v in zip(w,V)))
            mats[t].append(M+sum(q*v for q,v in zip(w,J)))
    return {t:(np.concatenate(y[t]),np.concatenate(mats[t])) for t in times}
def pair_stats(Y,N,r=.985):
    tree=cKDTree(Y);bad=[]
    for sign in (-1.,1.):
        d,ids=tree.query(Y+sign*r*N);q=np.argmin(d)
        bad.append(dict(point=int(q),other=int(ids[q]),sphere_gap=float(np.min(d*d-r*r))))
    return bad
def audit(path,mode,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    raw=np.load(path);X=raw['X'].astype(float);T=raw['faces'].astype(int);N=raw['N']
    F=tr.frame(N);spacing=(.78,.69)[mode];work=workmask(X,(.152,.146)[mode])
    wt=[0.,.20,.46,.76,1.];fam=Family(X[work],F[work],spacing,wt)
    C,hist=fit(fam,mode,9,out)
    tt=np.sin(np.linspace(0.,np.pi/2,13))**2
    states=evaluate_world(X,N,C,spacing,tt)
    Y0,M0=states[tt[0]];P0=M0@F;A0=tr.areas(Y0,T).sum();rec=[]
    for j,t in enumerate(tt):
        Y,M=states[t];P=M@F;err=price(P,P0);nx=np.cross(P[:,:,0],P[:,:,1])
        nx/=np.maximum(1.e-20,norm(nx))[:,None]
        dd=np.linalg.det(M)
        rat=float(tr.areas(Y,T).sum()/A0)
        flags=dict(moment=j,material_t=float(t),peak=float(err.max()),quantiles=np.quantile(err,[.5,.9,.99]).tolist(),
                   min_ambient_jac=float(dd.min()),area_ratio=rat,worst_original=X[np.argmax(err)].tolist(),
                   signed_pairs=pair_stats(Y,nx),max_identity_move=float(norm(Y-Y0).max()))
        rec.append(flags)
        np.savez_compressed(out/f'joint-closed-surface-{j:02}.npz',X=Y,N=nx,G=gram(P),spectrum_error=err,ambient_jacobian=dd)
    # Three original hard material sets, including actual pressure-bearing outer strips and their mirrors.
    x,y=np.meshgrid(np.linspace(-3.30,3.30,81),np.linspace(-1.,1.,33));ok=(x/3.30)**128+y**128<=1.
    x=x[ok];y=y[ok];hard=[]
    for mir in [False,True]:
        ji,ni=body.cartesian(x,y,1.,mir);v=evaluate_world(ji[:,0],ni,C,spacing,[0.,.47,1.])
        vals=[]
        for t,(Y,M) in v.items():
            jt,nt=body.cartesian(x,y,max(.02,1-.98*t),mir);dw=ji[:,1:3]@M.transpose(0,2,1)
            vals.append([float(norm(Y-jt[:,0]).max()),float(norm(dw-jt[:,1:3]).max())])
        hard.append(vals)
    u=2*np.pi*np.arange(777)/777;Q=body.cylinder(np.linspace(-.20,.20,len(u)),u)[0][:,0]
    q=evaluate_world(Q,None,C,spacing,[1.])[1.]
    hs=dict(disks=hard,cylinder_position=float(norm(q[0]-Q).max()),cylinder_jacobian=float(abs(q[1]-np.eye(3)).max()))
    # Check the regenerated analytic ambient derivative at ten points, including the fitted material displacement.
    Xf=X[work[np.linspace(0,len(work)-1,10,dtype=int)]];t=.691
    _,analytic=evaluate_world(Xf,None,C,spacing,[t])[t];fd=[]
    for d in np.eye(3)*1.e-6:
        plus=evaluate_world(Xf+d,None,C,spacing,[t])[t][0];minus=evaluate_world(Xf-d,None,C,spacing,[t])[t][0]
        fd.append((plus-minus)/2.e-6)
    ferr=float(abs(np.stack(fd,axis=2)-analytic).max())
    receipt=dict(mode=mode,spacing=spacing,sites=len(X),work=len(work),scalar_centers=fam.b.n,unknowns=C.size,
            accepted=hist,all_frames=rec,hard_check=hs,first_derivative_error=ferr,initial_move=float(norm(Y0-X).max()))
    np.savez_compressed(out/'complete-physical-coefficients-and-reference.npz',coeff=C,spacing=spacing,
                        original_X=X,original_N=N,faces=T,work=work)
    (out/'all-actual-metric-and-geometry-rows.json').write_text(json.dumps(receipt,separators=(',',':')))
    print('CLOSED_U_REAL_CORRECTION',json.dumps(dict(mode=mode,accepted=len(hist),end=rec[-1],initial=rec[0],
          max_over_time=max(f['peak'] for f in rec),min_jac=min(f['min_ambient_jac'] for f in rec),
          hard=hs,FD=ferr,initial_move=receipt['initial_move'],counts=[len(X),len(work),C.size]),separators=(',',':')),flush=True)
if __name__=='__main__':audit(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
