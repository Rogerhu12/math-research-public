"""Freeze the turn-height data of the finite material wave without marching the band."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from material_mobius_wave_design import PolynomialWave
from material_middle_columns import physical_start

def prescribed(data,notes,sections,side,orders,mode):
    field=PolynomialWave(data,data/'metric6.json',1536,-1.0058324694667465e-11)
    labels=field.label(notes,sections);cut=268;mask=np.abs(field.freq)<=cut
    def projection(z):return np.fft.ifft(np.fft.fft(z,axis=-1)*mask,axis=-1).real
    def curve(z):
        coeff=(np.fft.rfft(z,axis=-1).real/field.N)[...,:cut+1].copy();coeff[...,1:]*=2
        return coeff
    signed=1 if side==0 else -1;t=field.ends[side];clock=field.clock[::signed]
    _,_,_,_,_,_,w,*_=field.at(t,True);W=field.at(t,True)[0]
    coef,k=field.coefficients(t)
    def rhs(z,coeff):
        h,p=z;M,negC,kTC,ta,tb,pot,*_=coeff
        dh=field.angle(h);flux=kTC*dh-M*p
        return projection(np.stack([M*dh+negC*p,-field.angle(flux)+ta*flux+tb*p+pot*h]))
    count=max(1,int(np.ceil(abs(clock[1]-t)*cut*max(1.,np.max(field.jac*(abs(coef[0])+np.sqrt(np.maximum(0.,coef[1]*(-coef[2]))))))/.66)))
    dt=(clock[1]-t)/count
    mid=field.coefficients(t+dt/2)[0];end=field.coefficients(t+dt)[0]
    rows=[]
    for j in orders:
        ini=physical_start(field,labels,side,[j])[:,0];ini[1]*=w*w*W**1.5
        z=projection(ini);k1=rhs(z,coef);k2=rhs(z+dt*k1/2,mid);k3=rhs(z+dt*k2/2,mid);k4=rhs(z+dt*k3,end)
        slope=(k1+2*k2+2*k3+k4)/6;zn=z+dt*slope;k5=rhs(zn,end)
        rows.append(np.stack([curve(z),curve(k1),curve(zn),curve(k5)]))
    return np.stack(rows),[t,clock[1] if count==1 else t+dt]

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('notes',type=Path);p.add_argument('sections',type=Path)
    p.add_argument('out',type=Path);p.add_argument('--orders',nargs='+',type=int,default=list(range(8,25)))
    p.add_argument('--side',type=int,required=True);p.add_argument('--m',type=int,default=96)
    a=p.parse_args();raw,t=prescribed(a.data,a.notes,a.sections,a.side,a.orders,a.m);h=raw[:,0,0]
    np.savez(a.out,raw=raw,times=t,orders=a.orders)
    tail=h[:,a.m+1:];j=np.arange(a.m+1,h.shape[1])
    print(json.dumps(dict(side=a.side,orders=a.orders,m=a.m,interval=t,firstRowSHA256=[hashlib.sha256(z.astype('<f8').tobytes()).hexdigest() for z in raw[:,0]],
        tailL2=np.sqrt(np.sum(tail*tail,axis=1)/2).tolist(),tailDy=np.sqrt(np.sum((tail*j)**2,axis=1)/2).tolist())))
