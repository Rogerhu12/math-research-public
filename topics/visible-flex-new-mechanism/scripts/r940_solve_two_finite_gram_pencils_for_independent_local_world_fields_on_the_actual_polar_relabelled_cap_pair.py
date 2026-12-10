"""Two truly independent local world fields with full finite signed Gram pencils."""
import sys,json,hashlib
from pathlib import Path
from fractions import Fraction
import numpy as np
import clarabel
from scipy import sparse
from r940_install_a_single_congruent_pole_patch_and_price_every_transition_jet_on_the_two_attained_macro_waist_cap_worlds import Bank,Disk,TAU,price,tensor,D_PREV,inner

def diskxy(bank):
    r=bank.w[1];u=bank.u
    return r[:,None]*np.column_stack((np.cos(u),np.sin(u)))
def choose(bank,spacing=.65):
    _,err,_=price(bank.z,D_PREV/10);z=diskxy(bank);centers=[np.array([0.,0.])];rad=[.36]
    for j in np.argsort(err)[::-1]:
        x=z[j];rr=min(.27,.87*(1-np.linalg.norm(x)))
        if rr<.07 or any(np.linalg.norm(x-a)<spacing*min(b,rr) for a,b in zip(centers,rad)):continue
        centers.append(x.copy());rad.append(rr)
        if len(rad)==22:break
    return np.stack(centers),np.array(rad)
def fields(bank,ids,d,centers,rad):
    y=bank.y[ids];u=bank.u[ids];a,r,ry,ap=(v[ids] for v in bank.w)
    e=np.column_stack((np.cos(u),np.sin(u)));f=np.column_stack((-e[:,1],e[:,0]));v=ry/a
    mass=d.p.w.mass(y);den=y**6+r*r*mass**2
    # v=-y^3/sqrt(den). Direct differentiation with the stored mass derivative avoids pole subtraction.
    from numpy.polynomial.chebyshev import chebval
    i=np.minimum((d.p.p*y).astype(int),d.p.p-1);my=chebval(2*(d.p.p*y-i)-1,d.p.mc1[:,i],tensor=False)
    denp=6*y**5-4*y**3*mass*mass+2*r*r*mass*my
    xx=((-3*y*y/np.sqrt(den)+.5*y**3*denp/den**1.5)/a)[:,None]*e
    yy=(-r*mass*mass/den)[:,None]*e
    P=v[:,None]*e;Q=f
    out=[]
    for center,rr in zip(centers,rad):
        z=(r[:,None]*e-center)/rr;h=np.maximum(0.,1-inner(z,z));b=h**4;g=-8*h[:,None]**3*z/rr
        H=(48*h[:,None,None]**2*z[:,:,None]*z[:,None,:]-8*h[:,None,None]**3*np.eye(2))/rr**2
        for j in (-1,0,1):
            t=np.ones(len(y)) if j==-1 else z[:,j];dt=np.zeros(2) if j==-1 else np.eye(2)[j]/rr
            gradient=t[:,None]*g+b[:,None]*dt;hessian=t[:,None,None]*H+g[:,:,None]*dt[None,None,:]+dt[None,:,None]*g[:,None,:]
            hp=np.einsum('nij,nj->ni',hessian,P);hq=np.einsum('nij,nj->ni',hessian,Q)
            out.append(np.stack((b*t,inner(gradient,P),inner(gradient,Q),inner(hp,P)+inner(gradient,xx),inner(hp,Q),inner(hq,Q)+inner(gradient,yy)),axis=1))
    return np.stack(out,axis=2)
