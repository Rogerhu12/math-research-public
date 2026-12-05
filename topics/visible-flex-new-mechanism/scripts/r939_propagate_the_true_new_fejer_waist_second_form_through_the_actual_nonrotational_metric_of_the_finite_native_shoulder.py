"""Propagate changes of the second form of the actual finite native shoulder from a new equal-length marked waist."""
import argparse
import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.spatial.transform import Rotation
import r939_move_the_complete_pitched_polar_rims_agrees_with_the_true_initial_distances_to_the_new_equal_perimeter_waist as setup


def unit(Z):
    return Z/np.linalg.norm(Z,axis=-1,keepdims=True)


def matvec(R,X):
    return np.einsum('nij,nj->ni',R,X)


def frame(W):
    s,u=W[1:3];n=unit(np.cross(u,s));e=unit(s)
    return np.stack((e,np.cross(n,e),n),axis=-1)


def geometric(w):
    d=np.swapaxes(w[1:3],0,1);G=d@d.transpose(0,2,1);dual=np.linalg.solve(G,d)
    n=unit(np.cross(w[2],w[1]));second=np.einsum('ni,kni->kn',n,w[3:])
    L,M,N=second
    gam=np.einsum('nij,knj->kin',dual,w[3:])
    return dict(W=w,n=n,G=G,dual=dual,II=second,ga=gam,det=L*N-M*M)


class Fourier:
    def __init__(self,u):
        self.u=u;self.n=len(u);self.fr=np.fft.rfftfreq(self.n,1/self.n)

    def derivative(self,f,order=1):
        coeff=np.fft.rfft(f,axis=0)
        scale=(1j*self.fr)**order
        if order%2 and self.n%2==0:scale[-1]=0.
        return np.fft.irfft(coeff*scale.reshape((-1,)+(1,)*(coeff.ndim-1)),n=self.n,axis=0)

    def periodic(self,values,u,order):
        coeff=np.fft.rfft(values,axis=0)/self.n
        fac=2*np.exp(1j*(u[:,None]-self.u[0])*self.fr[None,:])*(1j*self.fr[None,:])**order
        fac[:,0]*=.5
        if self.n%2==0:fac[:,-1]*=.5
        return np.einsum('uk,k...->u...',fac,coeff).real


def rhs(q,piece,F):
    dN,dM=q
    L,M,N=piece['II'];det=piece['det'];ga=piece['ga']
    n=N+dN;m=M+dM
    if np.min(abs(n))<2.e-5 or np.any(n*N<=0) or np.max(abs(m))>1500:
        raise ArithmeticError('The actual continued angular second form has lost its nonzero branch.')
    # Algebraically the difference of L=(K detI+M^2)/N. This form vanishes
    # identically at the original shape even with finite precision input.
    dL=(2*M*dM+dM*dM-L*dN)/n
    rr=np.array([F.derivative(dM)+(ga[1,0]-ga[2,1])*dM+ga[1,1]*dN-ga[2,0]*dL,
                 F.derivative(dL)-ga[1,0]*dL+(ga[0,0]-ga[1,1])*dM+ga[0,1]*dN])
    Ds=dL[:,None]*piece['dual'][:,0]+dM[:,None]*piece['dual'][:,1]
    spin=np.cross(Ds,piece['n'])
    return rr,spin,dL


def hat(v):
    x,y,z=v.T;c=0.*x
    return np.stack((c,-z,y,z,c,-x,-y,x,c),axis=1).reshape(-1,3,3)


def one(W0,W1,W2,dt,F,q,R,Y):
    def tangent(V,O,sh):
        dq,spin,L=rhs(V,sh,F)
        return dq,O@hat(spin),matvec(O,sh['W'][1]),L
    a,b,c,_=tangent(q,R,W0)
    d,e,f,_=tangent(q+dt*a/2,R+dt*b/2,W1)
    g,h,j,_=tangent(q+dt*d/2,R+dt*e/2,W1)
    k,l,m,_=tangent(q+dt*g,R+dt*h,W2)
    QQ=q+dt*(a+2*d+2*g+k)/6;RR=R+dt*(b+2*e+2*h+l)/6
    RR=Rotation.from_matrix(RR).as_matrix()
    return QQ,RR,Y+dt*(c+2*f+2*j+m)/6


