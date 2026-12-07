"""Finite positive-cap design in the actual material coordinates of the closed trial."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.linalg import solve
from material_mobius_wave_design import PolynomialWave

def lagrange(nodes, x):
    eye=np.eye(len(nodes))
    c=np.linalg.solve(np.vander(nodes,increasing=True),eye)
    v=np.vander(x,N=len(nodes),increasing=True)@c
    d=np.vander(x,N=len(nodes)-1,increasing=True)@(np.arange(1,len(nodes))[:,None]*c[1:])
    return v,d

class CapForm:
    def __init__(self,field,clock,m):
        self.field=field
        rows=np.asarray(json.loads(clock.read_text()))
        w,u,k,p,pp=rows[:,1:].T
        self.metric=CubicHermiteSpline(rows[:,0],rows[:,1:5],np.stack([w*u,-k,p,pp],axis=1))
        j=np.arange(m+1)
        self.s=np.where(j==0,1.,np.sqrt(2.))
        self.j=j;self.ij=j[:,None]+j
        self.ji=j[None,:]-j[:,None]
        self.half=np.outer(self.s,self.s)/2
        self.mass=3/field.jac
        self.peak={}
    def matrices(self,time,direction):
        (v,a,aa),(p,pa,_),q=self.field.field(time)
        w,u,k,_=self.metric(time);J=w*w
        C=(aa+u*p)/J-1;M=(pa-u*a)/J;X=(q-u*p)/J-1
        W=2*v-(p*p+a*a)/J;F=X*C-M*M-k*W/J
        if min(W)<=0 or min(-C)<=0 or k<-.000025:
            raise RuntimeError(f'positive chart lost at {time} ({k}, {min(-C)}, {min(W)})')
        A=-C/W**1.5;D=-1/(J*C*np.sqrt(W));c=-direction*M/C
        def step(z):
            if z<=0:return 0.
            if z>=1:return 1.
            a=np.exp(-1/z);b=np.exp(-1/(1-z))
            return a/(a+b)
        chi=step((time-.25)/.25)*step((self.field.scalar.times[-1]-.25-time)/.25)
        elliptic=k+(1-chi)*J*F/W
        V=(2*k+3*J*F/W)/W**1.5
        def cf(x):return np.fft.rfft(x)/len(x)
        g=cf(self.mass*A).real
        mixed=-cf(self.mass*A*c*self.field.jac).imag
        hori=cf(self.mass*(elliptic*D+A*c*c)*self.field.jac**2).real
        pot=cf(-self.mass*V).real
        j=self.j;diff=np.abs(self.ji);ss=self.ij
        mass=self.half*(g[diff]+g[ss])
        cross=-self.half*j[None,:]*(mixed[ss]+np.sign(self.ji)*mixed[diff])
        inner=self.half*(np.outer(j,j)*(hori[diff]-hori[ss])+pot[diff]+pot[ss])
        return mass,cross,inner

def destination(field,form,side,nelem,orders,trialDir=None,prescribed=None):
    # Positive-cap local t increases out from the turning circle.
    orient=-1 if side==0 else 1
    turn=field.ends[side];oldcut=0. if side==0 else field.scalar.times[-1]
    length=abs(oldcut-turn);m=len(form.j)-1
    grid=np.r_[np.linspace(0,min(.30,length),max(18,nelem//3)+1),
               np.linspace(min(.30,length),length,max(36,2*nelem//3)+1)[1:]]
    knots=np.array([0.,.5*(1-1/np.sqrt(5)),.5*(1+1/np.sqrt(5)),1.])
    z,g=np.polynomial.legendre.leggauss(7);z=(z+1)/2;g=g/2
    phi,dphi=lagrange(knots,z)
    # Dirichlet design uses the spherical small-cap conormal. Its enclosure is separate.
    impedance=np.diag(3*(.225620999 if side==0 else .143429934)*form.j)
    transforms=[]
    for l,r in zip(grid[-2::-1],grid[:0:-1]):
        h=r-l;B=np.zeros((4,m+1,4,m+1))
        for jn,x in enumerate(z):
            M,X,C=form.matrices(turn+orient*(l+h*x),orient)
            a=phi[jn];b=dphi[jn]/h
            for i in range(4):
                for j in range(i,4):
                    v=b[i]*b[j]*M+b[i]*a[j]*X+a[i]*b[j]*X.T+a[i]*a[j]*C
                    B[i,:,j,:]+=h*g[jn]*v
                    if i!=j:B[j,:,i,:]+=h*g[jn]*v.T
        B[3,:,3,:]+=impedance
        K=B.reshape(4*(m+1),4*(m+1));n=m+1
        t=-solve(K[n:,n:],K[n:,:n],assume_a='sym',check_finite=False)
        impedance=K[:n,:n]+K[:n,n:]@t
        impedance=(impedance+impedance.T)/2
        transforms.append(t)
    boundary=np.eye(m+1)[:,orders]
    if prescribed is not None:
        tr=np.load(prescribed); ids=[list(tr['orders']).index(j) for j in orders]
        physical=tr['raw'][ids,0,0,:m+1].T
        boundary=physical/form.s[:,None]
    values=boundary.copy();bulk=[]
    for t in transforms[::-1]:
        local=(t@values).reshape(3,m+1,len(orders));bulk.append(np.concatenate([values[None],local],axis=0))
        values=local[-1]
    if trialDir is not None:
        trialDir.mkdir(exist_ok=True,parents=True)
        np.savez(trialDir/f'cap-candidate-{side}.npz',grid=grid,knots=knots,orders=orders,
                 values=np.stack(bulk),impedance=impedance,boundary=boundary)
    selected=boundary.T@impedance@boundary;eigen=np.linalg.eigvalsh(selected)
    return dict(cap=side,angularOrder=m,angularNodes=field.N,elements=len(grid)-1,incident=orders,
                selectedDiagonal=np.diag(selected).tolist(),selectedEigen=[eigen[0],eigen[-1]],
                cross10x13=float(selected[orders.index(10),orders.index(13)]) if 10 in orders and 13 in orders else None,cutMeanSup=float(np.max(np.abs(values[0]))),
                cutNonconstantSup=float(np.max(np.sqrt(np.sum((1+3*form.j[1:,None])*values[1:]**2,axis=0)))),
                fullMatrixSymmetry=float(np.max(np.abs(impedance-impedance.T))))

if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('folder',type=Path);q.add_argument('clock',type=Path)
    q.add_argument('out',type=Path);q.add_argument('--side',type=int,choices=[0,1],required=True)
    q.add_argument('--m',type=int,default=48);q.add_argument('--angles',type=int,default=384)
    q.add_argument('--elements',type=int,default=180);q.add_argument('--trial-dir',type=Path)
    q.add_argument('--orders',type=int,nargs='+',default=list(range(8,25)))
    q.add_argument('--height',type=Path,help='prescribed R543 height coefficients')
    a=q.parse_args();field=PolynomialWave(a.folder,a.folder/'metric6.json',a.angles,0.)
    result=destination(field,CapForm(field,a.clock,a.m),a.side,a.elements,a.orders,a.trial_dir,a.height)
    result['numericalDesignOnly']=True
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)