class Coefficients:
    def __init__(self,centers,rad):
        # For the true bound use only dyadic comparisons for each possible support.
        xy=[[Fraction.from_float(float(t)) for t in q] for q in centers];width=[Fraction.from_float(float(v)) for v in rad];sets=set()
        for i in range(32):
            for j in range(32):
                lo=(Fraction(i-16,16),Fraction(j-16,16));hi=(lo[0]+Fraction(1,16),lo[1]+Fraction(1,16))
                sets.add(tuple(k for k,(q,w) in enumerate(zip(xy,width)) if all(q[a]-w<=hi[a] and lo[a]<=q[a]+w for a in range(2))))
        if any(q[0]**2+q[1]**2 >= (1-w)**2 for q,w in zip(xy,width)):raise ValueError('support meets the fixed waist')
        self.sets=sets
    def bound(self,C):
        # Each of 1,xi,eta times the cut bump has absolute value at most one.
        values=[sum(abs(Fraction.from_float(float(x))) for x in q.flat) for q in C.reshape(-1,3,3)]
        return max(sum((values[i] for i in group),Fraction(0)) for group in self.sets)
def change(base,phi,c):
    return base+np.einsum('njs,tsi->tnji',phi,c)
def deriv(T,W):
    return np.stack((2*W[:,0,:,None]*T[:,0,None,:],W[:,0,:,None]*T[:,1,None,:]+W[:,1,:,None]*T[:,0,None,:],2*W[:,1,:,None]*T[:,1,None,:]),axis=1).reshape(len(T),3,-1)
def curvature(z,phi,r):
    G,L,N,K,VV=tensor(z);T=z[:,1:3];Gm=(z[:,3:6]@T.swapaxes(1,2))@np.linalg.inv(G);rows=[];rhs=[]
    for k in (0,1):
        a,b=VV[:,:,k].T;a=a[:,None];b=b[:,None];v=K[:,k]
        S=a*a*phi[:,3]+2*a*b*phi[:,4]+b*b*phi[:,5];c=a*a*Gm[:,0]+2*a*b*Gm[:,1]+b*b*Gm[:,2];S-=c[:,0,None]*phi[:,1]+c[:,1,None]*phi[:,2]
        f=a*phi[:,1]+b*phi[:,2];t=a*T[:,0]+b*T[:,1]
        work=(S[:,:,None]*N[:,None,:]-2*v[:,None,None]*f[:,:,None]*t[:,None,:]).reshape(len(z),-1)
        ix=np.flatnonzero(r*abs(v)>.87)
        rows.extend(work[ix]*(r*np.sign(v[ix]))[:,None]);rhs.extend(.985-r*abs(v[ix]))
    return np.asarray(rows).reshape(-1,phi.shape[-1]*3),np.asarray(rhs)
