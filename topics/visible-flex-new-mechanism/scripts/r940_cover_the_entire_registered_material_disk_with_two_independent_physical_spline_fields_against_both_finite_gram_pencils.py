"""Globally covered, independent physical cap corrections in regular Cartesian disk coordinates."""
from pathlib import Path
from fractions import Fraction
import json,sys
import numpy as np
from scipy import sparse
from numpy.polynomial.chebyshev import chebval
from r940_solve_two_finite_gram_pencils_for_independent_local_world_fields_on_the_actual_polar_relabelled_cap_pair import Bank,Disk,TAU,price,fields as previous_fields,change as previous_change,solve,workids,valid
from r940_install_a_single_congruent_pole_patch_and_price_every_transition_jet_on_the_two_attained_macro_waist_cap_worlds import mul
def cardinal(x):
    t=abs(x);a=np.maximum(0,2-t);b=np.maximum(0,1-t)
    return (a**3-4*b**3)/6,-.5*np.sign(x)*(a*a-4*b*b),a-4*b
def disk_jets(bank,d,ids):
    y=bank.y[ids];u=bank.u[ids];a,r,ry,ap=[v[ids] for v in bank.w];e=np.stack((np.cos(u),np.sin(u)),axis=1);f=np.column_stack((-e[:,1],e[:,0]))
    c=1+y+y*y+y**3;cp=1+2*y+3*y*y;rho=np.sqrt(1-y);m=d.p.w.mass(y);i=np.minimum((d.p.p*y).astype(int),d.p.p-1)
    my=chebval(2*(d.p.p*y-i)-1,d.p.mc1[:,i],tensor=False);den=y**6+r*r*m*m;dp=6*y**5-4*y**3*m*m+2*r*r*m*my
    v=-.25*np.sqrt(c/den);xx=(v/(2*a)*(cp/c-dp/den))[:,None]*e;xy=(-cp/(2*a*c**1.5))[:,None]*f;yy=(rho*(y**3*(1+2*y+3*y*y)-4*c*m*m)/(4*den*c))[:,None]*e
    return rho[:,None]*e,v[:,None]*e,f/np.sqrt(c)[:,None],xx,xy,yy
def basis(bank,d,ids,m,centers):
    y=bank.y[ids];z,p,q,xx,xy,yy=disk_jets(bank,d,ids);a,r,ry,ap=[v[ids] for v in bank.w]
    v=np.clip(y/.24,0.,1.);h=v**3*(10-15*v+6*v*v);hy=30*(v*(1-v))**2/.24;hyy=60*v*(1-v)*(1-2*v)/.24**2
    mask=np.stack((h,hy/a,np.zeros_like(y),hyy/a**2-hy*ap/a**3,np.zeros_like(y),hy*ry/(a*a*r)),axis=1)
    x,dx,dxx=cardinal(m*z[:,0,None]-centers[None,:,0]);t,dt,dtt=cardinal(m*z[:,1,None]-centers[None,:,1])
    bx=m*dx*t;by=m*x*dt;bxx=m*m*dxx*t;bxy=m*m*dx*dt;byy=m*m*x*dtt
    def first(v):return bx*v[:,0,None]+by*v[:,1,None]
    def two(P,Q,S):
        return (P[:,0]*Q[:,0])[:,None]*bxx+(P[:,1]*Q[:,0]+P[:,0]*Q[:,1])[:,None]*bxy+(P[:,1]*Q[:,1])[:,None]*byy+first(S)
    raw=np.stack((x*t,first(p),first(q),two(p,p,xx),two(p,q,xy),two(q,q,yy)),axis=1)
    return mul(mask,raw)
class Lattice:
    def __init__(self,bank,d,m=4):
        self.centers=np.array([(i,j) for i in range(-m-1,m+2) for j in range(-m-1,m+2) if max(abs(i)-2,0)**2+max(abs(j)-2,0)**2<m*m])
        blocks=[]
        for a in range(0,len(bank.y),320):
            v=basis(bank,d,slice(a,a+320),m,self.centers);blocks.append(sparse.csr_matrix(v.reshape(-1,len(self.centers))))
        self.a=sparse.vstack(blocks,format='csr');self.shape=(len(bank.y),6,len(self.centers));self.m=m
    def __getitem__(self,item):
        ids,j=item if isinstance(item,tuple) else (item,slice(None));ids=np.asarray(ids);rows=(ids[:,None]*6+np.arange(6)[None,:]).ravel()
        return self.a[rows].toarray().reshape(len(ids),6,-1)[:,j]
    def add(self,Z,C):
        return np.stack([Z[i]+(self.a@v).reshape(self.shape[0],6,3) for i,v in enumerate(C)])
