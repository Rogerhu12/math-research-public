"""Local physical fields, exact area normalization, and harmonic-density loads.

The displayed sampled spectral/rolling results apply to this new family.
Its physical definition uses the full geometric area in the normalization,
and the quadrature orders reported here approximate that scalar.
"""
from fractions import Fraction
from pathlib import Path
import time,json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.optimize import minimize
from flint import ctx
import r940_move_the_actual_continuously_thick_torus_outside_its_endpoint_conformal_classes_by_the_two_marked_period_stresses_of_a_world_affinity as previous
h=previous.h
R=.94835
SCALE=1.65
AXES=((0,0),(1,1),(2,0),(0,2),(1,-1),(2,1))
MODE=np.array(AXES[1:],float)
cent=h.grid(6,3,(.36,.19))

def raw6(mp,p):
    idx=np.array(mp.under.data.shape[:2]);x=(p%1)*idx;v=x-np.floor(x);i,j=np.floor(x).T.astype(int);a=mp.under.data[i,j].astype(float)/mp.under.denom
    out=[]
    for l,m in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        S=np.diff(np.diff(a,n=l,axis=1),n=m,axis=2)
        out.append(np.einsum('ni,nj,nijk->nk',h.bernstein(v[:,0],5-l),h.bernstein(v[:,1],5-m),S)*(1,5,20)[l]*(1,5,20)[m]*idx[0]**l*idx[1]**m)
    return np.stack(out,axis=1)
def gauss6(w,src,iv,A):
    z=w@A.T
    for c,b,M in src:
        d=w[:,0]-c;g=np.exp(-.5*iv*np.einsum('pi,pi->p',d,d));v=d@M.T+b
        l=np.einsum('pi,pji->pj',d,w[:,1:3]);q=-iv*l
        z[:,0]+=g[:,None]*v;z[:,1:3]+=g[:,None,None]*(w[:,1:3]@M.T+q[:,:,None]*v[:,None,:])
        for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
            p0=w[:,i+1];p1=w[:,j+1];a=np.einsum('pi,pi->p',p0,p1)+np.einsum('pi,pi->p',d,w[:,k])
            term=w[:,k]@M.T+q[:,i,None]*(p1@M.T)+q[:,j,None]*(p0@M.T)+(q[:,i]*q[:,j]-iv*a)[:,None]*v
            z[:,k]+=g[:,None]*term
    return z
def physical(mp,src,p):
    one,two,last=src;w=gauss6(raw6(mp,p),one,float(mp.u1),h.numbers(mp.under.Aworld))
    w=gauss6(w,two,float(mp.u2),np.eye(3))*float(mp.s);z=w@h.numbers(mp.lin).T
    for c,n,ck,iv in last:
        d=w[:,0]-c;y=d-(d@n)[:,None]*n;g=ck*np.exp(-.5*iv*np.einsum('pi,pi->p',d,d))
        f=np.einsum('pi,pi->p',y,y)/2;grad=y-iv*f[:,None]*d
        z[:,0]+=(g*f)[:,None]*n
        z[:,1:3]+=(g[:,None]*np.einsum('pi,pji->pj',grad,w[:,1:3]))[:,:,None]*n
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            u=w[:,i];v=w[:,j];au=iv*np.einsum('pi,pi->p',d,u);av=iv*np.einsum('pi,pi->p',d,v);uv=np.einsum('pi,pi->p',u,v)
            hv=uv-(u@n)*(v@n)-np.einsum('pi,pi->p',y,u)*av-np.einsum('pi,pi->p',y,v)*au+f*(au*av-iv*uv)+np.einsum('pi,pi->p',grad,w[:,k])
            z[:,k]+=(g*hv)[:,None]*n
    return z
