"""A closed carrier with a real transverse excursion, a two-sided tube, and matched mirror meridians."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import Delaunay
from rounded_disk_source import RoundedReleasedDisk, const, lift, mul, smooth
from complete_green_ranges import solve,integrate

H=1.081
R=.940
B=.530
eta=.045
delta=.08
window=.04
D=1-delta/2


def positive_integral(x):
    u=np.clip(x,0.,1.)
    return 2.5*u**4-3*u**5+u**6+np.maximum(x-1.,0.)


def meridian(t,L):
    a=1-delta*positive_integral(t/delta)/D
    y=H+L*delta*(positive_integral(np.array(1/delta))-positive_integral((1-t)/delta))/D
    g,h,k=smooth(t/delta);p,q,j=smooth((1-t)/delta)
    return (a,-g/D,-h/(D*delta),-k/(D*delta**2)),(y,L*p/D,-L*q/(D*delta),L*j/(D*delta**2))


def expansion(y):
    d=np.maximum(y-H,0);u=np.minimum(1,d/window);tail=np.maximum(d-window,0)
    p,dp,_=smooth(d/window)
    w=B*(window**2*(.5*u**5-.5*u**6+u**7/7)+window*.5*tail+.5*tail**2)
    w1=B*window*positive_integral(d/window)
    return w,w1,B*p,B*dp/window


def one_dimensional(t,L,A,b):
    (a,ad,_,_),(y,yd,_,_)=meridian(t,L)
    w,wp,_,_=expansion(y)
    vx=np.hypot((A-R)*ad+eta*wp*yd,yd)
    vz=np.hypot((b-R)*ad+wp*yd,yd)
    box=np.sqrt(y*y+((A-R)*a+eta*w)**2+((b-R)*a+w)**2)
    return vx,vz,box


def lengths(L,A,b,order=64):
    from numpy.polynomial.legendre import leggauss
    split=[0.,delta,1-delta,1.]
    split.append(brentq(lambda t:meridian(t,L)[1][0]-H-window,0,1))
    k,v=leggauss(order);sums=np.zeros(2)
    for l,r in zip(sorted(split),sorted(split)[1:]):
        x,z,_=one_dimensional((l+r)/2+(r-l)/2*k,L,A,b)
        sums+=(r-l)/2*np.array([v@x,v@z])
    width=expansion(H+L)[0]
    return H+sums+np.array([eta,1])*width+R*np.pi/2


def row(z,i=2):
    out=const(z[0],len(z[0]));out[:,i]=z[1];out[:,5 if i==2 else 3]=z[2]
    return out


def inverse_sqrt(x):
    v=x[:,0]
    if np.min(v)<=0:raise ArithmeticError('singular regular material chart')
    return lift(x,v**-.5,-.5*v**-1.5,.75*v**-2.5)


class BroadCarrier:
    def __init__(self,waist,L):
        self.waist=waist;self.L=L

    def field(self,s,t):
        u,idx=np.unique(s,return_inverse=True)
        z,n=self.waist.waist_complex(u);z=z[idx];n=n[idx]
        core=z-R*n
        support=mul(core.real,n.real)+mul(core.imag,n.imag)
        he2=eta**2*mul(n.real,n.real)+mul(n.imag,n.imag)
        inv=inverse_sqrt(he2);he=mul(he2,inv)
        e=eta**2*mul(n.real,inv)+1j*mul(n.imag,inv)
        a,y=meridian(t,self.L);aa=row(a);yy=row(y);ap=row(a[1:]);yp=row(y[1:])
        w,wp,wpp,wppp=expansion(y[0]);ww=lift(yy,w,wp,wpp);w1=lift(yy,wp,wpp,wppp)
        c=mul(aa,core)+mul(ww,e)
        horiz=mul(yp,n)
        ny=-mul(ap,support)-mul(mul(w1,yp),he)
        fix=inverse_sqrt(mul(horiz.real,horiz.real)+mul(horiz.imag,horiz.imag)+mul(ny,ny))
        nz=mul(horiz,fix);nv=mul(ny,fix)
        world=np.stack(((c+R*nz).real,yy+R*nv,(c+R*nz).imag),-1)
        normal=np.stack((nz[:,0].real,nv[:,0],nz[:,0].imag),axis=-1)
        return world,normal

    def compute(self,na,nr,out,slot):
        s=np.arange(na)*self.waist.period/na
        z,n=self.waist.waist_complex(s)
        yh=np.linspace(0,H,max(12,nr//3)+1)[:-1]
        vs=np.broadcast_to(z[:,0],(len(yh),na))
        cyl=np.stack((vs.real,np.broadcast_to(yh[:,None],vs.shape),vs.imag),axis=-1)
        tt=np.unique(np.r_[np.linspace(0,1,nr+1),np.linspace(0,delta,nr//4+1),np.linspace(1-delta,1,nr//4+1)])
        blocks=[];nodes=[]
        for tv in tt:
            w,no=self.field(s,np.full(na,tv));blocks.append(w);nodes.append(no)
        W=np.stack(blocks);N=np.stack(nodes)
        P=W[:,:,0];rings=np.concatenate((cyl,P))
        ix=np.arange(rings.shape[0]*na).reshape(-1,na)
        a=ix[:-1];b=np.roll(a,-1,axis=1);d=ix[1:];c=np.roll(d,-1,axis=1)
        faces=[np.stack((a,b,c),-1).reshape(-1,3),np.stack((a,c,d),-1).reshape(-1,3)]
        w=expansion(H+self.L)[0];rim=P[-1][:,[0,2]]/[eta*w,w]
        seed=np.arange(-1.,1.01,2/(na//4));I,J=np.meshgrid(seed,seed)
        inner=np.stack((I.ravel(),J.ravel()),axis=-1);norm=np.linalg.norm(inner,axis=1)
        inner=inner[(norm<1-2/na)&(norm>1.e-4)]
        inner=np.vstack((inner,[0.,0.]));plane=np.vstack((rim,inner));tri=Delaunay(plane).simplices
        remap=np.r_[ix[-1],np.arange(len(rings)*na,len(rings)*na+len(inner))]
        faces.append(remap[tri]);xy=inner*[eta*w,w];top=np.column_stack((xy[:,0],np.full(len(inner),H+self.L+R),xy[:,1]))
        V=np.vstack((rings.reshape(-1,3),top));F=np.concatenate(faces)
        u,gn,ar,rep=solve(V,F,na);levels,left,right,price=integrate(V,F,u,gn,ar);rep.update(price)
        T=W[:,:,1:3];G=T@T.swapaxes(-1,-2);K=np.empty_like(G)
        for j,(i,k) in enumerate(((0,0),(0,1),(1,1))):
            K[:,:,i,k]=K[:,:,k,i]=np.sum(W[:,:,3+j]*N,axis=-1)
        Linv=np.linalg.inv(np.linalg.cholesky(G));curv=np.linalg.eigvalsh(Linv@K@Linv.swapaxes(-1,-2))
        rep.update(L=self.L,na=na,nr=nr,top_core_halfwidth=float(w),sample_D=float(2*np.linalg.norm(V,axis=1).max()),
          min_rank=float(np.linalg.eigvalsh(G).min()),max_kappa=float(abs(curv).max()),min_K=float(curv.prod(axis=-1).min()),
          max_K=float(curv.prod(axis=-1).max()),endpoint_tangent_six_error=float(abs(W[0,:,0]-np.column_stack((z[:,0].real,np.full(na,H),z[:,0].imag))).max()))
        print('BROAD_TRUE_COMPLETE_HEMISPHERE',json.dumps(rep,allow_nan=False),flush=True)
        np.savez_compressed(out/f'broad-complete-green-and-material-{slot}.npz',V=V,F=F,green=u,levels=levels,
             coarea_left=left,coarea_right=right,s=s,t=tt,wall_y=yh,wall_waist_six=z,ring_six=W,
             outward=N,upper_plane_cartesian_vertices=top,regular_plane_two_jets=np.array([[0,H+self.L+R,0],[1,0,0],[0,0,1],[0,0,0],[0,0,0],[0,0,0]]),
             lower_reflection=np.array([1.,-1.,1.]),report=json.dumps(rep))
        return rep


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    waist=RoundedReleasedDisk(root,P,cfg);x,_,_=waist.gamma(np.array([0.,P/4]));A=x[0,0];b=x[1,2]
    f=lambda L:np.diff(lengths(L,A,b))[0]
    L=brentq(f,2.1,2.32,xtol=1e-14)
    ax=lengths(L,A,b,100);k=np.linspace(0,1,40001);box=one_dimensional(k,L,A,b)[2]
    print('BROAD_ACTUAL_MERIDIAN_ROOT',json.dumps(dict(A=A,b=b,L=L,lengths=ax.tolist(),bracket=[f(2.1),f(2.32)],
            sample_corebox_D=2*(R+box.max()),weak_core_side=expansion(H+L)[0],R=R)),flush=True)
    ob=BroadCarrier(waist,L)
    ts=np.array([.012,.06,.19,.47,.83,.963,.988]);ss=P*np.linspace(.013,.412,len(ts));jets,_=ob.field(ss,ts)
    err=0.
    for d in range(2):
        h=1e-7;q=np.zeros_like(ss);q[:]=h;ds=q if d==0 else 0;dt=q if d==1 else 0
        fd=(ob.field(ss+ds,ts+dt)[0]-ob.field(ss-ds,ts-dt)[0])/(2*h)
        for j,k in enumerate((1+d,3+d,4+d)):
            err=max(err,float(np.max(abs(fd[:,j]-jets[:,k])/(1+abs(jets[:,k])))))
    print('BROAD_WORLD_SIX_DIFFERENCE',err,flush=True)
    if err>.003:raise ArithmeticError('world two-jet difference')
    for j,(na,nr) in enumerate(cfg['grids']):ob.compute(na,nr,out,j)


if __name__=='__main__':main()