def coefficients(Y,R,q,sh,waist,F):
    _,_,dL=rhs(q,sh,F)
    w=sh['W']
    return np.stack((Y-w[0]-waist[0],matvec(R,w[1])-w[1],
                     matvec(R,w[3]+dL[:,None]*sh['n'])-w[3]))


def hermite_pair(l,r,h,t):
    # Power coefficients of the common endpoint position / velocity / acceleration.
    a,b,c=l[0],h*l[1],h*h*l[2]/2;z=r[0]-a-b-c;v=h*r[1]-b-2*c;k=h*h*r[2]-2*c
    d,e,f=10*z-4*v+k/2,-15*z+7*v-k,6*z-3*v+k/2
    return np.stack((a+t*(b+t*(c+t*(d+t*(e+t*f)))),
                     (b+t*(2*c+t*(3*d+t*(4*e+5*t*f))))/h,
                     (2*c+t*(6*d+t*(12*e+20*t*f)))/h**2))


def evaluate(wide,curve,tau,F,samples,controls,ss,us):
    waist=wide.raw(np.zeros(len(us)),us)
    wa=curve.apply(waist,tau,.018,.82)-waist
    out=[]
    for s in ss:
        ix=min(len(samples)-2,max(0,np.searchsorted(samples,s,side='right')-1))
        ds=samples[ix+1]-samples[ix];local=(s-samples[ix])/ds
        C=hermite_pair(controls[ix],controls[ix+1],ds,local)
        f0=F.periodic(C[0],us,0);fu=F.periodic(C[0],us,1);fuu=F.periodic(C[0],us,2)
        fs=F.periodic(C[1],us,0);fsu=F.periodic(C[1],us,1);fss=F.periodic(C[2],us,0)
        W=wide.raw(np.full(len(us),s),us)
        D=np.stack((wa[0]+f0,fs,wa[2]+fu,fss,fsu,wa[5]+fuu))
        out.append((W,W+D))
    return np.asarray(out).transpose(1,2,0,3,4)


def report(arr):
    old,new=arr
    def data(w):
        d=w[1:3].transpose(1,2,0,3);g=d@d.transpose(0,1,3,2);n=unit(np.cross(w[2],w[1]))
        M=np.einsum('suj,ksuj->ksu',n,w[3:])
        b=np.stack((M[0],M[1],M[1],M[2]),axis=-1).reshape(g.shape)
        li=np.linalg.inv(np.linalg.cholesky(g))
        return g,li,np.linalg.eigvalsh(li@b@li.transpose(0,1,3,2)),np.linalg.norm(np.cross(w[1],w[2]),axis=-1)
    _,C,_,_=data(old);g,_,cur,ar=data(new)
    mu=np.linalg.eigvalsh(C@g@C.transpose(0,1,3,2))
    return dict(grid=list(new.shape[1:3]),mu=[float(mu.min()),float(mu.max())],principal=[float(cur.min()),float(cur.max())],
                minimum_area=float(ar.min()),edge_mu_error=float(np.max(abs(mu[-1]-1))),max_radius=float(np.linalg.norm(new[0],axis=-1).max()))


