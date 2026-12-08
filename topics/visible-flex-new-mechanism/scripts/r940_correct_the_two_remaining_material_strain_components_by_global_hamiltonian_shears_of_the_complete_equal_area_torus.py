"""Optimize a full-area-preserving material registration by compositions of global Hamiltonian shears on the equal-area torus."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import spline_filter
from scipy.optimize import minimize
from scipy.special import logsumexp
import geometry as E
import area_coords as ac
from joint_all import signed_witness

modes=4
nc=1+2*modes
nclock=7
def hats(t):
    v=t*(nclock-1);i=min(int(v),nclock-2);a=np.zeros(nclock);a[i]=i+1-v;a[i+1]=v-i;return a
def trig(x):
    f=[np.ones(len(x))];d=[np.zeros(len(x))];dd=[d[0]]
    for k in range(1,modes+1):
        a=2*np.pi*k;c=np.cos(a*x);s=np.sin(a*x)
        f.extend([c,s]);d.extend([-a*s,a*c]);dd.extend([-a*a*c,-a*a*s])
    return np.stack(f,1),np.stack(d,1),np.stack(dd,1)
def mapjet(z,coeff,save=False):
    x=z.copy();J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy();memo=[]
    for k,c in enumerate(coeff):
        i=k%2;j=1-i;f,d,dd=trig(x[:,j]);fp=d@c
        if save:memo.append((f,d,dd@c,fp,J[:,j].copy()))
        x[:,i]+=f@c;J[:,i]+=fp[:,None]*J[:,j]
    return x,J,memo
def reverse(L,Q,memo):
    L=L.copy();Q=Q.copy();a=np.zeros((4,nc))
    for k in range(3,-1,-1):
        i=k%2;j=1-i;f,d,fpp,fp,old=memo[k]
        v=np.einsum('pa,pa->p',Q[:,i],old);a[k]=f.T@L[:,i]+d.T@v
        L[:,j]+=L[:,i]*fp+v*fpp;Q[:,j]+=fp[:,None]*Q[:,i]
    return a
def forward(obj,p,rev):
    u=p[:,::-1] if rev else p;a=obj.maps[rev];x,y=u.T
    ax,b=a.alpha(x);zero=a.values(x,np.zeros_like(x),0)[:,0]
    beta=y+(a.values(x,y,0)[:,0]-zero)/(b*a.avg)
    z=np.column_stack([ax,beta])
    return z[:,::-1] if rev else z
def adj(G):
    out=G[...,::-1,::-1].copy();out[...,0,1]*=-1;out[...,1,0]*=-1;return out
class Field:
    def __init__(self,G,n,m):
        L=np.linalg.cholesky(G);q=np.stack([np.log(L[:,0,0]),L[:,1,0],np.log(L[:,1,1])],axis=1)
        self.n=n;self.m=m
        self.net=np.stack([spline_filter(z,order=5,mode='grid-wrap') for z in q.reshape(n,m,3).transpose(2,0,1)],axis=-1)
    def eval(self,x):
        q=E.Basis(x,self.n,self.m,1).jets(self.net);n=len(x)
        L=np.zeros((n,2,2));L[:,0,0]=np.exp(q[:,0,0]);L[:,1,0]=q[:,0,1];L[:,1,1]=np.exp(q[:,0,2])
        dL=np.zeros((n,2,2,2));dL[:,:,0,0]=q[:,1:,0]*L[:,None,0,0]
        dL[:,:,1,0]=q[:,1:,1];dL[:,:,1,1]=q[:,1:,2]*L[:,None,1,1]
        D=dL@L[:,None].swapaxes(-1,-2)
        return L@L.swapaxes(-1,-2),D+D.swapaxes(-1,-2)
def getmetric(field,z,coeff):
    x,J,records=mapjet(z,coeff,True);M,D=field.eval(x);G=J.swapaxes(1,2)@M@J
    return G,(J,records,M,D)
class Problem:
    def __init__(self,t,F,z,mp,anchors):
        self.t=t;self.F=F;self.z=z;self.mp=mp;self.anchors=anchors
    def cost(self,control,weight):
        C=np.r_[np.zeros(4*nc),control].reshape(nclock,4,nc);G=[];cache=[]
        for t,f in zip(self.t,self.F):
            d=np.einsum('k,kij->ij',hats(t),C);g,z=getmetric(f,self.z,d);G.append(g);cache.append(z)
        G=np.array(G);s=np.sqrt(np.linalg.det(G));N=G/s[...,None,None];A=adj(N)
        ia,ib=np.triu_indices(len(G),1)
        prod=.5*np.einsum('zpij,zpij->zp',A[ia],N[ib])-1
        beta=40;v=beta*prod
        ls=logsumexp(v)
        value=(ls-np.log(v.size))/beta+.18*prod.mean()
        ww=np.exp(v-ls)+.18/v.size
        S=np.zeros_like(G)
        for z,(i,j) in enumerate(zip(ia,ib)):
            S[i]+=.5*ww[z,:,None,None]*A[j];S[j]+=.5*ww[z,:,None,None]*A[i]
        S=(S-.5*np.einsum('tpij,tpij->tp',S,N)[...,None,None]*A)/s[...,None,None]
        grad=np.zeros_like(C)
        for i,(J,records,M,D) in enumerate(cache):
            t=self.t[i];g=S[i];left=J@g@J.swapaxes(1,2)
            lx=np.einsum('pij,paij->pa',left,D);lj=2*M@J@g
            z=reverse(lx,lj,records);a=hats(t)
            if self.mp.size and weight>0:
                d=np.einsum('k,kij->ij',a,C)
                xm,JJ,r=mapjet(self.mp,d,True);e=xm-self.anchors[i];e-=np.round(e)
                w=weight/(len(self.t)*len(self.mp));value+=w*np.sum(e*e)
                z+=reverse(2*w*e,np.zeros_like(JJ),r)
            grad+=a[:,None,None]*z
        reg=.002
        value+=reg*np.sum(np.diff(C,axis=0)**2)
        dr=2*reg*np.diff(C,axis=0);grad[:-1]-=dr;grad[1:]+=dr
        return float(value),grad[1:].ravel()
def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    C=np.load(src/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];world=E.World(src)
    original=json.loads((src/'rational-motion-physical-chord-and-pointwise-metric-of-the-changed-torus.json').read_text())
    ids=sorted({int(j) for side in original['signed'] for j in side['labels']})
    marked=np.array([[(i//47+.319)/41,(i%47+.319)/47] for i in ids])
    summaries=json.loads((src/'whole-area-material-registration-and-determinant-refinement.json').read_text())[-1]['results']
    rev=int(min(summaries,key=lambda q:q['upper'])['order']);ts=np.linspace(0,1,13)
    z0=ac.asgrid(49,53,0.);work=ac.asgrid(29,35,.219);fields=[];anchors=[];source=None
    for t in ts:
        obj=ac.Material(world,C,t,127,137)
        if source is None:source=obj.area
        _,G,_=obj.evaluate(z0,rev,source)
        fields.append(Field(G,49,53));anchors.append(forward(obj,marked,rev))
    anchors=np.array(anchors);P=Problem(ts,fields,work,anchors[0],anchors)
    q=np.zeros((nclock-1)*4*nc);rng=np.random.default_rng(450)
    u=.002*rng.normal(size=len(q));a=rng.normal(size=len(q));a/=np.linalg.norm(a)
    val,gr=P.cost(u,3.);fd=[]
    for h in (2e-6,4e-7):
        d=(P.cost(u+h*a,3.)[0]-P.cost(u-h*a,3.)[0])/(2*h);fd.append(float(abs(d-gr@a)))
    if min(fd)>1.e-5:raise ArithmeticError('physical area shear adjoint '+str(fd))
    history=[]
    def evaluate(q):
        coeff=np.r_[np.zeros(4*nc),q].reshape(nclock,4,nc);t=np.linspace(0,1,33);z=ac.asgrid(37,43,.191);data=[];mark=[];positions=[];A0=None;err=0.
        for t0 in t:
            obj=ac.Material(world,C,t0,149,157)
            if A0 is None:A0=obj.area
            k=np.einsum('k,kij->ij',hats(t0),coeff)
            x,J,_=mapjet(z,k);X,M,v=obj.evaluate(x,rev,A0);data.append(J.swapaxes(1,2)@M@J);err=max(err,v);positions.append(X)
            xm,_,_=mapjet(anchors[0],k);xx,_,_=obj.evaluate(xm,rev,A0)
            yy=E.Registered(world,t0,E.hats(t0)@C,ac.pos(marked)).Y*np.sqrt(A0/obj.area)
            mark.append(np.linalg.norm(xx-yy,axis=1).max())
        center,_=ac.center_stats(np.stack(data));witness=[signed_witness(positions[0],positions[-1],sg)['lower']/2.66478 for sg in (1,-1)]
        return dict(center=center,area_relative=err,motion=np.asarray(witness).tolist(),old_mark_max_error=float(max(mark)),
                    endpoint_old_mark_error=float(mark[-1]),coef_max=float(abs(coeff).max()))
    initial=evaluate(q)
    for weight in (1.,5.):
        f=minimize(lambda z:P.cost(z,weight),q,jac=True,method='L-BFGS-B',bounds=[(-.08,.08)]*len(q),
                   options=dict(maxiter=70,maxls=22,ftol=2e-10,gtol=2e-5,maxcor=10))
        q=f.x.copy();c=evaluate(q)
        history.append(dict(weight=weight,iterations=int(f.nit),fun=float(f.fun),status=int(f.status),held=c))
        print('actual refined complete Hamiltonian area shear',history[-1],flush=True)
        np.savez_compressed(out/'whole-area-Hamiltonian-shear-controls.npz',control=q,order=rev,marked_ids=ids,material=work)
    report=dict(order=rev,adjoint_fd=fd,initial=initial,stages=history)
    (out/'whole-area-Hamiltonian-material-and-physical-metric-results.json').write_text(json.dumps(report,indent=1))
    print('full area chart new registered physical comparison',report,flush=True)
if __name__=='__main__':main()
