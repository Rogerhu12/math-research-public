"""Find a real global second angular mode, then correct its full quadratic strain at finite amplitudes."""
import os
import json
from pathlib import Path
from math import comb
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import brentq

B=.5704
L=.2415
v=Polynomial([0,1])
p0=B*sum(a*comb(4,j)*v**(2*j+3)*(1-v*v)**(4-j)
       for j,a in enumerate((1.4375,.546,.502,.565,1.)))
p1=p0.deriv()*(1-v*v)
def smooth(t):
    t=np.clip(t,0,1)
    return t**3*(10+t*(-15+6*t)),30*t**2*(1-t)**2
def potential(x,lam):
    t=np.tanh(x);b=(x-.23)/.70
    a=np.clip(b,0,1)
    p=p0(t)+lam*64*a**3*(1-a)**3
    dp=p1(t)+lam*(192/.70)*a**2*(1-a)**2*(1-2*a)
    z,zp=smooth(x-5.)
    P=p*(1-z)+B*z
    Px=dp*(1-z)+(B-p)*zp
    return P,Px,Px/2-P*P
def linear_mode(j,lam,start,end,y0,dense=False,fast=False):
    def rhs(x,y):
        return [y[1],-j*j*potential(x,lam)[2]*y[0]]
    iv=solve_ivp(rhs,(start,end),y0,method='DOP853',
                rtol=1e-8 if fast else 3e-12,atol=1e-11 if fast else 4e-14,
                dense_output=dense)
    if not iv.success:
        raise ValueError(iv.message)
    return iv
def candidates(odd):
    records=[];roots=[]
    for m in range(14,91,4):
        init=[0.,1.] if odd else [1.,0.]
        a,b=.23,.93
        l=linear_mode(m,0,0.,a,init).y[:,-1]
        r=linear_mode(m,0,6.,b,[1.,-m*B]).y[:,-1]
        r=r/np.linalg.norm(r)
        def test(lam,fast):
            t=linear_mode(m,lam,a,b,l,fast=fast).y[:,-1]
            t=t/np.linalg.norm(t)
            return t[0]*r[1]-t[1]*r[0]
        ls=np.linspace(-.075,.075,17)
        vals=[test(k,True) for k in ls]
        local=[]
        for e1,e2,f1,f2 in zip(ls[:-1],ls[1:],vals[:-1],vals[1:]):
            if f1*f2>0:continue
            fl,fr=test(e1,False),test(e2,False)
            if fl*fr>0:continue
            sol=brentq(lambda k:test(k,False),e1,e2,xtol=2e-14,rtol=2e-14)
            local.append(float(sol))
        records.append(dict(m=m,bracket_count=len(local),coefficients=local))
        roots.extend((abs(z),m,z) for z in local)
        if m>=30 and len(roots)>=4:break
    if not roots:return records,None
    # Actual high-nodal endpoint is chosen once, with priority on a small physical change.
    shortlist=sorted(roots,key=lambda row:row[0]+.00012*(row[1]-14))
    return records,shortlist[0][1:]

class Mother:
    def __init__(self,m,lam,odd):
        self.m=m;self.lam=lam;self.odd=odd
        def rhs(x,V):
            u,lr,z,lh=V
            p,dp,Q=potential(x,lam)
            return [-Q-u*u,-u,np.exp(2*lr)*L,-2*p]
        self.iv=solve_ivp(rhs,(0,6),[0.,0.,0.,0.],method='DOP853',
                          rtol=1e-12,atol=3e-15,dense_output=True)
        if not self.iv.success:raise ValueError(self.iv.message)
        self.cut=1.1
        self.left=linear_mode(m,lam,0,self.cut,[0.,1.] if odd else [1.,0.],True)
        self.right=linear_mode(m,lam,6.,self.cut,[1.,-m*B],True)
        l,r=self.left.y[:,-1],self.right.y[:,-1]
        self.coeff=np.dot(l,r)/np.dot(r,r)
        self.check=np.linalg.norm(l-self.coeff*r)/np.linalg.norm(l)
        if self.check>2e-6:
            raise ValueError('independent radial cut failed')
    def data(self,x):
        m=self.m
        u,lr,z,lh=self.iv.sol(np.minimum(x,6))
        P,Px,Q=potential(x,self.lam)
        im=x>=6;v=B*(x[im]-6)
        u0,lr0,z0,lh0=self.iv.y[:,-1]
        den=1+u0*np.tanh(v)/B
        u[im]=B*(np.tanh(v)+u0/B)/den
        lr[im]=lr0-np.log(np.cosh(v)*den)
        z[im]=z0+L*np.exp(2*lr0)*np.tanh(v)/(B*den)
        lh[im]=lh0-2*v
        h=np.exp(lh)
        w=np.zeros_like(x);wx=w.copy()
        ml=x<=self.cut;mr=(x>self.cut)&(~im)
        if ml.any():w[ml],wx[ml]=self.left.sol(x[ml])
        if mr.any():w[mr],wx[mr]=self.coeff*self.right.sol(x[mr])
        w[im]=self.coeff*np.exp(-m*v);wx[im]=-m*B*w[im]
        return dict(x=x,u=u,r=np.exp(lr),z=z,Q=Q,
                    modes=[(2,h,-2*P*h),(m,w,wx)])
