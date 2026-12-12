"""Use one genuine oriented tangent gauge on the material sphere, then recover physical maps from its target differential."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import root,brentq
from scipy.spatial.transform import Rotation
import r940_jointly_move_the_normal_loop_sphere_using_its_positive_gauss_mass_the_frozen_full_tensor_and_both_true_marked_witnesses as old
loop=old.loop
base=loop.base
tr=base.transpose
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def first(model,t,n,c):
    raw,ray,J=model.site(t,n)
    X,N,D,dN,_=base.surface(raw,ray,model.section(c))
    return X,N,D@J,dN@J
def rot(a):
    return np.stack((a.real,-a.imag,a.imag,a.real),axis=-1).reshape(-1,2,2)
def compare(D,dN,G):
    B=np.linalg.inv(tr(np.linalg.cholesky(G)));K=D@B
    ev,V=np.linalg.eigh(tr(K)@K);Q=K@((V/np.sqrt(ev)[:,None,:])@tr(V))
    L=tr(Q)@dN@B
    a=(L[:,0,0]+L[:,1,1])+1j*(L[:,1,0]-L[:,0,1])
    b=(L[:,0,0]-L[:,1,1])+1j*(L[:,1,0]+L[:,0,1])
    return a,b,Q,B
def intrinsic(model,t,n,P):
    G=first(model,0.,n,P[0])[2];X,N,D,J=first(model,t,n,loop.clock(t)@P)
    return (N,*compare(D,J,tr(G)@G))
def circumference(c,r,ph):
    E=base.normal_frame(c[None])[0];vec=np.column_stack((np.cos(ph),np.sin(ph)))@E.T
    dp=np.sin(r)*(np.column_stack((-np.sin(ph),np.cos(ph)))@E.T)
    return np.cos(r)*c+np.sin(r)*vec,dp

def loop_price(model,t,c,r,P,ph):
    p,v=circumference(c,r,ph);N,a,b,Q,B=intrinsic(model,t,p,P)
    v=(tr(loop.core.frames(p))@v[:,:,None])[:,:,0]
    v=np.linalg.solve(B,v[:,:,None])[:,:,0];arg=a/np.maximum(abs(a),1e-30)
    path=(Q@rot(arg)@v[:,:,None])[:,:,0]
    I=2*np.pi*path.mean(axis=0);length=np.linalg.norm(I);e=I/max(length,1e-30)
    scale=np.linalg.norm(v,axis=1)*np.sqrt(np.maximum(0,1-(N@e)**2))
    rr=abs(b)/np.maximum(abs(a),1e-30);kmax=min(.9999999,.9999999/max(1e-16,max(rr)))
    def residual(k):
        return 2*np.pi*np.mean(scale*(k+2*np.sin(.5*np.arcsin(np.minimum(1,k*rr)))))-length
    bound=brentq(residual,0.,kmax) if length>0 and residual(kmax)>0 else kmax
    jumps=np.angle(np.roll(arg,-1)*arg.conj());winding=int(np.rint(sum(jumps)/(2*np.pi)))
    return [c.tolist(),r,winding,1/max(1e-30,max(rr)),bound,length,max(abs(jumps)),float(min(abs(a)))]
def screen(model,t,P,cfg):
    n,faces=loop.joint.sphere(cfg['screen_level'])
    n=n@Rotation.from_rotvec([.071,.121,-.059]).as_matrix()
    _,a,b,_,_=intrinsic(model,t,n,P);v=a[faces]
    wind=np.rint(np.angle(np.roll(v,-1,axis=1)*v.conj()).sum(axis=1)/(2*np.pi)).astype(int)
    firsts=list(unit(n[faces[wind!=0]].mean(axis=1)))
    for i in np.argsort(abs(a)/np.maximum(abs(b),1e-20)):
        if all(n[i]@x<.985 for x in firsts):firsts.append(n[i])
        if len(firsts)>=cfg['centers']:break
    zeros=[]
    for x in firsts:
        E=base.normal_frame(x[None])[0]
        def fun(q):
            pt=unit(x+E@q)[None];z=intrinsic(model,t,pt,P)[1][0];return [z.real,z.imag]
        sol=root(fun,[0.,0.]);pt=unit(x+E@sol.x)
        if sol.success and np.linalg.norm(sol.x)<.45 and np.linalg.norm(fun(sol.x))<1e-8 and all(z@pt<.999995 for z in zeros):zeros.append(pt)
    cand=zeros+firsts[:cfg['centers']]
    ph=2*np.pi*(np.arange(cfg['angles'])+.37)/cfg['angles']
    rows=[loop_price(model,t,c,r,P,ph) for c in cand for r in cfg['radii']]
    ordered=sorted(rows,key=lambda z:-max(z[4],min(1.,z[3])*bool(z[2])))
    chosen=[];fine=2*np.pi*(np.arange(cfg['fine_angles'])+.15)/cfg['fine_angles']
    for row in ordered:
        if any(abs(row[1]-z[1])<1e-10 and np.dot(row[0],z[0])>.99999 for z in chosen):continue
        chosen.append(loop_price(model,t,np.array(row[0]),row[1],P,fine))
        if len(chosen)>=8:break
    return dict(t=t,zeros=[z.tolist() for z in zeros],face_windings=int(np.count_nonzero(wind)),loops=chosen)

def operators(model,t,n,P,degree,h):
    c=loop.clock(t)@P
    X,N,D,J=first(model,t,n,c);_,_,D0,_=first(model,0.,n,P[0])
    # Position and harmonic second derivatives along three unit great circles. Independent audits change h.
    H,P1,P2=loop.core.smooth.basis(n,degree);H=H[:,1:];P1=P1[:,1:];P2=P2[:,1:]
    E=loop.core.frames(n)
    def val(m):
        x=first(model,t,m,c)[0];y=loop.core.smooth.basis(m,degree)[0][:,1:]
        return np.column_stack((x,y))
    here=np.column_stack((X,H));second=[]
    for v in (E[:,:,0],E[:,:,1],(E[:,:,0]+E[:,:,1])/np.sqrt(2)):
        d2=-30*here
        for k,w in ((1,16),(-1,16),(2,-1),(-2,-1)):
            d2+=w*val(np.cos(k*h)*n+np.sin(k*h)*v)
        second.append(d2/(12*h*h))
    second[2]=second[2]-(second[0]+second[1])/2
    return (X,N,D,J,tr(D0)@D0,H,np.stack((P1,P2),axis=2),
            np.stack([s[:,:3] for s in second],axis=2),np.stack([s[:,3:] for s in second],axis=2))
def prior_coeffs(data,w,degree,reg):
    X,N,D,J,G,H,grad,*_=data
    a,b,Q,B=compare(D,J,G);p=a/np.maximum(abs(a),1e-30)
    p=np.where(a.real<0,-p,p)
    # Chart pairs close to an undetermined turning phase supply little information.
    wt=w*(a.real**2/(1e-12+abs(a)**2+.0001*abs(b)**2))
    pred=Q@rot(p);rhs=pred-D@B
    Y=grad@B
    Y=Y.transpose(0,2,1).reshape(-1,grad.shape[1]);F=rhs.transpose(0,2,1).reshape(-1,3)
    w2=np.repeat(wt,2)
    deg=np.asarray([l for l in range(1,degree+1) for _ in range(2*l+1)])
    return np.linalg.solve(Y.T@(w2[:,None]*Y)+reg*np.diag((deg*(deg+1))**2),Y.T@(w2[:,None]*F))
def eval_position(data,z):
    X,N,D,J,g,H,grad,second,hh=data
    x=X+H@z;A=D+np.einsum('nki,kj->nji',grad,z)
    cur=second+np.einsum('nki,kj->nji',hh,z)
    nn=np.cross(A[:,:,0],A[:,:,1]);area=np.linalg.norm(nn,axis=1);normal=nn/area[:,None]
    if min(np.sum(normal*N,axis=1))<=.3:raise ArithmeticError("overturned material position")
    hg=-np.einsum('ni,nij->nj',normal,cur)
    II=hg[:,[0,2,2,1]].reshape(-1,2,2);G=tr(A)@A;W=np.linalg.solve(G,II)
    Dn=A@W
    return x,normal,A,Dn,area,np.trace(W,axis1=1,axis2=2)
def fit_mom(z,data,w,target):
    x,n,D,J,area,T=eval_position(data,z);M=(w@(area*T))/2;A=w@area
    E=M*M-4*np.pi*A
    if E<=0:raise ArithmeticError("changed Steiner discriminant")
    s=np.sqrt(target[1]/E);d=(target[0]-s*M)/(4*np.pi)
    return s,d
def audit(z,data,sd,R):
    x,n,D,J,_,_=eval_position(data,z);s,d=sd;F=s*x+d*n;A=s*D+d*J;G=tr(A)@A;C=tr(A)@J
    W=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(loop.sym(W@C@tr(W)))
    Wi=np.linalg.inv(np.linalg.cholesky(data[4]));uv=old.specs(G,Wi)
    if min(np.sum(np.cross(A[:,:,0],A[:,:,1])*n,axis=1))<=0:raise ArithmeticError("parallel first jet")
    return F,[float(np.max(abs(uv))),float(R*np.max(abs(K))),float(min(np.sum(F*n,axis=1)))]
def target(model):return np.array([model.target[0]+4*np.pi*model.offset,model.target[1]])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());rootdir=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda f:np.load(next(rootdir.rglob(f)))
    P=get('actual-global-sphere-after-joint-positive-mass-normal-loop-and-marked-constraints.npz')['physical']
    parent=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    model=loop.Sphere(rootdir,cfg['order']);marks=parent['marked'];wmark=parent['weights']
    use=wmark.max(axis=0)>0;marks=marks[use];wmark=wmark[:,use]
    SR=[]
    for t in cfg['screen_times']:
        rec=screen(model,t,P,cfg);SR.append(rec)
        print('TRUE MATERIAL NORMAL PHASE AND CROSS-FOLD CIRCULATIONS',json.dumps(rec),flush=True)
        (out/'actual-normal-phase-zeros-windings-and-position-circulations.json').write_text(json.dumps(SR))
    n,w=loop.joint.quad(cfg['order']);D=cfg['degree'];R=cfg['radius']
    site=loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.12,-.076,.027]).as_matrix()
    knots=np.linspace(0,1,cfg['knots']);coef=np.zeros((len(knots),D*(D+2),3));hist=[]
    xinit=first(model,0.,marks,P[0])[0]
    for k,t in enumerate(knots[1:],1):
        q=operators(model,t,n,P,D,cfg['h']);s=operators(model,t,site,P,D,cfg['h'])
        m=operators(model,t,marks,P,D,cfg['h']) if k==len(knots)-1 else None
        direction=prior_coeffs(q,w,D,cfg['regularization'])
        def test(z):
            sd=fit_mom(z,q,w,target(model));X,v=audit(z,s,sd,R)
            sig=old.signed_values(xinit,audit(z,m,sd,R)[0],wmark).tolist() if m is not None else []
            return v+sig,list(sd)
        zero,sd=test(coef[k]);tests=[];best=zero
        for step in cfg['steps']:
            z=step*direction
            try:val,sd=test(z)
            except (ArithmeticError,ValueError):continue
            tests.append([step,val,sd])
            if val[0]<best[0]-1e-7 and val[1]<1 and val[2]>R and (not val[3:] or min(val[3:])>cfg['mark']):
                best=val;coef[k]=z
        hist.append([float(t),zero,best,tests]);print('PHYSICAL XYZ TANGENT INTEGRATION',json.dumps([float(t),zero,best]),flush=True)
    np.savez_compressed(out/'actual-material-cartesian-sphere-after-tangent-phase-integration.npz',physical=P,xyz_coefficients=coef,times=knots)
    model=loop.Sphere(rootdir,cfg['audit_order']);n,w=loop.joint.quad(cfg['audit_order'])
    net=loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([-.111,.103,.059]).as_matrix()
    tab=[];endpoint=[];fine_initial=first(model,0.,marks,P[0])[0]
    for t in np.linspace(0,1,cfg['audit_times']):
        i=min(len(knots)-2,int(t*(len(knots)-1)));v=(t-knots[i])/(knots[i+1]-knots[i]);h=v**3*(10+v*(-15+6*v))
        co=(1-h)*coef[i]+h*coef[i+1];q=operators(model,t,n,P,D,cfg['h']*.71);s=operators(model,t,net,P,D,cfg['h']*.71)
        prices=[]
        for z in (np.zeros_like(co),co):
            sd=fit_mom(z,q,w,target(model));X,v=audit(z,s,sd,R);prices.append([*v,*sd])
        tab.append([float(t),*prices])
        if t==1:
            from scipy.spatial.distance import pdist
            m=operators(model,t,marks,P,D,cfg['h']*.71)
            for z in (np.zeros_like(co),co):
                sd=fit_mom(z,q,w,target(model));X,_=audit(z,s,sd,R)
                signed=old.signed_values(fine_initial,audit(z,m,sd,R)[0],wmark)
                endpoint.append([float(pdist(X).max()),*signed.tolist()])
            print('INDEPENDENT TERMINAL XYZ DIAMETER WITNESS AND BOTH SIGNS',endpoint,flush=True)
    mx=[[max(x[i][0] for x in tab),max(x[i][1] for x in tab),min(x[i][2] for x in tab)] for i in (1,2)]
    print('INDEPENDENT FULL XYZ PHYSICAL MOVIE AT INTERSTITIAL TIMES',mx,flush=True)
    (out/'material-tangent-integration-knots-and-spacetime-price.json').write_text(json.dumps(dict(knots=hist,audit=tab,summary=mx,endpoint=endpoint)))
if __name__=='__main__':main()
