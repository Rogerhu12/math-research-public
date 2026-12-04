"""Independent physical audit on a finer grid for the native Bonnet shoulder."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from c9e73f4a_constructive_world import Shoulder, scalar


def symmetric_points(quadrant, normals, plane):
    all_points=[];all_normals=[]
    for sx in (-1,1):
        for sy in (-1,1):
            for sz in (-1,1):
                signs=np.array([sx,sy,sz]);p=quadrant.copy();p[:,2]-=plane
                all_points.append(p*signs);all_normals.append(normals*signs)
    xyz=np.vstack(all_points);n=np.vstack(all_normals)
    _,keep=np.unique(np.round(xyz,11),axis=0,return_index=True)
    return xyz[keep],n[keep]


def ordered_pairs(x,n):
    maxds=0.;minr=np.inf
    xx=np.einsum('ij,ij->i',x,x);nn=np.einsum('ij,ij->i',x,n)
    for j in range(0,len(x),80):
        sl=slice(j,min(j+80,len(x)));ds=xx[sl,None]+xx[None,:]-2*x[sl]@x.T
        normal=abs(n[sl]@x.T-nn[sl,None]);ok=(ds>1e-14)&(normal>1e-12)
        minr=min(minr,np.min(np.divide(ds,2*normal,out=np.full_like(ds,np.inf),where=ok)))
        maxds=max(maxds,float(np.max(ds)))
    return np.sqrt(maxds),minr


def area_clock(model,v):
    X,S,U,SS,SU,UU=model.base+np.einsum('ksdp,p->ksd',model.B,v)
    cross=np.cross(S,U);J=np.linalg.norm(cross,axis=1);N=cross/J[:,None]
    Jt=np.einsum('sd,sd->s',N,np.cross(SS,U)+np.cross(S,SU))
    def rect(a):return a.reshape(model.nt,model.nq)
    def primitive(a):return cumulative_simpson(a,x=model.u,axis=1,initial=0.)
    cum,cumt=primitive(rect(J)),primitive(rect(Jt));qmax=model.u[-1]
    w=qmax*cum/cum[:,-1:];wu=qmax*rect(J)/cum[:,-1:]
    wt=qmax*cumt/cum[:,-1:]-w*cumt[:,-1:]/cum[:,-1:]
    Ut=U/wu.ravel()[:,None];St=S-U*(wt/wu).ravel()[:,None]
    E=rect(np.einsum('ij,ij->i',St,St));G=rect(np.einsum('ij,ij->i',Ut,Ut));F=rect(np.einsum('ij,ij->i',St,Ut))
    avg=lambda a:primitive(a*wu)[:,-1:]/qmax
    E0,G0=avg(E),avg(G);de=E/E0-1;dg=G/G0-1;f=F/np.sqrt(E0*G0)
    e=.5*(abs(de+dg)+np.sqrt((de-dg)**2+4*f*f))
    return X,N,dict(operator_Gram=float(e.max()),max_angle_clock_shear=float(abs(wt).max()),
                    min_clock_speed=float(wu.min()),max_clock_speed=float(wu.max()),
                    terminal_clock_radial_slope=float(abs(wt[-1]).max()))


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('state');parser.add_argument('--nt',type=int,default=49);parser.add_argument('--nq',type=int,default=33);parser.add_argument('--budget',type=float,default=1.42);parser.add_argument('--curvature',type=float,default=3.45);z=parser.parse_args()
    with np.load(z.state) as d:
        p=d['params'];m=Shoulder(p,int(d['spans']),int(d['harmonics']),float(d['length']),z.nt,z.nq,z.budget,z.curvature);v=d['v']
    X,N,clock=area_clock(m,v);native=m.evaluation(v,report=True);ray=m.cap_movie
    capP=ray[:,0].reshape(-1,3);capN=ray[:,3].reshape(-1,3);h=v[m.iz];P,n=symmetric_points(np.vstack((X,capP)),np.vstack((N,capN)),h)
    diameter,normal=ordered_pairs(P,n)
    x,y=m.capjet[0,0,0,0],m.capjet[0,0,-1,1];a=h-m.capjet[0,0,0,2];b=h-m.capjet[0,0,-1,2]
    delta=np.hypot(x-y,abs(a)-abs(b));R=scalar(p);rr=np.linspace(0,1,250);hh,_,H=R(rr);A=p[0]*np.exp(-2*hh)/(1-p[2]**2*rr**4)
    print(json.dumps(dict(state_sha256=hashlib.sha256(Path(z.state).read_bytes()).hexdigest(),parameters=p.tolist(),
                         native=native,area_clock=clock,R1243_cardinals=[x,y,a,b],R1243_eight_mark_lower=delta,
                         ordered_points=len(P),diameter_sample_lower=diameter,ordered_normal_radius_sample_upper=normal,
                         material_witness_over_sampled_diameter=delta/diameter,normal_radius_over_sampled_diameter=normal/diameter,
                         kappa_cap_sample=float(np.max(np.abs(H)+np.abs(A)))),sort_keys=True))
if __name__=='__main__':main()