def bank(W,P):
    N=np.cross(P[:,1],P[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
    data=[W@B.T for B in previous.B]
    for c,n in zip(P[:,0],N):
        d=W[:,0]-c;iv=1/SCALE**2;v=np.empty(W.shape[:2]);g=np.exp(-iv*np.einsum('pi,pi->p',d,d)/2);v[:,0]=g
        q=-iv*np.einsum('pi,pji->pj',d,W[:,1:3]);v[:,1:3]=g[:,None]*q
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            v[:,k]=g*(q[:,i-1]*q[:,j-1]-iv*(np.einsum('pi,pi->p',W[:,i],W[:,j])+np.einsum('pi,pi->p',d,W[:,k])))
        data.append(v[:,:,None]*n)
    return np.stack(data,axis=-1)
def sampler(m,z,t,p):
    mp=h.dom.Map(m,z['controls'],z['labels'],t);g=h.pieces(mp)
    def world(pp):return np.concatenate([physical(mp,g,q) for q in np.array_split(pp,(len(pp)+1100)//1101)])
    pp=(Fraction(193,2003),Fraction(421,2053));check=world(np.array([pp],float))[0]-h.numbers(mp.true_six(pp))
    if np.max(abs(check))>4e-8:raise ValueError(('six jet check',t,float(abs(check).max())))
    W=world(p);return W,bank(W,world(cent))
def scalar(W):
    T=W[...,1:3,:];G=T@T.swapaxes(-1,-2);N=np.cross(T[...,0,:],T[...,1,:]);J=np.linalg.norm(N,axis=-1);N/=J[...,None]
    II=np.einsum('...pi,...i->...p',W[...,3:,:],N)[...,[0,1,1,2]].reshape(G.shape)
    L=np.linalg.inv(np.linalg.cholesky(G));s=np.linalg.eigvalsh(L@II@L.swapaxes(-1,-2))
    return np.max(abs(s),axis=-1)
def contacts(W):
    n=np.cross(W[:,1],W[:,2]);n/=np.linalg.norm(n,axis=1)[:,None];return n
def far(W,p):
    pts=W[:,0];n=contacts(W);ij=cKDTree(pts).query_pairs(2.35,output_type='ndarray')
    near=[]
    for k in range(0,len(ij),50000):
        a,b=ij[k:k+50000].T;dist=np.linalg.norm((p[a]-p[b]+.5)%1-.5,axis=1);j=dist>.10;a,b=a[j],b[j]
        d=pts[a]-pts[b];d2=np.einsum('pi,pi->p',d,d);v=np.einsum('pi,pi->p',d,n[a]);w=np.einsum('pi,pi->p',d,n[b]);dn=np.sum((n[a]-n[b])**2,axis=1)
        if not len(a):continue
        rad=d2/np.maximum(1e-18,np.maximum(np.maximum(2*abs(v),2*abs(w)),abs(v+w)+np.sqrt((v+w)**2+d2*dn)))
        ix=np.argsort(rad)[:4];near.extend((float(rad[i]),int(a[i]),int(b[i])) for i in ix)
    return sorted(near)[:6]
def pair_vals(W,a,b):
    n=contacts(W);d=W[a,0]-W[b,0];dd=np.einsum('pi,pi->p',d,d);x=np.einsum('pi,pi->p',d,n[a]);y=np.einsum('pi,pi->p',d,n[b]);e=np.sum((n[a]-n[b])**2,axis=1)
    return dd/np.maximum(1e-18,np.maximum(np.maximum(2*abs(x),2*abs(y)),abs(x+y)+np.sqrt((x+y)**2+dd*e)))
def primitives(p,n,m):
    X,Y=h.derivative_matrices(p,n,m);i,a,d=h.weights(p[:,0],n);j,b,d=h.weights(p[:,1],m)
    ids=(i[:,:,None]*m+j[:,None,:]).ravel().astype(np.int32);ptr=np.arange(len(p)+1,dtype=np.int32)*36
    return X,Y,sparse.csr_matrix(((a[:,:,None]*b[:,None,:]).ravel(),ids,ptr),shape=(len(p),n*m))
def price(p,L,W,E,z,goal,load=False):
    X,Y,B=L;F=W+np.einsum('nijk,k->nij',E,z);T=F[:,1:3];G=T@T.swapaxes(1,2);J=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    A=J.mean();iv=np.linalg.inv(G);C=J[:,None,None]*iv;nm=X.shape[1]
    K=X.T@(X.multiply(C[:,0,0,None])+Y.multiply(C[:,0,1,None]))+Y.T@(X.multiply(C[:,0,1,None])+Y.multiply(C[:,1,1,None]))
    fac=splu(K[1:,1:].tocsc());P=np.zeros((nm,2));P[1:]=fac.solve(-(X.T@C[:,0]+Y.T@C[:,1])[1:]);P-=P.mean(0)
    D=np.stack([X@P+[1,0],Y@P+[0,1]],axis=1);V=np.einsum('pij,pik,pjl->kl',C,D,D)/len(p)
    # Material origin is free in the coordinate lift but fixed by arithmetic
    # zero mean of both periodic potentials, consistently at every phase.
    H=previous.normalized(V);phi=np.exp(2j*np.pi*(p+B@P)@MODE.T);Z=np.mean(J[:,None]*phi,axis=0)/A
    root=goal[2] if goal else np.linalg.inv(np.linalg.cholesky(H));diff=previous.objective(V,root);scale=np.sqrt((goal[0] if goal else A)/A)
    sr=F*scale;vals=np.r_[diff,np.real(Z),np.imag(Z)]
    if not load:return vals,None,sr,None,(A,H,root),float(np.linalg.det(V)-1)
    # Differentiate both true discrete periodic harmonic equations at once.
    jac=[];scaled=[]
    for k in range(E.shape[-1]):
        dT=E[:,1:3,:,k];dG=T@dT.swapaxes(1,2)+dT@T.swapaxes(1,2)
        dj=.5*np.einsum('pij,pji->p',iv,dG);dA=np.mean(J*dj);dC=dj[:,None,None]*C-C@dG@iv
        rhs=X.T@np.einsum('pi,pij->pj',dC[:,0],D)+Y.T@np.einsum('pi,pij->pj',dC[:,1],D)
        dP=np.zeros_like(P);dP[1:]=fac.solve(-rhs[1:]);dP-=dP.mean(0)
        dV=np.einsum('pij,pik,pjl->kl',dC,D,D)/len(p)
        dH=(dV-.5*np.trace(np.linalg.solve(V,dV))*V)/np.sqrt(np.linalg.det(V));hh=root@dH@root.T
        dz=np.mean(J[:,None]*phi*(dj[:,None]-dA/A+2j*np.pi*((B@dP)@MODE.T)),axis=0)/A
        jac.append(np.r_[(hh[0,0]-hh[1,1])/2,hh[0,1],dz.real,dz.imag])
        scaled.append(scale*(E[:,:,:,k]-dA/(2*A)*F))
    return vals,np.array(jac).T,sr,np.stack(scaled,axis=-1),(A,H,root),float(np.linalg.det(V)-1)
def main():
    tic=time.monotonic();ctx.prec=120;m=h.first.driver.World();z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    p=h.grid(120,68,(.317,.773));L=primitives(p,32,18)
    ph=h.grid(171,89,(.629,.247));Lh=primitives(ph,44,25);both=np.vstack((p,ph));rows=[];coef=[];goal=gh=None
    prior=json.loads(next(Path('genuine-repair').rglob('actual-focal-repair-and-both-time-endpoint-witnesses.json')).read_text())
    diam_ends=prior['independent']['sampled_diameter_labels'][-1];anchors=[]
    for t in (0,1):
        atlas=h.first.driver.film.atlas;film=m.m.film
        exact=[h.registered.ep.chart(film.charts[0],v,atlas.UNIT) for v in [(Fraction(3,8),Fraction(1,4)),(Fraction(7,8),Fraction(1,4))]]
        goal0=np.asarray(exact,float)+film.shifts[32*t]
        positions=atlas.inverse(film.chart(float(t)),goal0)[0]
        anchors.append(np.vstack((positions,diam_ends)))
    endw=[]
    x=np.zeros(5+len(cent));wide=np.arange(0,len(p),3);allfixed=[];held=[];fdtest=None
    for k in range(9):
        W,E=sampler(m,z,Fraction(k,8),both);wh,eh=W[len(p):],E[len(p):];W,E=W[:len(p)],E[:len(p)]
        if k==0:
            v,_,_,_,goal,_=price(p,L,W,E,x,None);v0=v.copy()
            hv,_,_,_,gh,_=price(ph,Lh,wh,eh,x,None);h0=hv.copy()
        x=np.zeros_like(x) if k==0 else coef[-1].copy();hist=[]
        for it in range(4 if k else 0):
            val,J,F,D,unused,det=price(p,L,W,E,x,goal,True);rr=val-v0
            if k==4 and it==0:
                direction=np.sin(np.arange(len(x))+1.);eps=2.e-6
                vp=[price(p,L,W,E,x+q*eps*direction,goal)[0] for q in (-1,1)]
                fdtest=float(np.max(abs((vp[1]-vp[0])/(2*eps)-J@direction)))
            wt=np.r_[np.full(2,36.),np.ones(len(rr)-2)];y=wt*rr;Jg=wt[:,None]*J
            fk=scalar(F);idx=np.argsort(fk)[-45:];fr=far(F[wide],p[wide]);aa=np.array([wide[a] for _,a,b in fr]);bb=np.array([wide[b] for _,a,b in fr])
            def guard(V):return np.r_[1/R-scalar(V[idx]),pair_vals(V,aa,bb)-R]
            g0=guard(F);eps=2e-6
            grad=np.stack([(guard(F+eps*D[:,:,:,j])-guard(F-eps*D[:,:,:,j]))/(2*eps) for j in range(len(x))],axis=1)
            # A small nonnegative restoration slack is priced more severely
            # than the spectral/density improvement; it is always remeasured.
            def objective(a):
                q=y+Jg@a[:-1];return q@q+.001*a[:-1]@a[:-1]+60*a[-1]**2
            ans=minimize(objective,np.r_[np.zeros(len(x)),max(0.,-g0.min())+1e-6],
                  bounds=[(-.007,.007)]*5+[(-.011,.011)]*(len(x)-5)+[(0.,.08)],constraints=[dict(type='ineq',fun=lambda a:g0+grad@a[:-1]+a[-1]-3e-5)],method='SLSQP',
                  options=dict(maxiter=110,ftol=4e-12))
            if not ans.success:hist.append([str(ans.message),0.]);break
            oldloss=y@y+60*max(0.,-g0.min())**2;accepted=0.
            for a in (1.,.5,.25,.125,.0625):
                trial=x+a*ans.x[:-1];vn,_,Fn,_,_,_=price(p,L,W,E,trial,goal);gg=guard(Fn)
                yn=wt*(vn-v0);loss=yn@yn+60*max(0.,-gg.min())**2
                if loss<oldloss-1e-10:x=trial;accepted=a;break
            hist.append([float(oldloss),accepted]); 
            if not accepted:break
        coef.append(x.copy());hv,_,F,_,target,det=price(ph,Lh,wh,eh,x,gh)
        rat=far(F[::3],ph[::3]);lm=float(np.linalg.norm(np.einsum('i,ijk->jk',x[:5],previous.B),2)+np.exp(-.5)*np.sum(abs(x[5:]))/SCALE)
        if k in (0,8):
            wm,em=sampler(m,z,Fraction(k,8),anchors[int(k==8)])
            pts=(wm+np.einsum('pijk,k->pij',em,x))[:,0]*np.sqrt(gh[0]/target[0])
            endw.append([float(np.linalg.norm(pts[1]-pts[0])),float(np.linalg.norm(pts[3]-pts[2]))])
        row=dict(t=k/8,mode='fit',H=float(np.linalg.norm(hv[:2]-h0[:2])),density=float(np.linalg.norm(hv[2:]-h0[2:])),focal=float(1/scalar(F).max()),remote=rat[0][0],global_world_derivative=lm,area=float(target[0]),det_trial=det,steps=hist)
        print('ACTUAL NORMALIZED LOCAL TORUS',row,flush=True);rows.append(row)
    for k in range(8):
        W,E=sampler(m,z,Fraction(2*k+1,16),ph);x=(coef[k]+coef[k+1])/2;hv,_,F,_,target,det=price(ph,Lh,W,E,x,gh)
        rr=far(F[::3],ph[::3]);held.append(dict(t=(2*k+1)/16,H=float(np.linalg.norm(hv[:2]-h0[:2])),density=float(np.linalg.norm(hv[2:]-h0[2:])),focal=float(1/scalar(F).max()),remote=rr[0][0],area=float(target[0])))
    summary=dict(fit=len(rows),independent=len(held),steps=sum(1 for r in rows for x in r['steps'] if x[-1]),max_H=max(r['H'] for r in rows+held),max_density=max(r['density'] for r in rows+held),
        focal=min(r['focal'] for r in rows+held),remote=min(r['remote'] for r in rows+held),max_global_derivative=max(r['global_world_derivative'] for r in rows),
        terminal_pair_marked=abs(endw[1][0]-endw[0][0])/2,terminal_image_bound=(endw[1][1]-9.4835)/2,endpoint_chords=endw,
        stress_and_harmonic_chart_gradient_error=fdtest,initial_area=float(gh[0]),seconds=time.monotonic()-tic)
    np.savez_compressed('local-equal-area-world-torus-with-two-period-and-unfiltered-harmonic-moment-controls.npz',coef=coef,labels=cent,width=SCALE,affine_basis=previous.B,time=np.linspace(0,1,9))
    Path('actual-area-normalized-nonconformal-torus-period-density-and-focal-results.json').write_text(json.dumps(dict(summary=summary,knots=rows,independent=held)))
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)
if __name__=='__main__':main()
