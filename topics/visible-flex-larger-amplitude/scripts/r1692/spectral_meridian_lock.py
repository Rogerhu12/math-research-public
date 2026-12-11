"""Compute the first unconjugated modal locking projection on complete, matched meridians."""
import os
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import two_modes as prev

B=prev.B
L=prev.L
m=38
cut=1.1
reference_lambda=.015427137810255242
original=prev.potential


def install(sigma):
    def potential(x,lam):
        p,dp,_=original(x,lam)
        v=np.clip((x-.98)/.54,0,1)
        shape=64*v**3*(1-v)**3
        ds=(192/.54)*v**2*(1-v)**2*(1-2*v)
        p=p+sigma*shape
        dp=dp+sigma*ds
        return p,dp,dp/2-p*p
    prev.potential=potential


def ode(j,lam,x0,x1,state,dense=False,fast=False):
    def rhs(x,y):
        Q=prev.potential(x,lam)[2]
        return [y[1],-j*j*Q*y[0]]
    y=solve_ivp(rhs,(x0,x1),state,method='DOP853',rtol=1e-9 if fast else 2e-13,
                atol=2e-12 if fast else 2e-15,dense_output=dense)
    if not y.success:raise ValueError(y.message)
    return y


def match(lam,fast=False):
    left=ode(m,lam,0,cut,[1,0],fast=fast).y[:,-1]/[1,m]
    right=ode(m,lam,6,cut,[1,-m*B],fast=fast).y[:,-1]/[1,m]
    return (left[0]*right[1]-left[1]*right[0])/np.linalg.norm(left)/np.linalg.norm(right)


def root(sigma):
    if abs(sigma)<1e-15:return reference_lambda,[]
    grid=reference_lambda+np.linspace(-.034,.034,35)
    vals=[match(k,True) for k in grid]
    brackets=[(a,b) for a,b,f,g in zip(grid,grid[1:],vals,vals[1:]) if f*g<0]
    brackets.sort(key=lambda ab:abs(sum(ab)/2-reference_lambda))
    for a,b in brackets:
        if match(a)*match(b)<0:
            return brentq(match,a,b,xtol=1e-14,rtol=2e-14),brackets
    return None,brackets


def fund(j,lam,x):
    lo=ode(j,lam,0,6,[1,0],True)
    hi=ode(j,lam,6,0,[1,-j*B],True)
    w=lo.sol(cut);v=hi.sol(cut)
    scale_l=np.hypot(w[0],w[1]/j);scale_r=np.hypot(v[0],v[1]/j)
    wr=(w[0]*v[1]-w[1]*v[0])/(scale_l*scale_r)
    f=lo.sol(np.minimum(x,6))/scale_l
    h=hi.sol(np.minimum(x,6))/scale_r
    tail=x>6
    t=j*B*(x[tail]-6)
    a,b=lo.y[:,-1]/scale_l
    pos=.5*(a+b/(j*B))*np.exp(t);neg=.5*(a-b/(j*B))*np.exp(-t)
    f[:,tail]=[pos+neg,j*B*(pos-neg)]
    v=np.exp(-t)/scale_r
    h[:,tail]=[v,-j*B*v]
    return f,h,wr


def angular(Z,j):
    V=1j*j*Z
    V[:,0]-=Z[:,1]
    V[:,1]+=Z[:,0]
    return V


def dot(a,b):
    # The top temporal/angular coefficient uses a bilinear, unconjugated dot product.
    return np.einsum('ib,ib->i',a,b)


def norm(P,U,V,E,G):
    return max(np.max(np.linalg.norm(P,axis=1)),np.max(np.linalg.norm(U,axis=1)/np.sqrt(E)),
               np.max(np.linalg.norm(V,axis=1)/np.sqrt(G)),1e-300)


class SpectralGrid:
    def __init__(self,degree,end):
        from numpy.polynomial.chebyshev import chebvander,chebint,chebval
        parts=[0.,.23,.93,.98,1.1,1.52,2.55,5.,6.,end]
        cuts=[0.]
        for a,b in zip(parts,parts[1:]):
            p=max(1,int(np.ceil((b-a)/( .13 if b<=6 else .20))))
            cuts.extend(np.linspace(a,b,p+1)[1:])
        cuts=np.asarray(cuts)
        z=-np.cos(np.pi*np.arange(degree+1)/degree)
        z[0],z[-1]=-1,1
        coeff=np.linalg.inv(chebvander(z,degree))
        integ=np.column_stack([chebval(z,chebint(coeff[:,i],lbnd=-1)) for i in range(degree+1)])
        integ[0]=0.
        self.M=integ.astype(np.longdouble)
        self.width=np.diff(cuts).astype(np.longdouble)/2
        cells=cuts[:-1,None]+np.diff(cuts)[:,None]*(1+z[None])/2
        cells[:,0]=cuts[:-1];cells[:,-1]=cuts[1:]
        self.index=degree*np.arange(len(cuts)-1)[:,None]+np.arange(degree+1)[None]
        self.x=np.r_[cells[0,0],cells[:,1:].ravel()]
    def cumulative(self,f,forward):
        a=np.asarray(f,dtype=np.longdouble)[self.index]
        if not forward:a=a[:,::-1]
        local=(a@self.M.T)*self.width[:,None]
        full=local[:,-1]
        if forward:
            prefix=np.r_[np.longdouble(0),np.cumsum(full[:-1],dtype=np.longdouble)]
            rows=local+prefix[:,None]
        else:
            suffix=np.r_[np.cumsum(full[:0:-1],dtype=np.longdouble)[::-1],np.longdouble(0)]
            rows=local[:,::-1]+suffix[:,None]
        return np.r_[rows[0,0],rows[:,1:].ravel()]
    def integral(self,f):
        return self.cumulative(f,True)[-1]


