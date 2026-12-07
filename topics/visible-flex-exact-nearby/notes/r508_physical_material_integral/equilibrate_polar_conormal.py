"""Construct a conservative positive-cap flux from the existing compact height.

The endpoint and PDE prices of this floating design are checked independently.
"""
import argparse
import json
from pathlib import Path
from math import comb
import numpy as np
from finite_cap_response_design import PolynomialWave, CapForm
from finite_cap_trial_fields import bernstein

def restrict(control,l,r):
    def split(c,x):
        left=[c[0]];right=[c[-1]]
        while len(c)>1:
            c=(1-x)*c[:-1]+x*c[1:]
            left.append(c[0]);right.append(c[-1])
        return np.stack(left),np.stack(right[::-1])
    if l==0 and r==1:return control.copy()
    first=split(control,r)[0] if r<1 else control
    return split(first,l/r)[1] if l>0 else first

def design(folder,clock,input_file,output,side,orders,max_step,N=640,cut=192):
    src=np.load(input_file)
    field=PolynomialWave(folder,folder/'metric6.json',N,0.)
    metric=CapForm(field,clock,0).metric
    original=src['grid']; ids=[list(src['orders']).index(j) for j in orders]
    H=src['u'][:,:,:,ids]
    orient=2*side-1; root=field.ends[side]; jac=field.jac[:,None]
    rr=np.arange(N//2+1)
    modes=np.arange(H.shape[2])
    dhmatrix=(-np.sin(np.outer(field.y,modes))*modes)*jac
    cmatrix=np.cos(np.outer(field.y,modes))
    # Radius clock and scalar polynomial have many more breakpoints than the height.
    # Only the final Bernstein coefficients define the proposed fields.
    og=original
    spans=[]
    for k,(lo,hi) in enumerate(zip(og[:-1],og[1:])):
        sub=np.linspace(lo,hi,max(1,int(np.ceil((hi-lo)/max_step)))+1)
        for a,b in zip(sub[:-1],sub[1:]):spans.append((k,a,b))
    edges=np.array([spans[0][1]]+[b for k,a,b in spans])
    nodes=np.linspace(0.,1.,6)
    MP=bernstein(nodes,5)
    coefficients=np.zeros((len(spans),6,145,len(orders)))
    height=np.stack([restrict(H[k],(a-og[k])/(og[k+1]-og[k]),(b-og[k])/(og[k+1]-og[k])) for k,a,b in spans])
    height[1:,0]=height[:-1,-1]
    def rfft(v):return np.fft.rfft(v,axis=0)
    def irfft(v):return np.fft.irfft(v,n=N,axis=0)
    def coeff(t,k):
        tau=root+orient*t;(v,va,vaa),(p,pa,_),q=field.field(tau)
        w,u,kap,_=metric(tau);J=w*w
        C=vaa+u*p-J;M=pa-u*va;B=q-u*p-J
        W=2*v-(p*p+va*va)/J;F=(B*C-M*M-kap*J*W)/(J*J)
        ad=-orient*M/C*field.jac;D=-1/(C*np.sqrt(W));V=(2*kap+3*J*F/W)/(W**1.5)
        h=bernstein(np.array([(t-og[k])/(og[k+1]-og[k])]),8)[0]@H[k].reshape(9,-1)
        h=h.reshape(H[k].shape[1:])
        drive=-(1j*rr[:,None])*rfft((kap*D)[:,None]*(dhmatrix@h))-rfft((V/field.jac)[:,None]*(cmatrix@h))
        return ad[:,None],drive,(J*W**1.5)[:,None]*jac
    def rhs(z,A):
        v,b,_=A
        out=-1j*rr[:,None]*rfft(v*irfft(z))+b
        out[cut+1:]=0
        return out
    def flux(z,A):
        v=rfft(irfft(z)*A[2]).real[:145]*2/N;v[0]/=2
        return v
    state=np.zeros((N//2+1,len(orders)),complex);previous=None
    for cell in range(len(spans)-1,-1,-1):
        k,lo,hi=spans[cell];grid=lo+(hi-lo)*nodes;grid[0]=lo;grid[-1]=hi
        out=np.empty((6,145,len(orders)))
        c=coeff(hi,k);out[-1]=flux(state,c) if previous is None else previous
        for l in range(4,-1,-1):
            t0,t1=grid[l+1],grid[l];step=t1-t0
            cm=coeff((t0+t1)/2,k);ct=coeff(t1,k)
            if max(np.max(np.abs(c[0])),np.max(np.abs(cm[0])),np.max(np.abs(ct[0])))*abs(step)*cut>2.:
                raise ValueError('decrease the design time step')
            k1=rhs(state,c);k2=rhs(state+step*k1/2,cm)
            k3=rhs(state+step*k2/2,cm);k4=rhs(state+step*k3,ct)
            state+=step*(k1+2*k2+2*k3+k4)/6
            c=ct;out[l]=flux(state,ct)
        trial=np.linalg.solve(MP,out.reshape(6,-1)).reshape(out.shape)
        trial[0]=out[0];trial[-1]=out[-1];coefficients[cell]=trial;previous=out[0]
    height[0,0]=src['boundary'][:,ids]
    np.savez(output,grid=edges,u=height,flux=coefficients,orders=orders,side=side,boundary=height[0,0])
    old=src['flux'][0,0][:,ids]
    du=coefficients[0,0]-old
    return dict(side=side,orders=orders,panels=len(spans),maxStep=max_step,
                changeFirstNumerator=np.max(abs(du),axis=0).tolist(),l1FirstNumerator=np.sum(abs(du),axis=0).tolist())

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path);p.add_argument('clock',type=Path)
    p.add_argument('input',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--side',type=int,choices=[0,1],required=True)
    p.add_argument('--orders',nargs='+',type=int,default=[10,13])
    p.add_argument('--step',type=float,default=.004)
    a=p.parse_args()
    print(json.dumps(design(a.folder,a.clock,a.input,a.output,a.side,a.orders,a.step)),flush=True)
