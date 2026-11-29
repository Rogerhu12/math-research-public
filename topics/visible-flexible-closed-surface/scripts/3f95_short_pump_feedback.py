"""Nonlinear radial/harmonic refinements on the fixed two-pulse physical metric."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path);obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj);return obj


shell=module('3f95_short_pumped_port')
shoot=module('2ecf-prufer-symmetry-harmonic-feedback')


def nodes(perpart,shift):
    r0=shell.r0;k=np.sqrt(72)
    F=.5*shell.eps*1.35**9*np.cos(k*np.log(1.35))
    D=shell.eps*1.35**8*(9*np.cos(k*np.log(1.35))-k*np.sin(k*np.log(1.35)))
    Y=np.array([F,shell.w0*(r0*D-9*F),.85])
    ids=np.unique(np.r_[r0+shell.width*shell.parts,r0+shell.width*(1+shell.parts),r0+.018])
    chunks=[]
    for j,(a,b) in enumerate(zip(ids,ids[1:])):
        sol=solve_ivp(shell.right_hand,(a,b),Y,method='DOP853',rtol=3e-13,atol=[1e-23,1e-26,1e-16],dense_output=True)
        if not sol.success:raise RuntimeError(sol.message)
        t=(np.arange(perpart)+shift)/perpart
        t=(1-np.cos(np.pi*t))/2
        rs=a+(b-a)*t
        if j==len(ids)-2:rs=np.r_[rs,b]
        row=np.zeros((len(rs),20))
        (h,z,u,f),w,wp=shell.coefficients(rs,sol.sol(rs))
        row[:,0]=np.where(rs<r0+.018,2,0)
        row[:,1]=j
        row[:,3:6]=np.column_stack((rs,w,wp))
        row[:,6:9]=np.column_stack(f);row[:,9:12]=np.column_stack(u)
        # Stable differences of the profile from the prescribed surface of rotation.
        g=32/9*u[0]**2+9/2*f[0]**2
        gp=2*(32/9*u[0]*u[1]+9/2*f[0]*f[1])
        xx=g/rs**2;yy=gp/(2*rs)
        ee=5/9*u[1]**2+f[1]**2/2
        row[:,12]=-g/(rs+h[0])
        row[:,13]=(xx-2*yy+yy**2)/((1-xx)*(h[1]+1))
        row[:,14]=h[2]
        row[:,15]=(-ee+(2*yy-yy**2-xx)/(1-xx))/(z[1]+w)
        row[:,16]=z[2]-wp;row[:,17:20]=[.018,1.,1.]
        chunks.append(row);Y=sol.y[:,-1]
    return np.concatenate(chunks)


def independent(train,test,jets,old_pva,order):
    r=test[:,3];k=order//3+1
    v,dp,dd=jets
    co=BPoly.from_derivatives(train[:,3],np.stack((v,dp,dd),axis=1))
    values=co(r);der=co(r,1)
    col=old_pva.copy()
    Y=[train[0,6],8*train[0,9],.85]
    bg=shell.port_pva(shell.r0,Y)
    col[:,:,:2]-=bg
    q=np.array([0.,.018]);lift=BPoly.from_derivatives(q,np.stack([col,np.zeros_like(col)]))
    use=r<shell.r0+.018
    initial=lift(r[use]-shell.r0);initial_d=lift(r[use]-shell.r0,1)
    n=col.shape[2]
    if k<n:raise ValueError('Keep all incoming physical R329 modes')
    values[use,:,:n]+=initial;der[use,:,:n]+=initial_d
    values[:,0,0]+=test[:,12];der[:,0,0]+=test[:,13];der[:,2,0]+=test[:,15]
    values[:,0,1]+=test[:,9];der[:,0,1]+=test[:,10]
    values[:,1,1]-=test[:,9]/3;der[:,1,1]-=test[:,10]/3
    values[:,2,1]+=test[:,6];der[:,2,1]+=test[:,7]
    return shoot.gram(r,test[:,4],values,der,91,.371,fundamental=3)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('inner',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--panels',type=int,default=100);ap.add_argument('--order',type=int,default=9);ap.add_argument('--steps',type=int,default=10)
    a=ap.parse_args();train=nodes(a.panels,0);test=nodes(a.panels+39,.371)
    if np.any(np.diff(train[:,3])<=0):raise ValueError('Duplicate shooting nodes')
    pva=np.array(json.loads(a.inner.read_text())['cylindricalRadialPVA'])
    receipt,v,dp,dd=shoot.feedback(train,8e-11,a.steps,a.order,fundamental=3)
    v[-1,2,1]=0
    check=independent(train,test,(v,dp,dd),pva,a.order)
    np.savez_compressed(a.out,r=train[:,3],delta=v,derivative=dp,second=dd,exactFirstKnot="27/40",exactLastKnot="26/25")
    print(json.dumps(dict(receipt=receipt,independent=check,knots=len(train),hashes=[hashlib.sha256(np.asarray(z,dtype='<f8').tobytes()).hexdigest() for z in [train[:,3],v,dp,dd]]),indent=2))


if __name__=='__main__':main()