def solve(base,phi,ids,feet,C,r,epsilon,trust,objective=None):
    v=base[:,ids];n=phi.shape[-1]*3;L=np.linalg.inv(np.linalg.cholesky(v[0,:,1:3]@v[0,:,1:3].swapaxes(1,2)))
    T=[L@q[:,1:3] for q in v];G=[q@q.swapaxes(1,2) for q in T];w=L@phi[ids,1:3];j0,j1=[deriv(q,w) for q in T]
    forms=[];bvec=[];cones=[];sr=np.sqrt(2.);m=len(ids)
    for high in (True,False):
        a,b=(1+epsilon,-1.) if high else (epsilon-1,1.)
        H=a*G[0]+b*G[1];B=np.concatenate((a*j0,b*j1),axis=2);col=n if high else 0;fac=1. if high else np.sqrt(1-epsilon)
        # Upper triangular, column-major, Euclidean svec as used by Clarabel.
        M=np.zeros((m,15,2*n+1));rhs=np.zeros((m,15));idx=0
        for v2 in range(5):
            for v1 in range(v2+1):
                if v2<2:
                    scale=1 if v1==v2 else sr;h=v1+v2
                    rhs[:,idx]=scale*H[:,v1,v2];M[:,idx,:-1]=scale*B[:,h];M[:,idx,-1]=float(v1==v2)
                elif v1<2:
                    M[:,idx,col+v2-2:col+n:3]=sr*fac*w[:,v1]
                elif v1==v2:rhs[:,idx]=1
                idx+=1
        forms.append(sparse.csc_matrix(-M.reshape(-1,2*n+1)));bvec.append(rhs.ravel())
        cones.extend(clarabel.PSDTriangleConeT(5) for _ in ids)
    for j in (0,1):
        f,b=curvature(base[j,feet],phi[feet],r)
        if len(b):
            L0=sparse.csc_matrix((len(b),n));A=sparse.hstack((f,L0)) if j==0 else sparse.hstack((L0,f))
            forms.append(sparse.hstack((A,sparse.csc_matrix((len(b),1))),format='csc'));bvec.append(b);cones.append(clarabel.NonnegativeConeT(len(b)))
    I=sparse.eye(2*n,format='csc')
    for A in (I,-I):
        forms.append(sparse.hstack((A,sparse.csc_matrix((2*n,1))),format='csc'));bvec.append(np.full(2*n,trust));cones.append(clarabel.NonnegativeConeT(2*n))
    cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=100;cfg.chordal_decomposition_enable=False
    if objective is None:
        penalty=sparse.diags(np.r_[np.full(2*n,.18),0.],format='csc');linear=np.r_[np.zeros(2*n),1.]
    else:
        h,g=objective;penalty=sparse.block_diag((sparse.triu(h),sparse.csc_matrix((1,1))),format='csc');linear=np.r_[g,1.]
    ans=clarabel.DefaultSolver(penalty,linear,sparse.vstack(forms,format='csc'),np.concatenate(bvec),cones,cfg).solve()
    if str(ans.status) not in ('Solved','AlmostSolved'):return None,str(ans.status)
    return np.asarray(ans.x[:-1]).reshape(C.shape),[float(ans.x[-1]),str(ans.status)]
def workids(z,r,ys,us):
    _,err,k=price(z,r);sh=(len(ys),len(us));g=err.reshape(sh);ids=set(np.argsort(err)[-42:]);feet=set()
    for a in np.array_split(np.arange(len(ys)),10):
        for b in np.array_split(np.arange(len(us)),9):
            iy,iu=np.unravel_index(g[np.ix_(a,b)].argmax(),(len(a),len(b)));ids.add(a[iy]*len(us)+b[iu])
    for v in k:
        feet.update(np.argsort(v)[-48:]);g=v.reshape(sh)
        for b in np.array_split(np.arange(len(us)),24):
            iy,iu=np.unravel_index(g[:,b].argmax(),(len(ys),len(b)));feet.add(iy*len(us)+b[iu])
    return np.array(sorted(ids)),np.array(sorted(feet)),float(err.max())
def valid(x):
    return max(x['focal'])<.993 and min(x['support'])>.26 and all(a<1.0005 and b>.99997 for a,b in x.get('held_ordinary_and_opposite',[]))
