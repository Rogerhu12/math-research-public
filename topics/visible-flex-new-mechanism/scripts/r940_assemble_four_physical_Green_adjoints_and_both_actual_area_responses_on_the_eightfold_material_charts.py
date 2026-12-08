"""Four adjoint physical loads for one refined curved Green solution evaluated in two registered integration banks."""
import numpy as np
from closed_rational_ritz import Grid
from resolved_vertical_variation import operator


def evaluated(grid,c,check):
    offset=0
    for b,j,k,x,t,w,A,ar in check.quadrature():
        row=int(np.clip(np.searchsorted(grid.rad[b],t,'right')-1,0,len(grid.rad[b])-2))
        ids,B,dB=grid.basis_at(b,row,x,t)
        u=np.einsum('ni,ni->n',B,c[ids]);du=np.einsum('nij,ni->nj',dB,c[ids])
        iv=A/ar[:,None,None]
        grad=(iv@du[:,:,None])[:,:,0]
        speed=np.einsum('ni,ni->n',du,grad)
        if min(speed)<=0:raise ArithmeticError('zero test gradient in actual Green material')
        sl=slice(offset,offset+len(x));offset+=len(x)
        yield ids,B,dB,w,ar,iv,u,du,grad,speed,sl


def compute(levels,target,recover=None,adjoint=False):
    checks=[Grid(q,2,3) for q in levels];grid=checks[1]
    if adjoint:
        K,lu=operator(grid);rhs=np.zeros(grid.n);rhs[-1]=2*np.pi
        if recover is None:
            c=np.zeros(grid.n);c[grid.nang:]=lu.solve(rhs[grid.nang:])
        else:c=recover
        err=float(np.max(abs((K@c-rhs)[grid.nang:])))
        if err>3e-7:raise ArithmeticError(('current unchanged Green residual',err))
    elif recover is None:c,err=grid.ritz()
    else:c=recover;err=None
    rec=[]
    for test in checks:
        area=0.;S=np.zeros(2);mass=0.;peak=0.
        for _,_,_,w,ar,_,u,_,_,speed,sl in evaluated(grid,c,test):
            ratio=target.F(u)*speed;e=np.log(ratio);ww=w*ar;pos=np.maximum(1,ratio)
            area+=float(ww.sum());mass+=float(ww@ratio);peak=max(peak,float(np.max(abs(e))))
            S+=[(ww*pos)@(e*e),(ww*pos)@(e**6)]
        rec.append(dict(physical_area=area,area_integrals=S.tolist(),norms=(S/area)**(1/np.array([2,6])),
                        represented_target_area=mass,peak=peak))
    if not adjoint:return c,rec,None,err
    rhs=np.zeros((grid.n,4));loads=[np.zeros((len(lv['area']),6,3,3)) for lv in levels]
    targetarea=2*np.pi*target.hlim
    for z,test in enumerate(checks):
        area=rec[z]['physical_area'];S=rec[z]['area_integrals']
        for ids,B,dB,w,ar,iv,u,du,grad,speed,sl in evaluated(grid,c,test):
            ratio=target.F(u)*speed;e=np.log(ratio);pos=np.maximum(1,ratio)
            logd=target.g.fields(u)[1]-2*np.tanh(u)
            D=levels[z]['D'][sl];ww=w*ar
            Dto=D.transpose(0,2,1)
            gradworld=(Dto@grad[:,:,None])[:,:,0]
            projector=Dto@iv@D
            loads[z][sl,4+z]=-ww[:,None,None]*projector/(targetarea-area)
            for i,p in enumerate((2,6)):
                col=2*z+i;phi=pos*e**p;prime=pos*(p*e**(p-1)+(e>0)*e**p)
                fac=ww/(p*S[i])
                dv=logd[:,None]*B+2*np.einsum('nij,nj->ni',dB,grad)/speed[:,None]
                np.add.at(rhs[:,col],ids.ravel(),((fac*prime)[:,None]*dv).ravel())
                loads[z][sl,col]+=fac[:,None,None]*((phi-S[i]/area)[:,None,None]*projector
                    -(2*prime/speed)[:,None,None]*gradworld[:,None]*gradworld[:,:,None])
    eta=np.zeros_like(rhs);eta[grid.nang:]=lu.solve(rhs[grid.nang:])
    err_eta=float(np.max(abs((K@eta-rhs)[grid.nang:])))
    if err_eta>3.e-7:raise ArithmeticError(('global Green adjoints',err_eta))
    for ids,B,dB,w,ar,iv,u,du,grad,speed,sl in evaluated(grid,c,grid):
        D=levels[1]['D'][sl];Dto=D.transpose(0,2,1);proj=Dto@iv@D
        gu=(Dto@grad[:,:,None])[:,:,0]
        for col in range(4):
            dt=np.einsum('nij,ni->nj',dB,eta[ids,col])
            inner=np.sum(dt*grad,axis=1);gv=(Dto@iv@dt[:,:,None])[:,:,0]
            loads[1][sl,col]+=(w*ar)[:,None,None]*(gu[:,None]*gv[:,:,None]+gv[:,None]*gu[:,:,None]
                                                        -inner[:,None,None]*proj)
    return c,rec,loads,err_eta
