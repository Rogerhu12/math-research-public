"""Use the saved disk map to change the initial installation and both terminal phases of two lids."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
import r940_test_true_harmonic_orbit_centroids_and_both_rigid_motion_signs_on_the_103rd_outward_movie as marks
from r940_solve_the_double_lid_complete_world_and_radial_tensor_with_its_own_diameter_and_two_cap_clearance import fixedside


def width(P,angles,side,cube):
    P=P[ConvexHull(P).vertices].copy();P[:,1]+=.405
    S=side.copy();S[:,1]+=.405;S=S[ConvexHull(S).vertices]
    dirs=[]
    for axis in range(3):
        for i in range(-cube,cube+1):
            for j in range(-cube,cube+1):
                d=np.roll([float(cube),i,j],axis);dirs.append(d/np.linalg.norm(d))
    U=np.unique(np.array(dirs),axis=0)
    def sup(X,v):
        return np.concatenate([(X@v[k:k+120].T).max(axis=0) for k in range(0,len(v),120)])
    fixed1=np.maximum(sup(P,U),sup(S,U));fixed2=np.maximum(sup(P,-U),sup(S,-U))
    out=[]
    for gamma in angles:
        lower=marks.compensate(P,-gamma);lower[:,1]*=-1
        a=np.maximum(fixed1,sup(lower,U));b=np.maximum(fixed2,sup(lower,-U))
        out.append(float((a+b).max()/(1-1/(4*cube**2))))
    return out


def quick(X,Y,sign):
    w=np.ones(len(X))/len(X);ix=np.arange(len(w))
    best=0.
    for it in range(18):
        v,Q,t=marks.align(X,Y,ix,w,sign);best=max(best,v)
        ds=np.sum((X@Q+t-Y)**2,axis=1)
        if ds.max()<=v*(1+1.e-6):break
        f=np.maximum(ds/(v+1.e-20),.05)**(.70 if it<9 else .37)
        w*=f;w+=1.e-10/len(w);w/=w.sum()
    return float(np.sqrt(best))


def main():
    cp,rp,wp,hp,out=map(Path,sys.argv[1:]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('world')
    ref=marks.disk.FastProfile(rp,cfg['reference_parameters']);raw=np.load(wp);aux=np.load(hp)
    if str(aux['world'])!=cfg['world_sha']:raise ValueError('material map')
    n,m=int(aux['grid_n']),int(aux['grid_m']);mesh,N=marks.disk.polar_mesh(ref,n,m)
    inv=marks.Inverse(mesh,N,m,aux['potential'])
    radii=np.unique(np.r_[np.geomspace(.0003,.14,30),np.linspace(.035,.98,46)])
    M=96;t=2*np.pi*np.arange(M)/M
    z=(radii[:,None]*np.exp(1j*t)).ravel();x,err=inv(z)
    P=marks.position(ref,raw,cfg,x);G=P.reshape(-1,M,3)
    S,_,A=fixedside(256);anchor=np.arange(32)*2*np.pi/32
    Sfix=np.stack((A*np.cos(anchor),np.full(32,-.405),A*np.sin(anchor)),axis=1)
    gamma_idx=np.arange(0,M//2+1,4)
    angles=np.array(gamma_idx)*2*np.pi/M
    r,th=ref.bank(208,240,.371);dP=marks.position(ref,raw,cfg,r*np.exp(1j*th))
    diams=width(dP,angles,S,cfg['cube'])
    clock_list=np.arange(0,M,8)
    prices={j:marks.compensate(np.roll(G,-j,axis=1).reshape(-1,3),j*2*np.pi/M) for j in clock_list}
    idx=np.arange(len(P)).reshape(-1,M)[::5,::4].ravel();small=P[idx];output=[]
    for k,gamma,D in zip(gamma_idx,angles,diams):
        def lower(X):return marks.mirror(marks.compensate(X,-gamma))
        X0=np.vstack((small,lower(small),Sfix[::2]))
        late={j:prices[j][idx] for j in clock_list}
        low={j:lower(late[j]) for j in clock_list}
        for a in clock_list:
            for b in clock_list:
                gap=abs(np.cos(gamma)-np.cos(gamma+(a-b)*2*np.pi/M))
                if gap<1.e-6:continue
                Y0=np.vstack((late[a],low[b],Sfix[::2]))
                pos=quick(X0,Y0,1);neg=quick(X0,Y0,-1)
                output.append((min(pos,neg)/D,int(k),int(a),int(b),D,pos,neg))
    output.sort(reverse=True)
    final=[]
    for _,k,a,b,D,_,_ in output[:14]:
        gamma=k*2*np.pi/M
        def lower(X):return marks.mirror(marks.compensate(X,-gamma))
        xx=np.vstack((P,lower(P),Sfix));yy=np.vstack((prices[a],lower(prices[b]),Sfix))
        seeds=np.r_[np.arange(0,len(P),max(1,len(P)//22)),len(P)+np.arange(0,len(P),max(1,len(P)//22)),
                    2*len(P)+np.arange(0,len(Sfix),4)]
        v1,i1,w1=marks.lower(xx,yy,1,seeds);v2,i2,w2=marks.lower(xx,yy,-1,seeds)
        final.append(dict(gamma=k,phi=a,psi=b,denominator=M,D=D,positive=v1,negative=v2,
                          ratio=min(v1,v2)/D,volume_factor=float(abs(np.cos(gamma)-np.cos(gamma+(a-b)*2*np.pi/M))),
                          i1=i1,w1=w1,i2=i2,w2=w2,coords=np.r_[xx[i1],xx[i2],yy[i1],yy[i2]]))
    best=max(final,key=lambda d:d['ratio'])
    plain={k:v for k,v in best.items() if k not in ('i1','i2','w1','w2','coords')}
    print('INDEPENDENT_INSTALLATION_AND_PHASES',json.dumps(plain),len(output),len(final),'inverse defect',err,flush=True)
    np.savez_compressed(out/'real-double-lid-free-installation-and-phase-witness.npz',**best,
                        angle_diameters=diams,installation_indices=gamma_idx,world=cfg['world_sha'],
                        harmonic_map_run=48330339043)
if __name__=='__main__':
    main()
