"""Evaluate the three literal corrected pole disks, keeping their common middle reference fixed."""
from math import comb
from pathlib import Path
import hashlib
import json
import os
import numpy as np
from scipy.interpolate import BSpline
from numba import njit
import r940_near_five_ball_input as ball
import r940_near_five_floating_input as physical


def coefficients(root,cfg):
    raw=np.load(root/cfg['sources'][0]['input'])
    for item in cfg['sources']:
        if hashlib.sha256((root/item['input']).read_bytes()).hexdigest()!=item['sha']:
            raise ValueError('incorrect physical position member')
    V,shared,K,n=ball.bycontrol(cfg,raw)
    cfg['L']=ball.A(str(cfg['length']));cfg['C']=ball.A(str(cfg['perimeter_scale']))
    cfg['fine']=sorted(set(cfg['knots']+sum((s['add'] for s in cfg['corrections']),[])))
    cfg['mesh']=[ball.A(str(k)) for k in cfg['fine']]
    cfg['k0']=ball.one;cfg['top']=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n)
    blocks=[]
    for v in V:
        B=ball.bernstein(cfg,v[n:],K)
        blocks.append(np.array(B.tolist(),dtype=float).reshape(-1,3,6,2*cfg['top']+5))
    scale=float(np.exp(raw['x'][0]))
    result=[]
    dat=np.load(root/cfg['sources'][1]['input'])
    for j,layer in enumerate(cfg['corrections']):
        knots=sorted(set(cfg['knots']+layer['add']));m=layer['angular'];off=0;mat={}
        for i in (18,0,9):
            OPS=ball.operators(knots,m,i==18);size=OPS[0].shape[1]
            mat[i]=np.array([(B@dat[f'level{j}'][off:off+size]).reshape(len(knots)+2,m+3) for B in OPS])
            off+=size
        if off!=len(dat[f'level{j}']):raise ValueError('incorrect correction sizes')
        result.append((np.array(knots),m,mat))
    return (cfg,scale,blocks,np.array([np.array(v[:n],float) for v in V]),np.array(shared,float),result)


def tabulate(model,pose,panels):
    cfg,scale,body,angle,shared,layers=model
    fine=np.array(cfg['fine']);theta=np.linspace(0.,np.pi/2,panels+1)
    top=cfg['top'];freq=np.arange(1,top+1)
    c=dict(cfg,arclength_modes=angle[pose])
    O,W=physical.waist_angles(c,0.,theta,np.zeros(len(angle[pose])))
    q=4*np.arange(len(shared));J=[(shared*q**d)@np.cos(q[:,None]*theta+d*np.pi/2) for d in range(3)]
    tab=np.empty((len(fine)-1,panels+1,6,3,3))
    for d in range(3):
        K=sum(comb(d,i)*W[i]*J[d-i] for i in range(d+1))
        basis=np.empty((2*top+5,len(theta)))
        basis[:2]=O[d];basis[2:4]=K;basis[4]=int(d==0)
        basis[5::2]=freq[:,None]**d*np.cos(freq[:,None]*theta+d*np.pi/2)
        basis[6::2]=freq[:,None]**d*np.sin(freq[:,None]*theta+d*np.pi/2)
        values=(body[pose].reshape(-1,len(basis))@basis).reshape(len(fine)-1,3,6,-1)
        tab[:,:,:,:,d]=scale*values.transpose(0,3,2,1)
    sample=(2*np.arange(6)+1)/12.
    weights=np.array([[comb(5,j)*t**j*(1-t)**(5-j) for j in range(6)] for t in sample])
    for knots,m,mat in layers:
        points=fine[:-1,None]+np.diff(fine)[:,None]*sample
        ext=np.r_[-knots[3:0:-1],knots,2-knots[-2:-5:-1]]
        S=BSpline(ext,np.eye(len(ext)-4),3)(points)
        R=np.einsum('ij,sjk->sik',np.linalg.inv(weights),S)
        angles=np.arange(-3,m+4)*np.pi/(2*m)
        angular=BSpline(angles,np.eye(m+3),3)
        for j in range(3):
            C=R@mat[(0,9,18)[pose]][j]
            for d in range(3):
                tab[:,:,:,j,d]+=(C@angular(theta,d).T).transpose(0,2,1)
    return np.ascontiguousarray(tab),fine


@njit(cache=True)
def material_jet(tab,knots,v,phi):
    # Angular quintic Hermite matches both true endpoint jets. The radial polynomial is exactly quintic per span.
    if abs(v)>=1:raise ValueError('geodesic hit a polar chart boundary')
    sv=1. if v>=0 else -1.;v=abs(v);ph=phi%(2*np.pi)
    sx=1. if (ph<np.pi/2 or ph>3*np.pi/2) else -1.;sy=1. if ph<np.pi else -1.
    sp=sx*sy;z=ph%(np.pi/2);theta=z if sp>0 else np.pi/2-z
    basis=len(tab[0])-1;h=np.pi/(2*basis);j=min(basis-1,max(0,int(theta/h)));t=(theta-j*h)/h
    k=min(len(knots)-2,max(0,np.searchsorted(knots,v)-1));dv=knots[k+1]-knots[k];x=(v-knots[k])/dv
    B=np.empty((3,6));B[:]=0.
    for degree in range(3,6):
        c=1.
        for i in range(degree+1):
            val=c*x**i*(1-x)**(degree-i)
            if degree==5:B[0,i]+=val
            if degree==4:
                B[1,i]-=5*val/dv;B[1,i+1]+=5*val/dv
            if degree==3:
                a=20*val/(dv*dv);B[2,i]+=a;B[2,i+1]-=2*a;B[2,i+2]+=a
            c=c*(degree-i)/(i+1)
    jet=np.zeros((6,3))
    for i in range(6):
        for axis in range(3):
            y=tab[k,j,i,axis,0];w=tab[k,j,i,axis,1]*h;c=tab[k,j,i,axis,2]*h*h/2
            end=tab[k,j+1,i,axis,0];wend=tab[k,j+1,i,axis,1]*h;cend=tab[k,j+1,i,axis,2]*h*h/2
            d=end-y-w-c;d1=wend-w-2*c;d2=cend-c
            f=10*d-4*d1+d2;g=-15*d+7*d1-2*d2;l=6*d-3*d1+d2
            val=y+t*(w+t*(c+t*(f+t*(g+t*l))))
            p=(w+t*(2*c+t*(3*f+t*(4*g+5*t*l))))/h
            pp=(2*c+t*(6*f+t*(12*g+20*t*l)))/(h*h)
            sa=sx if axis==0 else sy if axis==1 else sv
            jet[0,axis]+=sa*B[0,i]*val;jet[1,axis]+=sa*sv*B[1,i]*val
            jet[2,axis]+=sa*sp*B[0,i]*p;jet[3,axis]+=sa*B[2,i]*val
            jet[4,axis]+=sa*sv*sp*B[1,i]*p;jet[5,axis]+=sa*B[0,i]*pp
    return jet