def run(lam,initial,nx,end):
    grid=SpectralGrid(nx,end)
    x=grid.x
    geo=initial.data(x)
    u,r,Q=geo['u'],geo['r'],geo['Q']
    r2=r*r
    rp=-u*r;zp=L*r2
    E=rp*rp+zp*zp;G=r2
    j,h,hp=geo['modes'][0]
    a=r*h;b=(u*h-hp/4)/L
    ax=r*(hp-u*h);bx=(u*hp-u*u*h)/L
    v=.166*np.stack((a,1j*a/j,b),axis=-1);ux=.166*np.stack((ax,1j*ax/j,bx),axis=-1)
    uq=angular(v,j);n0=norm(v,ux,uq,E,G)
    fields={1:(v/n0,ux/n0,uq/n0)}
    scales={1:np.log(n0)}
    history=[]
    for n in range(2,20):
        j=2*n
        shift=max(scales[p]+scales[n-p] for p in range(1,n))
        e=np.zeros(len(x),complex);f=e.copy();ell=e.copy();dl=e.copy()
        for p in range(1,n):
            q=n-p
            weight=np.exp(scales[p]+scales[q]-shift)
            _,up,vp=fields[p];_,uq,vq=fields[q]
            e-=weight*dot(up,uq);f-=weight*dot(up,vq);ell-=weight*dot(vp,vq)
            dl-=weight*(dot(angular(up,2*p),vq)+dot(vp,angular(uq,2*q)))
        if max(np.max(abs(e.imag)),np.max(abs(f.real)),np.max(abs(ell.imag)))>2e-10:
            raise ValueError('reflection parity of the unconjugated forcing failed')
        e=e.real;ell=ell.real;dl=dl.real
        s=f.imag/r2;gt=ell/r2;gprime=dl/r2+2*u*gt
        source=j*j*(e+Q*ell)/(2*r2)
        if n==19:
            eigen=geo['modes'][1][1]
            deigen=geo['modes'][1][2]
            integrand=eigen*source+j*deigen*s
            scale=grid.integral(abs(eigen*source)+abs(j*deigen*s))
            total=grid.integral(integrand)
            if scale==0:
                return dict(nx=nx,xend=end,ngrid=len(x),orders=history,identically_zero_sample=True)
            return dict(nx=nx,xend=end,ngrid=len(x),orders=history,signed_projection=float(total/scale),
                        scaled_projection_sign=float(np.sign(total)),
                        log10_abs_at_physical_amplitude=float((shift+np.log(max(abs(total),1e-300)))/np.log(10)),
                        terminal_cancellation=float(scale/max(abs(total),1e-300)))
        left,right,wr=fund(j,lam,x)
        if abs(wr/j)<1e-9:
            return dict(nx=nx,xend=end,ngrid=len(x),orders=history,guard='additional near-zero order',
                        stopped_at=j,scaled_wronskian=float(wr/j))
        fwd=left[0]*source+j*left[1]*s
        rev=right[0]*source+j*right[1]*s
        aa=grid.cumulative(fwd,True)
        bb=grid.cumulative(rev,False)
        k=-(right[0]*aa+left[0]*bb)/wr
        bvar=-(right[1]*aa+left[1]*bb)/wr
        hp=bvar+j*s+gprime/2
        h=k+gt/2
        a=r*h;v=1j*r*k/j
        c=(u*h-bvar/j**2)/L
        ax=r*(hp-u*h);vx=1j*r*(bvar+j*s-u*k)/j
        cx=(e/2-rp*ax)/zp
        P=np.stack((a,v,c),axis=1)
        U=np.stack((ax,vx,cx),axis=1)
        V=angular(P,j)
        nrm=norm(P,U,V,E,G)
        scales[n]=shift+np.log(nrm)
        fields[n]=(P/nrm,U/nrm,V/nrm)
        check=max(np.max(abs(2*(rp*U[:,0]+zp*U[:,2])-e)/E),
                  np.max(abs(rp*V[:,0]+zp*V[:,2]+r*U[:,1]-1j*s*r2)/np.sqrt(E*G)),
                  np.max(abs(2*r*V[:,1]-ell)/G))
        history.append(dict(n=n,angular_order=j,normalized_wronskian=float(wr/j),
                           log10_physical_C1_coefficient=float(scales[n]/np.log(10)),
                           algebraic_gram_check=float(check/max(1,nrm))))
    raise RuntimeError('degree loop exited early')


def main():
    tag=os.environ['LOCK_WORD']
    sigma={'minus':-.006,'original':0.,'plus':.006}[tag]
    install(sigma)
    lam,brackets=root(sigma)
    output=dict(word=tag,sigma=sigma,lambda_value=lam,physical_complex_low_coefficient=.166,
                searched_brackets=brackets,returns=[])
    if lam is None:
        output['guard']='no same-mode root in the frozen bracket'
    else:
        initial=prev.Mother(m,lam,False)
        output['root_cut']=initial.check
        output['shooting_mismatch']=match(lam)
        for nx,end in [(8,12),(12,14),(16,14),(20,16)]:
            row=run(lam,initial,nx,end)
            output['returns'].append(row)
            print('LAST_SCALES',json.dumps([[z['n'],z['log10_physical_C1_coefficient']] for z in row['orders'] if z['n'] in (2,3,7,12,18)]),flush=True)
            print('LOCKING',json.dumps({k:v for k,v in row.items() if k!='orders'},allow_nan=False),flush=True)
    Path('spectral_lock.json').write_text(json.dumps(output,allow_nan=False)+'\n')
if __name__=='__main__':main()
