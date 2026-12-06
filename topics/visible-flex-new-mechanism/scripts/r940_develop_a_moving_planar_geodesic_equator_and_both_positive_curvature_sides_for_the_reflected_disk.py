"""Actual Fermi six-jets at the oppositely oriented, moving eccentric plane equator."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import jv


def constants():
    return dict(a=.55,d=1.45,h=-.8214752,K=.25,length=.002,r=.410,phase_end=np.pi/2)


def radius(x,cfg):
    return cfg['a']*np.cos(x/2),-.5*cfg['a']*np.sin(x/2)


def rotate(v,angle):
    x,y,z=np.moveaxis(v,-1,0)
    co,si=np.cos(angle),np.sin(angle)
    return np.stack((co*x-si*y,si*x+co*y,z),axis=-1)


def entry(u,t,cfg):
    a,d,h=cfg['a'],cfg['d'],cfg['h']
    b=.03*np.sin(t)**2
    v=t-u
    theta=v+b*np.sin(2*v)
    primitive=np.zeros(u.shape,dtype=complex)
    for j in range(-12,13):
        harmonic=2*j+1
        primitive+=a*jv(j,b)*np.exp(1j*harmonic*v)/harmonic
    Z=np.zeros_like(u)
    X=rotate(np.stack((primitive.real,d+primitive.imag,Z+h),axis=-1),-t)
    Es=np.stack((Z,Z,Z-1),axis=-1)
    Eu=rotate(np.stack((np.sin(theta),-np.cos(theta),Z),axis=-1),-t)
    N=rotate(np.stack((-np.cos(theta),-np.sin(theta),Z),axis=-1),-t)
    k=(1+2*b*np.cos(2*v))/a
    return np.column_stack((Z,k,X,Es,Eu,N))


def angular(data,frequency):
    if data.ndim==1:
        return np.fft.ifft(1j*frequency*np.fft.fft(data)).real
    return np.fft.ifft(1j*frequency[:,None]*np.fft.fft(data,axis=0),axis=0).real


def unpack(state):
    return state[:,0],state[:,1],state[:,2:5],state[:,5:8],state[:,8:11],state[:,11:14]


def derivative(x,state,freq,cfg):
    m,k,X,Es,Eu,N=unpack(state)
    P,p=radius(x,cfg)
    n=(cfg['K']+m*m)/k
    dm=(angular(n,freq)-2*p*m)/P
    dk=(angular(m,freq)+p*(n-k))/P
    return np.column_stack((dm,dk,Es,n[:,None]*N,m[:,None]*N,-n[:,None]*Es-m[:,None]*Eu))


def step(x,Y,dx,freq,cfg):
    a=derivative(x,Y,freq,cfg)
    b=derivative(x+dx/2,Y+dx*a/2,freq,cfg)
    c=derivative(x+dx/2,Y+dx*b/2,freq,cfg)
    d=derivative(x+dx,Y+dx*c,freq,cfg)
    return Y+dx*(a+2*b+2*c+d)/6


def develop(count,halves,t,cfg=None):
    cfg=constants() if cfg is None else cfg
    u=2*np.pi*np.arange(count)/count
    freq=np.fft.fftfreq(count)*count
    rows=[(0.,entry(u,t,cfg))]
    for sign in (-1,1):
        x=0.;V=rows[0][1];dx=sign*cfg['length']/halves
        for j in range(halves):
            V=step(x,V,dx,freq,cfg);x=dx*(j+1)
            rows.append((x,V))
    rows.sort(key=lambda item:item[0])
    stats=dict(angular_position=0.,angular_frame=0.,metric=0.,curvature=0.,mirror_position=0.,mirror_native_normal=0.)
    six=[];second=[];normals=[];frames=[]
    for x,state in rows:
        m,k,X,Es,Eu,N=unpack(state)
        P,p=radius(x,cfg);n=(cfg['K']+m*m)/k
        Xs=Es;Xu=P*Eu
        Xss=n[:,None]*N;Xsu=p*Eu+P*m[:,None]*N;Xuu=-P*p*Es+P**2*k[:,None]*N
        six.append(np.stack((X,Xs,Xu,Xss,Xsu,Xuu),axis=1))
        normals.append(N);frames.append(np.stack((Es,Eu,N),axis=-1))
        second.append(np.stack((n,m,k),axis=-1))
        J=np.stack((Es,Eu,N),axis=-1);g=np.swapaxes(J,-1,-2)@J
        stats['metric']=max(stats['metric'],float(np.max(np.abs(g-np.eye(3)))))
        stats['angular_position']=max(stats['angular_position'],float(np.max(np.abs(angular(X,freq)-Xu))))
        stats['angular_frame']=max(stats['angular_frame'],float(np.max(np.abs(angular(Es,freq)-Xsu))),
            float(np.max(np.abs(angular(Eu,freq)+p*Es-P*k[:,None]*N))),
            float(np.max(np.abs(angular(N,freq)+P*m[:,None]*Es+P*k[:,None]*Eu))))
        stats['curvature']=max(stats['curvature'],float(np.max((n+k+np.sqrt((n-k)**2+4*m*m))/2)))
    six=np.asarray(six);normals=np.asarray(normals)
    flipped=six[::-1,:,0].copy();flipped[...,2]=2*cfg['h']-flipped[...,2]
    stats['mirror_position']=float(np.max(np.abs(six[:,:,0]-flipped)))
    flipped=normals[::-1].copy();flipped[...,2]*=-1
    stats['mirror_native_normal']=float(np.max(np.abs(normals-flipped)))
    return dict(x=np.array([row[0] for row in rows]),u=u,six=six,native_normal=normals,
        native_frame=np.array(frames),second=np.array(second),phase=t),stats


def main(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    cfg=constants();report=[]
    for j,t in enumerate(np.linspace(0,np.pi/2,5)):
        low,ls=develop(192,8,t,cfg);fine,fs=develop(384,16,t,cfg)
        change=float(np.max(np.abs(low['six']-fine['six'][::2,::2])))
        rec=dict(phase=float(t),six_jet_grid_change=change,coarse=ls,fine=fs)
        assert max(fs['angular_position'],fs['angular_frame'],fs['metric'],fs['mirror_position'],change)<2e-10,rec
        assert fs['curvature']<1.93,rec
        np.savez_compressed(out/f'actual-eccentric-equator-phase-{j}.npz',**fine)
        report.append(rec);print('TRUE_MOVING_EQUATOR',json.dumps(rec,sort_keys=True),flush=True)
    (out/'parameters-and-diagnostics.json').write_text(json.dumps(dict(cfg=cfg,rows=report),indent=1)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('out');main(parser.parse_args().out)
