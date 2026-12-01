"""Evaluate the three exact circle-average conditions and endpoint moment on the physical waist."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


X=load('3f95_strong_waist_continuous_phase_mean_velocity')
T,Q,A,R,W,S=X.T,X.Q,X.A,X.R,X.W,X.S
dot=lambda x,y:np.sum(x*y,axis=-1)


def chart(f,j,x,u,h,sgn):
    P,V,U,Ar,B,D=f.six(j,x,u,h)
    g,ga,K=f.original.geometry(j,x,np.array([.139]))
    if np.max(abs(g[:,0,0,1]))>1e-12:
        raise ValueError('circle metric is not orthogonal')
    sx=sgn*np.sqrt(g[:,0,0,0])
    sp=sx[:,None,None]
    A0=(Ar-ga[:,0,0,0,None,None]*V)/(sp**2)
    V,B=V/sp,B/sp
    fr=np.sqrt(g[:,0,1,1])
    fs=ga[:,0,1,1]*fr/sx
    fss=-K[:,0]*fr
    m=P.mean(axis=1)
    mv=V.mean(axis=1)
    ma=A0.mean(axis=1)
    Z=P-m[:,None,:]
    V0=V-mv[:,None,:]
    Ac=A0-ma[:,None,:]
    M=dot(U,U).mean(axis=1)
    Ms=2*dot(U,B).mean(axis=1)
    Mss=2*(dot(B,B)-dot(D,A0)).mean(axis=1)
    c=fr/np.sqrt(M)
    logc=fs/fr-.5*Ms/M
    cp=c*logc
    cpp=c*(logc**2+fss/fr-(fs/fr)**2-.5*(Mss/M-(Ms/M)**2))
    def k(a):return a[:,None,None]
    U1=k(c)*U
    Vs=k(cp)*Z+k(c)*V0
    Bs=k(cp)*U+k(c)*B
    As=k(cpp)*Z+2*k(cp)*V0+k(c)*Ac
    Ds=k(c)*D
    phi=-dot(Vs,U1).mean(axis=1)/fr**2
    phis=-(dot(As,U1)+dot(Vs,Bs)).mean(axis=1)/fr**2-2*fs/fr*phi
    V1=Vs+k(phi)*U1
    A1=As+k(phis)*U1+2*k(phi)*Bs+k(phi**2)*Ds
    B1=Bs+k(phi)*Ds
    B2=1-dot(V1,V1).mean(axis=1)
    valid=(B2>1e-10)&(abs(mv[:,2])>1e-8)
    lower=np.min(B2)
    peak=curv=aver=0.
    if np.any(valid):
        ii=np.flatnonzero(valid)
        cm=np.sign(mv[ii,2])*np.sqrt(B2[ii])
        ca=-dot(V1[ii],A1[ii]).mean(axis=1)/cm
        V1[ii,:,2]+=cm[:,None]
        A1[ii,:,2]+=ca[:,None]
        e=dot(V1[ii],V1[ii])-1
        cross=dot(V1[ii],U1[ii])/fr[ii,None]
        gg=dot(U1[ii],U1[ii])/fr[ii,None]**2-1
        peak=np.max((abs(e+gg)+np.hypot(e-gg,2*cross))/2)
        aver=np.max(abs(np.stack([a.mean(axis=1) for a in (e,cross,gg)])))
        J=np.stack((V1[ii],U1[ii]),axis=-2)
        metric=J@J.swapaxes(-1,-2)
        n=np.cross(V1[ii],U1[ii]);n/=np.linalg.norm(n,axis=-1)[...,None]
        second=np.stack([dot(n,y) for y in (A1[ii],B1[ii],B1[ii],Ds[ii])],axis=-1).reshape(metric.shape)
        iv=np.linalg.inv(np.linalg.cholesky(metric))
        curv=np.max(abs(np.linalg.eigvalsh(iv@second@iv.swapaxes(-1,-2))))
    return dict(minimum_center_speed_squared=float(lower),minimum_x=float(x[B2.argmin()]),
                negative_rows=int((B2<0).sum()),squared_speed_not_regular=int((~valid).sum()),
                valid_rows=int(valid.sum()),feasible_angle_residual=float(peak),feasible_curvature=float(curv),
                mean_gram_roundoff=float(aver),scale_variation=float(np.max(abs(c-1))),
                phase_rate=float(max(abs(phi)))),(abs(sx),phi,B2,m)


def run(f,nr=101,na=193,nt=13):
    u=2*np.pi*np.arange(na)/na
    for h in np.linspace(0,np.pi/3,nt):
        for outer in (False,True):
            intervals=[(2,0.,1.,1),(3,0.,1.,1)] if not outer else [
                (1,(1.12-f.rb)/.12,0.,-1),(0,1.,0.,-1),
                (5,1.,0.,-1),(4,1.,(f.rb-1)/.12,-1)]
            branch=[]
            moment=np.zeros(2)
            chord=[]
            for j,a,b,sgn in intervals:
                x=np.linspace(a,b,nr)
                obs,(speed,phi,d,m)=chart(f,j,x,u,h,sgn)
                moment[0]+=abs(np.trapezoid(speed*np.sqrt(np.maximum(0,d)),x))
                moment[1]+=sgn*np.trapezoid(speed*phi,x)
                if not chord:chord.append(m[0])
                endpoint=m[-1]
                branch.append(dict(chart=j,**obs))
            span=float(np.linalg.norm(endpoint-chord[0]))
            print(json.dumps(dict(stage='actual-circle-scale-shift-and-center-budget',physical=f.physical,
                 g=f.original.metric_id,h=float(h),band='outer' if outer else 'inner',chart=branch,
                 positive_part_center_length=float(moment[0]),prescribed_center_chord=span,
                 endpoint_chord_slack=float(moment[0]-span),integrated_angle_shift=float(moment[1]),
                 node_count=nr,angles=na,all_parts_positive=all(o['negative_rows']==0 for o in branch))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for s in ('exterior','opening','donor'):p.add_argument(s,type=Path)
    p.add_argument('--ring',type=Path)
    p.add_argument('--profile',type=int,default=1)
    p.add_argument('--outer',type=Path)
    p.add_argument('--analytic',action='store_true')
    opt=p.parse_args()
    f=T.load_family(opt.exterior,opt.opening,opt.donor,opt.ring,opt.profile,opt.outer) if opt.ring else (
        X.load_family(opt.exterior,opt.opening,opt.donor,opt.profile,opt.outer,opt.analytic))
    run(f)