def main(a,c):
    tt=time.perf_counter()
    curves=setup.curves;raw=curves.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=curves.v.yaw.receiver.old.ports.world.Wide(raw,2)
    row=next(k for k in json.loads((a.input/'waist_partial'/'summary.json').read_bytes())['retained'] if k['template']==0 and Fraction(k['phase'])==0)
    curve=setup.Curve(wide,np.asarray(row['weights'])/2**28,Fraction(row['phase']),20)
    ring=23;smax=float(wide.grid[ring]);all_info=dict(family='template-0 moving equal-perimeter ring',end=smax,layouts=[])
    def save():
        all_info['seconds']=time.perf_counter()-tt
        (a.out/'summary.json').write_text(json.dumps(all_info,allow_nan=False)+'\n')
    for name,N,steps,shift in [('work',384,184,0.),('held',768,368,.371)]:
        u=2*np.pi*(np.arange(N)+shift)/N;F=Fourier(u)
        # Include every original native radial knot and every requested RK midpoint.
        # This permits independent one-sided diagnostics on each original polynomial.
        stops=np.unique(np.r_[np.linspace(0.,smax,steps+1),wide.grid[:ring+1]])
        stops=stops[np.r_[True,np.diff(stops)>2.e-12]]
        grid=np.empty(2*len(stops)-1);grid[::2]=stops;grid[1::2]=(stops[:-1]+stops[1:])/2
        base=[geometric(wide.raw(np.full(N,s),u)) for s in grid]
        determinant=np.array([b['det'] for b in base]);curvature=determinant/np.array([np.linalg.det(b['G']) for b in base])
        info=dict(name=name,n=N,radial=len(stops),initial_K=[float(curvature.min()),float(curvature.max())],
                  positive_fraction=float(np.mean(curvature>1.e-10)),times=[])
        all_info['layouts'].append(info);save()
        for t in (0.,.25,.5,.75,1.):
            original=base[0]['W'];changed=curve.apply(original,t,.018,.82)
            init=geometric(changed)
            q=np.stack((init['II'][2]-base[0]['II'][2],init['II'][1]-base[0]['II'][1]))
            R=frame(changed)@frame(original).transpose(0,2,1);Y=changed[0].copy();delta=changed-original
            controls=[coefficients(Y,R,q,base[0],delta,F)];reason=None;maximum_cfl=0.
            for ix,dt in enumerate(np.diff(stops)):
                h=base[2*ix];m=h['II'][1]+q[1];n=h['II'][2]+q[0]
                maxspeed=np.max((abs(m)+np.sqrt(np.maximum(-h['det'],0.)))/np.maximum(abs(n),1.e-12))
                cfl=float(maxspeed*dt*N/(2*np.pi));maximum_cfl=max(maximum_cfl,cfl)
                if cfl>.69:reason='stopped before the next RK step at the true characteristic speed';break
                try:
                    q,R,Y=one(h,base[2*ix+1],base[2*ix+2],dt,F,q,R,Y)
                    controls.append(coefficients(Y,R,q,base[2*ix+2],delta,F))
                except ArithmeticError as exc:reason=str(exc);break
            count=len(controls);ss=stops[:count];C=np.asarray(controls)
            if count<2:info['times'].append(dict(t=t,reason=reason,finished=0));save();continue
            # At s=0 the true clamped native collar has W_s=e_z and W_ss=0. Enforce the
            # exact zero jet of the finite correction; the true waist change remains explicit.
            seal=float(np.max(abs(C[0])));C[0]=0.
            uu=2*np.pi*(np.arange(2*N//3+7)+.219)/(2*N//3+7)
            # Independent physical grid, including the entire front curve at the achieved time.
            radial=np.unique(np.r_[np.linspace(0.,ss[-1],18),ss[1::max(1,count//8)],ss[-1]])
            ar=evaluate(wide,curve,t,F,ss,C,radial,uu)
            rec=dict(t=t,finished=float(ss[-1]),fraction=float(ss[-1]/smax),steps=count-1,reason=reason,max_cfl=maximum_cfl,
                     true_initial_seal=seal,actual=report(ar))
            if t in (.5,1.):
                fp=a.out/f'{name}-new-true-Fejer-waist-native-shoulder-{t}.npz'
                np.savez_compressed(fp,s=ss,u=u,displacement_jets=C,physical_s=radial,physical_u=uu,physical_W=ar[1])
                rec['saved']=[fp.name,fp.stat().st_size,hashlib.sha256(fp.read_bytes()).hexdigest()]
            info['times'].append(rec);save()
    all_info['complete']=True;save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
