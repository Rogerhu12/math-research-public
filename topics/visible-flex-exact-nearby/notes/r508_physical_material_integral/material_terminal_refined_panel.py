"""Coupled harmonic lifts with all internal angular traces solved together."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from material_terminal_lift_residual import Ball,EPS,Energy,design,measured
from material_terminal_panel_grid import Inputs,grid,cone
from material_terminal_form_change import local_table,charge

def coupled(data,table,L,R,count,m,p,batch):
    E=Energy(m);n=m+1;nodes=np.linspace(L,R,count+1)
    cells=[];pieces=[];rounding={};cones=[];fine=[];fixed=[]
    rr=np.zeros(((count-1)*n,(count-1)*n));rhs=np.zeros(((count-1)*n,2*n))
    for k,(l,r) in enumerate(zip(nodes,nodes[1:])):
        ss,er,co=data.clip(float(l),float(r));cells.extend(ss);cones.extend(co);rounding.update(er);fine.append(ss)
        U,M=design(ss,E,p,0,-1,True,True);fixed.append(U)
        for i,a in enumerate((k,k+1)):
            if a in (0,count):continue
            A=slice((a-1)*n,a*n)
            for j,b in enumerate((k,k+1)):
                val=M[i*n:(i+1)*n,j*n:(j+1)*n]
                if b in (0,count):
                    col=0 if b==0 else n
                    rhs[A,col:col+n]-=val
                else:rr[A,(b-1)*n:b*n]+=val
    I=np.eye(n);Z=np.zeros((n,n))
    X=[np.column_stack((I,Z))]
    if count>1:X+=list(solve(rr,rhs,assume_a='sym',check_finite=False).reshape(count-1,n,2*n))
    X.append(np.column_stack((Z,I)))
    ends=[Ball(x/E.sqrtT[:,None]) for x in X];Q=0.
    rootmean=np.zeros(3)
    for k,U in enumerate(fixed):
        B=np.vstack((X[k],X[k+1]));w=[ends[k]]+[Ball(a.c@B) for a in U[1:-1]]+[ends[k+1]]
        pieces.append((float(nodes[k]),float(nodes[k+1]),w))
        f=charge(fine[k],E,p,table,w)
        Q+=f['coefficientCost']
        rootmean+=(f['interval'][1]-f['interval'][0])*np.array(f['trialRootMeanSquares'])**2
    del rr,rhs,fixed
    t=(Ball(R)-L).mag()/3.14159265358979;omega=3*m*t
    def cost(v):return (v[0]+2*omega*v[1]+v[2]*omega**2+v[3]*t**2)*(1+50*EPS)+1e-12
    d=cone(cones,data.mu,L,R,m);da=d-cost(np.max([table(a,b) for a,b,_,_ in cells],axis=0))
    dc=d-cost(np.max([r[2][:4] for r in cells],axis=0))
    if min(da,dc)<=0:raise ValueError('macro Dirichlet cone failed')
    ta=tb=0.
    for i in range(0,2*n,batch):
        P=[(a,b,[Ball(z.c[:,i:i+batch]) for z in U]) for a,b,U in pieces]
        c,a,b=measured(cells,E,P[0][2],table,lambda a,b:rounding[a,b],P)
        ta+=(c+a)**2;tb+=(c+b)**2
    pad=1+4e-10
    ta=ta/da*pad;tb=tb/dc*pad;Q*=pad
    return dict(interval=[L,R],pieces=count,cells=len(cells),columns=2*n,degree=p,
        actualCone=da,bankCone=dc,actualEnergyExcess=ta,finiteEnergyExcess=tb,
        trueCoefficientCost=Q,outerRootMeanSquares=(np.sqrt(rootmean/(R-L))*pad).tolist(),
        trueMinusCubicGalerkin=[-(Q+ta)*pad,(Q+tb)*pad])

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--bank',type=Path,required=True)
    a.add_argument('--local',type=Path,required=True);a.add_argument('--index',type=int,required=True)
    a.add_argument('--pieces',type=int,default=6);a.add_argument('--m',type=int,default=354)
    a.add_argument('--p',type=int,default=6);a.add_argument('--batch',type=int,default=32)
    z=a.parse_args();g=grid()
    print(json.dumps(coupled(Inputs([z.bank]),local_table(z.local),float(g[z.index]),float(g[z.index+1]),z.pieces,z.m,z.p,z.batch)))
