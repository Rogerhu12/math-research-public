"""A three-dimensional normal-offset core for the P=2.23 positive-exit cap and south planar disk."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.integrate import simpson
import physical

R=.434
r=.43
A=.35
H=-2.
out=Path('out')
def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/np.maximum(1e-15,norm(x))[...,None]
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def du(x,n=1):
    k=np.fft.fftfreq(x.shape[-2],1/x.shape[-2])
    return np.fft.ifft((1j*k[:,None])**n*np.fft.fft(x,axis=-2),axis=-2).real
def surface(S,lo,hi,v):
    direction=hi-lo
    c=lo+v*direction
    n=unit(np.cross(direction,du(c)))
    return c+R*n,n
def arc(C,a,b,v):
    E=unit(du(C))
    a=unit(a-dot(a,E)[:,None]*E);b=unit(b-dot(b,E)[:,None]*E)
    angle=np.arctan2(dot(E,np.cross(a,b)),dot(a,b))
    n=np.cos(v*angle)[:,None]*a+np.sin(v*angle)[:,None]*np.cross(E,a)
    return C+R*n,n,angle
class Geometry:
    def __init__(self,field,stride,variant):
        self.X=field['six'][:,:,0][:,::stride]
        self.N=field['normal'][:,::stride]
        self.rad=field['s'];self.u=field['u'][::stride];u=self.u
        c=np.cos(u);s=np.sin(u)
        e=np.stack((c,s,0*c),axis=-1)
        C=self.X[-1]-R*self.N[-1];Q=A*e;Q[:,2]=H+R
        a0,a1,f,freeze=variant
        h=.03+f*c**4
        dh=(a0+a1*s**8)[:,None]*e
        B=C+h[:,None]*(Q-C)+dh
        if freeze:
            NN=self.N[-1]
            bad=dot(B-C,NN)+.009
            B-=np.maximum(0,bad+np.sqrt(bad*bad+1.e-5))[:,None]*NN/2
        self.C=C;self.B=B;self.Q=Q
        n0=self.N[-1];n5=e*0;n5[:,2]=-1.
        n1=surface(None,C,B,0.)[1];n2=surface(None,C,B,1.)[1]
        n3=surface(None,B,Q,0.)[1];n4=surface(None,B,Q,1.)[1]
        self.faces=((C,n0,n1),(C,B),(B,n2,n3),(B,Q),(Q,n4,n5))
        self.angles=[arc(*self.faces[i],0)[2] for i in (0,2,4)]
        self.names=('upper-fan','ledge','middle-fan','sloping-wall','lower-fan')
    def value(self,i,v):
        k=self.faces[i]
        if len(k)==2:return surface(None,*k,v)
        return arc(*k,v)[:2]
    def field(self,i,v):
        h=1.e-4
        v=np.asarray(v)
        zz=[self.value(i,t) for t in v];pos=np.array([z[0] for z in zz]);N=np.array([z[1] for z in zz])
        # Sample the derivatives of the displayed continuous formula at these stations.
        # Centered radial differences use its smooth local extension at each edge.
        plus=np.array([self.value(i,t+h)[0] for t in v]);minus=np.array([self.value(i,t-h)[0] for t in v])
        plus2=np.array([self.value(i,t+2*h)[0] for t in v]);minus2=np.array([self.value(i,t-2*h)[0] for t in v])
        V=(8*(plus-minus)-(plus2-minus2))/(12*h);V2=(-plus2+16*plus-30*pos+16*minus-minus2)/(12*h*h)
        U=du(pos);U2=du(pos,2);VU=du(V)
        six=np.stack((pos,V,U,V2,VU,U2),axis=2)
        co=np.cross(V,U);area=norm(co);orientation=dot(co,N)
        ss=dot(V,V);su=dot(V,U);uu=dot(U,U)
        denom=np.maximum(area**2,1e-25)
        b0=dot(V2,N);b1=dot(VU,N);b2=dot(U2,N)
        tr=(b0*uu+b2*ss-2*b1*su)/denom;det=(b0*b2-b1**2)/denom
        gap=np.sqrt(np.maximum(0.,tr**2-4*det))
        k=np.stack(((tr-gap)/2,(tr+gap)/2),axis=-1)
        aidx=np.unravel_index(np.argmax(np.abs(k)),k.shape)
        st=dict(name=self.names[i],minimum_orientation=float(orientation.min()),
                peak=float(np.abs(k).max()),peak_at=list(map(int,aidx)),min_area=float(area.min()),
                area=float(2*np.pi*simpson(area.mean(1),x=v)))
        return six,N,k,st
def diameter(X,offset):
    a,b,s,vel,cap=physical.diameter(X,offset,4.30)
    i=int(np.argmax(s));return [float(s[i]+offset),int(a[i]),int(b[i])]
def signed_cloud(X,N):
    d={}
    plus=X+r*N;minus=X-r*N
    for nm,P,Q,v in [('ordinary-plus',plus,X,r),('ordinary-minus',minus,X,r),('opposite-plus',plus,minus,2*r),('opposite-minus',minus,plus,2*r)]:
        v1,i=cKDTree(Q).query(P);j=int(np.argmin(v1));d[nm]=[float(v1[j]-v),j,int(i[j])]
    d['inward-diameter']=diameter(minus,2*r);d['point-diameter']=diameter(X,0)
    return d
def main():
    out.mkdir(exist_ok=True);c=json.loads(Path('input.json').read_text());code=int(sys.argv[1])
    par=c['variants'][code];b=np.load(next(Path('retained').rglob('actual-positive-exit-complete-disk.npz')))
    for stride,nv,tag in [(4,15,'work'),(2,29,'held')]:
        model=Geometry(b,stride,par);v=np.linspace(0,1,nv);u=model.u
        P=[];N=[];allfields={};stat=[];length=np.zeros(len(u));jumps=[]
        for i in range(5):
            W,B,K,row=model.field(i,v)
            P.extend(W[:-1,:,0]);N.extend(B[:-1])
            if i:
                jumps.append([float(norm(W[0,:,0]-prev).max()),float(norm(B[0]-pn).max())])
            prev=W[-1,:,0];pn=B[-1]
            length+=simpson(norm(W[:,:,1]),x=v,axis=0);stat.append(row)
            allfields[model.names[i]+'-six']=W;allfields[model.names[i]+'-normal']=B;allfields[model.names[i]+'-curvature']=K
        rr=np.linspace(A,0,11)[:,None];disk=np.stack((rr*np.cos(u),rr*np.sin(u),H+rr*0+u[None,:]*0),axis=-1)
        dn=np.zeros_like(disk);dn[...,2]=-1
        core=model.X[::4];cn=model.N[::4]
        rings=[*core[:-1],*P,*disk];normals=[*cn[:-1],*N,*dn]
        X=np.asarray(rings);Y=np.asarray(normals);balls=signed_cloud(X.reshape(-1,3),Y.reshape(-1,3))
        IX=np.arange(len(rings))[::2]
        if IX[-1]!=len(rings)-1:IX=np.r_[IX,len(rings)-1]
        mesh=physical.tri_audit(X[IX,::2])
        angles=[[float(a.min()),float(a.max())] for a in model.angles]
        report=dict(variant=par,mesh=tag,angles=angles,components=stat,signed_balls=balls,
            triangles=mesh,position_normal_jump=jumps,weak_strong_lengths=[float(length[0]),float(length[len(u)//4])],
            lower_upper_lengths=[float(length.min()),float(length.max())],cap_radius=A,cap_z=H,
            all_piece_area=float(sum(i['area'] for i in stat)))
        print('POSITIVE_EXIT_INNER_CORE_AND_TRUE_FANS',tag,code,json.dumps(report),flush=True)
        (out/f'{tag}-{code}-complete-core.json').write_text(json.dumps(report,indent=1))
        np.savez_compressed(out/f'{tag}-{code}-five-actual-normal-sections.npz',u=u,v=v,physical_meridian_length=length,
           inner_curve=model.C,ledge_curve=model.B,receiving_curve=model.Q,upper_source=core,upper_source_normal=cn,lower_disk=disk,**allfields)
if __name__=='__main__':main()