def vec(r,s,z):
    return np.stack(np.broadcast_arrays(r,s,z),axis=-1)
def dot(x,y):return np.sum(x*y,axis=-1)
def raw(geo,q,psi,scale_high):
    r,u,z,Q=(geo[k] for k in ('r','u','z','Q'))
    rp=-u*r;zp=L*r*r
    zero=np.zeros((len(r),len(q)));col=lambda v:v[:,None]
    base=[vec(col(r)+zero,zero,col(z)+zero),vec(col(rp)+zero,zero,col(zp)+zero),
          vec(zero,col(r)+zero,zero)]
    Y=[np.zeros_like(base[0]) for _ in range(3)]
    for j,h,dh in geo['modes']:
        phase=0 if j==2 else psi
        w=(1-scale_high) if j==2 else scale_high
        co=w*np.cos(j*q+phase);sn=w*np.sin(j*q+phase)
        a=r*h;ax=r*(dh-u*h)
        b=(u*h-dh/j**2)/L;bx=(u*dh-u*u*h)/L
        Y[0]+=vec(col(a)*co,-col(a)*sn/j,col(b)*co)
        Y[1]+=vec(col(ax)*co,-col(ax)*sn/j,col(bx)*co)
        Y[2]+=vec(-(j-1/j)*col(a)*sn,zero,-j*col(b)*sn)
    return base,Y
class Basis:
    def __init__(self,geo,j,odd,n):
        x,r,u=geo['x'],geo['r'],geo['u'];self.n=n;self.j=j
        # Independent compact radial splines in tanh(Bx)^2; the exact polar factors are retained.
        z=np.tanh(B*x);s=1/np.cosh(B*x);t=z*z
        loc=np.linspace(0,1,n-4+1)
        loc=np.tanh(B*(np.exp(np.log(1+8)*loc)-1))**2
        knots=np.r_[np.zeros(5),loc[1:-1],np.ones(5)]
        nbase=len(knots)-5;self.n=nbase
        sp=BSpline(knots,np.eye(nbase),4)
        b0=sp(t);d0=sp(t,1)*(2*B*z*s*s)[:,None]
        def sector(p,par):
            scale=.07;w=(s/np.sqrt(s*s+scale*scale))**p
            wp=-B*p*z*scale**2/(s*s+scale**2)*w
            if par:w,wp=w*z,wp*z+B*w*s*s
            return b0*w[:,None],d0*w[:,None]+b0*wp[:,None]
        columns=[];dcols=[]
        for p,coeff,par in [
            (abs(j+1),(1/2,-.5j,0),odd),(abs(j-1),(1/2,.5j,0),odd),
            (j,(0,0,1),not odd)]:
            vv,dd=sector(p,par)
            cc=np.array(coeff)
            columns.append(vv[...,None]*cc);dcols.append(dd[...,None]*cc)
        self.val=np.concatenate(columns,axis=1)
        self.dx=np.concatenate(dcols,axis=1)
        self.dq=1j*j*self.val.copy()
        self.dq[...,0]-=self.val[...,1];self.dq[...,1]+=self.val[...,0]
        rp=-r*u;zp=L*r*r
        self.Es=rp*rp+zp*zp;self.Gs=r*r
        p,c=rp[:,None],zp[:,None]
        self.A=np.stack([2*(p*self.dx[...,0]+c*self.dx[...,2])/self.Es[:,None],
                  (p*self.dq[...,0]+c*self.dq[...,2]+r[:,None]*self.dx[...,1])
                  /np.sqrt(self.Es*self.Gs)[:,None],
                  2*r[:,None]*self.dq[...,1]/self.Gs[:,None]])
    def resolve(self,T):
        jj=self.j;norm=np.stack((self.Es,np.sqrt(self.Es*self.Gs),self.Gs))
        f=np.fft.fft(T,axis=2)[:,:,jj]/T.shape[2]/norm
        A=self.A.reshape(3*len(self.Es),-1);rhs=f.ravel()
        norms=np.maximum(np.linalg.norm(A,axis=0),1e-16)
        coeff,res,rank,s=np.linalg.lstsq(A/norms,rhs,rcond=1e-12)
        coeff/=norms
        return coeff,int(rank),float(np.max(abs(A@coeff-rhs)))
    def field(self,coeff,q):
        def get(mat):
            z=np.einsum('xab,a->xb',mat,coeff)
            return (1 if self.j==0 else 2)*np.real(z[:,None,:]*np.exp(1j*self.j*q)[None,:,None])
        return [get(mat) for mat in (self.val,self.dx,self.dq)]