def run(root,out):
    out.mkdir(exist_ok=True);d=Disk(root);pf,=root.rglob('actual-cartesian-pole-disk-on-two-changed-worlds.npz');M=np.load(pf)['matrices'];rf,=root.rglob('actual-finite-common-pole-patch-on-both-changed-caps.json')
    if json.loads(rf.read_text())['best'] is not None:raise ValueError('this source expects the last tapered trial to be unaccepted')
    ys=np.unique(np.r_[0.,(np.arange(57)+.5)/57,np.arange(237,512,3)/512,1-1.7e-7]);us=TAU*(np.arange(101)+.32)/101;w=Bank(d,ys,us,M)
    centers,rad=choose(w);phi=np.concatenate([fields(w,slice(a,a+320),d,centers,rad) for a in range(0,len(w.y),320)]);C=np.zeros((2,phi.shape[-1],3));budget=Coefficients(centers,rad);z=w.z;trust=.0023;r=D_PREV/10;history=[];stack=[];extra=set()
    ix=np.arange(83,len(w.y),max(73,len(w.y)//31));f=phi[ix];v=w.z[:,ix];L=np.linalg.inv(np.linalg.cholesky(v[0,:,1:3]@v[0,:,1:3].swapaxes(1,2)));ww=L@f[:,1:3];delta=1e-5*np.sin(np.arange(C.size)*.7).reshape(C.shape)
    gc=[]
    for a in (0,1):
        t=L@v[a,:,1:3];q=ww@delta[a];g1=(t+q)@(t+q).swapaxes(1,2);gl=t@t.swapaxes(1,2)+q@t.swapaxes(1,2)+t@q.swapaxes(1,2);gc.append((g1,gl,q@q.swapaxes(1,2)))
    esp=.025;g0,l0,v0=gc[0];g1,l1,v1=gc[1]
    gap=max(abs((1+esp)*g0-g1-((1+esp)*l0-l1-v1)-(1+esp)*v0).max(),abs(g1-(1-esp)*g0-(l1-(1-esp)*l0-(1-esp)*v0)-v1).max())
    print('EXACT FINITE SIGNED SCHUR CHECK',gap,flush=True)
    if gap>3e-12:raise ValueError('finite signed metric remainders')
    for step in range(15):
        ids,feet,peak=workids(z,r,ys,us);ids=np.array(sorted(set(ids)|extra));dc,meta=solve(z,phi,ids,feet,C,r,.92*peak,trust);good=False;worst=[]
        if dc is not None:
            for j in range(9):
                alpha=2.**-j;c=C+alpha*dc;D=float(np.nextafter(float(Fraction.from_float(D_PREV)+2*budget.bound(c[0])),np.inf))
                if D>2.095:continue
                vv=change(w.z,phi,c);p,er,kk=price(vv,D/10);worst.append(int(er.argmax()))
                if p['peak']>=peak-2e-7 or not valid(p):continue
                p,_,_=price(vv,D/10,True)
                if not valid(p):continue
                C=c;z=vv;r=D/10;history.append(dict(step=step,alpha=alpha,D=D,price=p,cone=meta));stack.append(C.copy());trust=min(.003,1.12*trust);good=True;print('ACCEPT INDEPENDENT TWO WORLD FIELDS',json.dumps(history[-1]),flush=True);break
        if not good:
            extra.update(worst);trust*=.47;print('RETAIN ACTUAL PARENT',step,meta,flush=True)
            if trust<1e-5:break
    yy=np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7]);us=TAU*(np.arange(233)+.719)/233;f=Bank(d,yy,us,M)
    ref=price(f.z,D_PREV/10,True)[0];print('EXACT REGISTERED PARENT BANK',ref,flush=True)
    old=.026541684969352754
    if abs(ref['peak']-old)>3e-7:raise ValueError('starting physical pair mismatch')
    best=None;path=[];best_peak=ref['peak']
    for ix in sorted(set(range(0,len(stack),3))|({len(stack)-1} if stack else set())):
        c=stack[ix];vv=np.empty_like(f.z)
        for j in range(0,len(f.y),512):
            sl=slice(j,j+512);zz=fields(f,sl,d,centers,rad);vv[:,sl]=change(f.z[:,sl],zz,c)
        D=history[ix]['D'];p,e,k=price(vv,D/10,True);i=int(e.argmax());p['worst_material']=[float(f.y[i]),float(f.u[i])];path.append((ix,p,D))
        if valid(p) and p['peak']<best_peak:
            best_peak=p['peak'];best=ix;np.savez_compressed(out/'actual-local-world-fields-on-the-registered-cap-pair.npz',coeff=c,centers=centers,radii=rad,polar=M,D0_upper=D,working_radius=D/10)
    print('HELD INDEPENDENT PHYSICAL UPDATES',json.dumps(dict(original=ref,best=best,states=path)),flush=True)
    (out/'actual-local-pair-return.json').write_text(json.dumps(dict(history=history,held=path,best=best)))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
