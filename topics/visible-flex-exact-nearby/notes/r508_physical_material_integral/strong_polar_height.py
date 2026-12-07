"""Finite higher-order polar height for a strong raw-conormal residual."""
import argparse,json,hashlib
from math import comb
from pathlib import Path
import numpy as np
from scipy.special import roots_jacobi
from scipy.linalg import solve
from finite_cap_response_design import PolynomialWave,CapForm,lagrange

def bern(x,p):
    return np.stack([comb(p,i)*x**i*(1-x)**(p-i) for i in range(p+1)],axis=-1)

def restrict_curve(a,l,r):
    def split(c,x):
        left=[c[0]];right=[c[-1]]
        while len(c)>1:
            c=(1-x)*c[:-1]+x*c[1:];left.append(c[0]);right.append(c[-1])
        return np.stack(left),np.stack(right[::-1])
    a=split(a,r)[0] if r<1 else a
    return split(a,l/r)[1] if l>0 else a

def solve_cap(data,clock,incident,side,orders,output,order=84):
    field=PolynomialWave(data,data/'metric6.json',640,0.);q=CapForm(field,clock,order)
    turn=field.ends[side];sigma=2*side-1;length=abs((field.scalar.times[-1] if side else 0)-turn)
    dr=[(0.,.01,.000125),(.01,.05,.0005),(.05,.30,.0015),(.30,.85,.004),(.85,1.25,.004),(1.25,length,.035)]
    grid=np.concatenate([np.linspace(l,r,int(np.ceil((r-l)/s))+1)[:-1] for l,r,s in dr]+[np.array([length])])
    degree=5;n=order+1
    nodes=np.r_[0.,(roots_jacobi(degree-1,1,1)[0]+1)/2,1.]
    zz,ww=np.polynomial.legendre.leggauss(9);zz=(zz+1)/2;ww/=2
    ph,pht=lagrange(nodes,zz)
    vv=np.linalg.inv(bern(nodes,degree))
    g=np.load(incident);H=g['raw'][[list(g['orders']).index(j) for j in orders],0,0,:n].T.copy()
    imp=np.diag((.225620999 if not side else .143429934)*3*q.j);trans=[]
    for l,r in reversed(list(zip(grid[:-1],grid[1:]))):
        dt=r-l;B=np.zeros((degree+1,n,degree+1,n))
        for ii,t in enumerate(zz):
            MM,MX,MC=q.matrices(turn+sigma*(l+t*dt),sigma)
            a,b=ph[ii],pht[ii]/dt
            # Put the radial and angular factors together after evaluating the material coefficients.
            for i in range(degree+1):
                for j in range(i,degree+1):
                    block=dt*ww[ii]*(b[i]*b[j]*MM+b[i]*a[j]*MX+a[i]*b[j]*MX.T+a[i]*a[j]*MC)
                    B[i,:,j]+=block
                    if i!=j:B[j,:,i]+=block.T
        B[-1,:,-1]+=imp;Q=B.reshape(((degree+1)*n,(degree+1)*n))
        V=-solve(Q[n:,n:],Q[n:,:n],assume_a='sym',check_finite=False)
        imp=Q[:n,:n]+Q[:n,n:]@V;imp=(imp+imp.T)/2
        if l<1.25:trans.append(V)
    values=H/q.s[:,None];height=[];used=grid[grid<=1.25]
    if len(used)!=len(trans)+1:raise ValueError('mismatched compact collar')
    for j,V in enumerate(reversed(trans)):
        l,r=used[j:j+2];z=(V@values).reshape(degree,n,len(orders))
        z=np.concatenate([values[None],z]);values=z[-1].copy()
        hull=(vv@z.reshape(degree+1,-1)).reshape(z.shape)*q.s[None,:,None]
        hull[0]=z[0]*q.s[:,None];hull[-1]=z[-1]*q.s[:,None]
        if r<=.85:b=np.ones(6)
        else:b=restrict_curve(np.array([1.,1.,1.,0.,0.,0.]),(l-.85)/(.40),(r-.85)/(.40))
        h=np.zeros((11,n,len(orders)))
        for a in range(6):
            for c in range(6):h[a+c]+=hull[a]*b[c]*(comb(5,a)*comb(5,c)/comb(10,a+c))
        if height:h[0]=height[-1][-1]
        else:h[0]=H
        height.append(h)
    h=np.stack(height);h[-1,-1]=0.
    np.savez(output,u=h,grid=used,orders=orders,boundary=H,side=side)
    return dict(side=side,orders=orders,angularOrder=order,activeCells=len(h),totalCells=len(grid)-1,
                sha256=hashlib.sha256(output.read_bytes()).hexdigest())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('clock',type=Path)
    p.add_argument('incident',type=Path);p.add_argument('out',type=Path);p.add_argument('--side',required=True,type=int)
    p.add_argument('--orders',nargs='+',type=int,default=[10,13]);p.add_argument('--angular-order',type=int,default=84)
    a=p.parse_args();print(json.dumps(solve_cap(a.data,a.clock,a.incident,a.side,a.orders,a.out,a.angular_order)),flush=True)