def metric(V):
    return np.array([dot(V[1],V[1]),dot(V[1],V[2]),dot(V[2],V[2])])
def relative(g,gbase):
    E,F,G=gbase
    # Base is a surface of revolution; the mixed reference row vanishes identically.
    xx=(g[0]-E)/E;vv=(g[2]-G)/G;off=(g[1]-F)/np.sqrt(E*G)
    a=.5*abs(xx+vv)+np.hypot(.5*(xx-vv),off)
    return float(np.max(a)),float(np.sqrt(np.mean(a*a)))
def main():
    odd=os.environ['FAMILY_WORD']=='odd'
    searches,choice=candidates(odd)
    records=[];saved={}
    if choice is None:
        Path('coupled_branch.json').write_text(json.dumps(dict(searches=searches,guard='no full mode bracket'))+'\n')
        np.savez_compressed('coupled_branch.npz',**saved);print('NO_MODE',searches,flush=True);return
    m,lam=choice
    mother=Mother(m,lam,odd);scale=.36/m**2
    print('MODE_SELECTED',m,lam,mother.check,flush=True)
    test_x=np.unique(np.r_[np.linspace(0,2.5,100),np.linspace(2.5,6,70),
                                np.linspace(6,15,77)])
    nqa=4*m+19;q_a=2*np.pi*np.arange(nqa)/nqa
    fine=mother.data(test_x)
    for n,nx in [(10,54),(17,89)]:
        train=mother.data(np.unique(np.r_[np.linspace(0,2.5,nx),np.linspace(2.5,6,nx//2),
                                               np.linspace(6,15,nx//2)]))
        q=2*np.pi*(np.arange(4*m+9))/(4*m+9)
        indices=[0,4,m-2,m+2,2*m]
        def bases(data):
            return {j:Basis(data,j,odd and j in (m-2,m+2),n) for j in indices}
        tr,au=bases(train),bases(fine)
        for index_phi in range(6 if odd else 3):
            phi=[0.,np.pi/4,np.pi/2][index_phi%3]+(np.pi if index_phi>=3 else 0.)
            X,Y=raw(train,q,phi,scale);T=-metric(Y)
            x,y=raw(fine,q_a,phi,scale)
            correction=[np.zeros_like(x[0]) for _ in range(3)]
            left=[];ranks=[]
            for j in indices:
                coef,rank,err=tr[j].resolve(T)
                z=au[j].field(coef,q_a);left.append(err);ranks.append(rank)
                for i in range(3):correction[i]+=z[i]
                saved['coeff_'+str((n,phi,j))]=coef
            gbase=metric(x)
            for A in (.01,.05,.10,.20,.332):
                f=[p+A*v+A*A*w for p,v,w in zip(x,y,correction)]
                before,brms=relative(metric([p+A*v for p,v in zip(x,y)]),gbase)
                after,arms=relative(metric(f),gbase)
                midscale=float(np.max(np.linalg.norm(f[0],axis=-1)))
                record=dict(radial_basis=n,phi=phi,phase_pair=index_phi%3,reflected_half=index_phi>=3,A=A,linear_only=before,
                       corrected=after,rms=arms,projection=max(left),ranks=ranks,
                       twice_max_radius=2*midscale)
                print('COUPLED_GRAM',json.dumps(record,allow_nan=False),flush=True)
                records.append(record)
        for ip in range(3):
            for A in (.01,.05,.10,.20,.332):
                pair=[z for z in records if z['radial_basis']==n and z['phase_pair']==ip and z['A']==A]
                print('FULL_MERIDIAN',n,ip,A,max(z['corrected'] for z in pair),flush=True)
        Path('coupled_branch.json').write_text(json.dumps(dict(searches=searches,selected=[m,lam],
                independent_cut=mother.check,high_ratio=scale,rows=records),allow_nan=False)+'\n')
        np.savez_compressed('coupled_branch.npz',**saved)
if __name__=='__main__':
    main()