def old(bank,d,z):
    V=z['coeff'];centers=z['centers'];radii=z['radii']
    for j in range(0,len(bank.y),512):
        sl=slice(j,j+512);p=previous_fields(bank,sl,d,centers,radii);bank.z[:,sl]=previous_change(bank.z[:,sl],p,V)
    return bank
def upper(stored,x):
    q=max(sum(abs(Fraction.from_float(float(v))) for v in row) for row in x)
    return float(np.nextafter(float(Fraction.from_float(float(stored))+2*q),np.inf))
def candidates(z,r,ys,us,forced):
    ids,feet,gap=workids(z,r,ys,us);_,e,k=price(z,r);E=e.reshape(len(ys),len(us));F=set(feet)
    from scipy.ndimage import maximum_filter
    def local(x,keep):
        q=x.reshape(E.shape);ix=np.flatnonzero(q==maximum_filter(q,size=(5,7),mode=('nearest','wrap')));return ix[np.argsort(x[ix])[-keep:]]
    for q in k:F.update(local(q,45))
    return np.array(sorted(set(ids)|set(local(e,65))|forced)),np.array(sorted(F)),gap
def run(root,out):
    out.mkdir(exist_ok=True);d=Disk(root);f,=root.rglob('actual-local-world-fields-on-the-registered-cap-pair.npz');z=np.load(f);D=float(z['D0_upper']);M=z['polar']
    ys=np.unique(np.r_[0.,(np.arange(101)+.272)/101,np.arange(224,512,2)/512,np.arange(21)/21,1-1.8e-7]);us=TAU*(np.arange(129)+.719)/129
    w=old(Bank(d,ys,us,M),d,z);B=Lattice(w,d);ref=w.z;r=D/10;C=np.zeros((2,B.shape[-1],3));cur=ref;forced=set();history=[];stack=[];trust=.003
    p0,_,_=price(ref,r,True);print('RESTORED LOCALLY CHANGED PARENT',D,p0,'LATTICE',len(B.centers),B.a.nnz,flush=True)
    for n in range(20):
        ids,feet,peak=candidates(cur,r,ys,us,forced);dc,meta=solve(cur,B,ids,feet,C,r,.90*peak,trust);accepted=False;seen=set()
        if dc is not None:
            for j in range(10):
                alpha=2.**-j;c=C+alpha*dc;diam=upper(D,c[0])
                if diam>2.101:continue
                v=B.add(ref,c);pr,q,k=price(v,diam/10);seen.add(int(q.argmax()))
                if pr['peak']>=peak-1.5e-7 or not valid(pr):continue
                pr,_,_=price(v,diam/10,True)
                if not valid(pr):continue
                C=c;r=diam/10;cur=v;stack.append(C.copy());row=dict(step=n,alpha=alpha,D=diam,price=pr,proposal=meta);history.append(row)
                print('ACTUAL TWO GLOBAL PHYSICAL FIELDS',json.dumps(row),flush=True);accepted=True;trust=min(.006,trust*1.25);break
        added=len(seen-forced);forced|=seen
        if not accepted:
            if not added:trust*=.42
            print('REJECT FULL COVERED UPDATE',n,meta,'new sites',added,flush=True)
            if trust<1e-5:break
    yy=np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7]);uu=TAU*(np.arange(233)+.719)/233;f=old(Bank(d,yy,uu,M),d,z);bf=Lattice(f,d);base=price(f.z,D/10,True)[0]
    if abs(base['peak']-.0264285002839435)>3e-7:raise ValueError('different independent parent')
    best=None;held=[];besterr=base['peak']
    for ii in sorted(set(range(0,len(stack),3))|({len(stack)-1} if stack else set())):
        v=bf.add(f.z,stack[ii]);D1=history[ii]['D'];pp,e,k=price(v,D1/10,True);j=int(e.argmax());pp['peak_site']=[float(f.y[j]),float(f.u[j])];held.append((ii,D1,pp))
        if valid(pp) and pp['peak']<besterr:
            best=ii;besterr=pp['peak'];np.savez_compressed(out/'actual-globally-covered-independent-waist-cap-worlds.npz',coefficients=stack[ii],centers=B.centers,m=B.m,D0_upper=D1)
    (out/'global-independent-physical-cap-return.json').write_text(json.dumps(dict(history=history,held=held,best=best)));print('INDEPENDENT GLOBAL PHYSICAL RETURN',json.dumps(dict(before=base,best=best,held=held)),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
