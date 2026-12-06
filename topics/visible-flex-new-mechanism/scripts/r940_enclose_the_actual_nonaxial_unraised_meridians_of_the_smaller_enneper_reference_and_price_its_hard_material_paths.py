"""Upper bounds using only true weak-sector geometry, the fixed quarter, and exact cap segments."""
import json,sys
from pathlib import Path
import numpy as np
from paths import cap
from sewn_native import base
from poseheight import Slab

q=.8352;R=.47;a=.9416;H=2.0048;rs=.47005;tau=.0001;side=.0004;ell=.9426;c=.05
L=np.pi*rs/2+tau;n=2*q/(1+q*q);m=(1-q*q)/(1+q*q)

def raw_limbs():
    styles=[]
    angles=np.r_[np.linspace(-.21,.21,43)+np.pi/2,np.linspace(-.21,.21,43)+3*np.pi/2]
    for u in angles:
        e=np.array([np.cos(u),np.sin(u)])
        P,N=cap(np.array([q]),np.array([u]),0.,H);P,N=P[0],N[0]
        C=P-R*N
        Cprime=np.array([-(q+R*n)*np.sin(u)+q**3*np.sin(3*u),(q-R*n)*np.cos(u)+q**3*np.cos(3*u)])
        wall=np.array([Cprime[1],-Cprime[0]])/np.linalg.norm(Cprime)
        rho=np.linalg.norm(C[:2]);er=C[:2]/rho
        dot=er@wall
        low=(a-rho-tau)/(rs+R);hi=(a-rho)/(rs+R)
        assert .0016<rho<.55 and 0<low<hi<1 and dot>0
        gamma=np.arcsin(low);cosmin=np.sqrt(1-hi*hi)
        upper=R*np.arccos(np.clip(N[:2]@wall,-1,1))+C[2]-2*rs+2*L
        upper+=-rs*(gamma+np.sqrt(1-low*low)-1)-R*cosmin+R*np.arccos(low*dot)
        styles.append([u,np.angle(er[0]+1j*er[1]),rho,upper+2e-7])
    return np.asarray(styles)

def data(n):
    paths=raw_limbs();U=[];M=[];P=[];N=[];rad=[];ang=[];to=[];to_phi=[]
    def store(v,point,normal):M.append(v);P.append(point);N.append(normal)
    for frac in (0.,.35,.67,1.):
        u=np.linspace(0,2*np.pi,n,endpoint=False) if frac else np.zeros(1)
        pp=np.full(len(u),frac*q);X,N0=cap(pp,u,0,H)
        for p,theta,x,no in zip(pp,u,X,N0):
            store([0,p,theta],x,no);rad.append(p);ang.append(theta)
    count=len(P)
    end=base.quarter(np.array([L]),rs,tau)
    g=end[0][0]
    for u in np.linspace(0,2*np.pi,2*n,endpoint=False):
        e=np.array([np.cos(u),np.sin(u)]);ey=np.array([0.,1.])
        def lid(category,offset,xy,z,normal,distance):
            store([category,offset,u],np.r_[xy,z],normal);to.append(distance);to_phi.append(u)
        lid(6,a,a*e,0.,np.array([0.,0.,1.]),0.)
        if abs(c*e[1])<.0001:continue
        outer=ell*e+(c*ey if e[1]>0 else 0.)
        flat=np.linalg.norm(outer-a*e)
        for frac in (0.,.25,.50,.75,1.):
            s=L*frac
            w,d,turn,_,_=base.quarter(np.array([s]),rs,tau);w,d,turn=w[0],d[0],turn[0]
            for lower in (False,True):
                z=-2*g-side+d if lower else -d
                no=np.r_[np.sin(turn)*e,(-1 if lower else 1)*np.cos(turn)]
                leg=2*L+side-s if lower else s
                lid(8 if lower else 7,s,outer+w*e,z,no,flat+leg)
        for frac in (0.,.6,1.):
            xy=frac*ell*e
            lid(9,frac*ell,xy,-2*g-side,np.array([0.,0.,-1.]),flat+2*L+side+np.linalg.norm(xy-outer))
    zz=np.asarray(rad)*np.exp(1j*np.asarray(ang))
    endpoints=q*np.exp(1j*paths[:,0])
    dif=abs(zz[:,None]-endpoints)
    capupper=dif*(1+(abs(zz[:,None])**2+q*q+(zz[:,None]*np.conj(endpoints)).real)/3)
    phi=np.asarray(to_phi)
    lidtravel=a*abs(np.angle(np.exp(1j*(phi[None,:]-paths[:,1,None]))))+np.array(to)[None,:]
    # paths enter the old flat at the true normal-bearing radius a before travelling inside that lid.
    D=np.min(capupper[:,:,None]+paths[None,:,3,None]+lidtravel[None,:,:],axis=1)+2e-7
    U=np.column_stack((np.zeros((len(zz),len(zz))),D))
    return dict(positions=np.array(P),normal=np.array(N),labels=np.array(M),selected=np.arange(count),
                targets=np.arange(len(P)),true_upper=U),paths

def main(poses,out):
    out.mkdir(parents=True,exist_ok=True)
    data0,legs=data(24);np.savez_compressed(out/'nonaxial-entire-fixture.npz',**data0,limbs=legs)
    runs=json.loads(poses.read_text());results=[]
    for k in (3,6):
        from scipy.spatial.transform import Rotation
        u=[np.zeros(3),np.array(runs[k]['parameters'][:3])]
        for axis in np.eye(3):
            for s in (.25,.5,.75,1.):u.append(s*np.pi*axis)
        for j,h in enumerate(u):
            slab=Slab(data0,runs[k]['time'],Rotation.from_rotvec(h).as_matrix(),2)
            v,n,boxes,done=slab.cover(7)
            row=dict(time=runs[k]['time'],rotation=h.tolist(),evals=v,empty=bool(done and not boxes),
                     whole=done,held_boxes=len(boxes),centers=sum(bool(b[-1]) for b in boxes))
            results.append(row)
            print('NONAXIAL_TRUE_PATH_WINDOW',json.dumps(row),flush=True)
    (out/'nonaxial-real-path-windows.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main(*map(Path,sys.argv[1:3]))
