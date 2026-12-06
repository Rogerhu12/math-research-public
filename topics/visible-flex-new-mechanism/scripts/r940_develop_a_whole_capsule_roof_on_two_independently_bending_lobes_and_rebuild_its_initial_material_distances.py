"""A smooth capsule cross-section with an exactly flat open centre.
The same central material strip can turn two whole roof lobes independently.
The roof chart is the fixed material (x,z) of the new initial core, with true profile arclength v(z).
"""
from pathlib import Path
import sys,json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
import cycle
import roof
import graph

R=roof.R
A=.20
E=.0004
B=3.2198
D=.80
W=.08
GA,GL=leggauss(24)

def smooth(t):
    return t**3*(10+t*(-15+6*t))
def core_height(z):
    u=abs(z)-A;s=np.sign(z);t=np.clip(u/E,0.,1.);J=t**4*(2.5+t*(-3.+t))
    m=np.where(u<E,E*J,u-E/2)
    dm=s*smooth(t)
    d2=30*t*t*(1-t)**2/E
    d3=s*60*t*(1-t)*(1-2*t)/(E*E)
    h=np.sqrt(B*B-m*m);h1=-m*dm/h
    h2=-(dm*dm+m*d2+h1*h1)/h
    h3=-(3*dm*d2+m*d3+3*h1*h2)/h
    return h,h1,h2,h3

def normal_profile(z,side=1):
    z=np.asarray(z).ravel();zero=z*0;h,h1,h2,h3=core_height(z)
    O=roof.evec(zero,zero);U=roof.evec(zero,-h1,side+zero)
    N=roof.normalize([U,roof.evec(zero,-h2),O,roof.evec(zero,-h3),O,O])
    return h,h1,h2,N[0],N[1],N[3]

def initial_roof(x,z,side=1):
    x,z=np.broadcast_arrays(x,z);x=x.ravel();z=z.ravel();zero=z*0
    h,p,k,N,Nz,Nzz=normal_profile(z,side);O=roof.evec(zero,zero)
    J=np.array([roof.evec(x,z,side*h)+R*N,roof.evec(1+zero,zero),roof.evec(zero,1+zero,side*p)+R*Nz,O,O,roof.evec(zero,zero,side*k)+R*Nzz])
    return roof.move(J,1.)

def angle_speed(z):
    f=initial_roof(0*np.asarray(z),z);u=f[2];a=f[5]
    v=np.hypot(u[:,1],u[:,2]);ang=np.arctan2(-u[:,1],u[:,2])
    ap=(u[:,1]*a[:,2]-u[:,2]*a[:,1])/v**2
    vp=np.einsum('ij,ij->i',u,a)/v
    return ang,v,ap,vp

def boundary(s,t,fan,side):
    s,t=np.broadcast_arrays(s,t);s=s.ravel();t=t.ravel()
    X,T,N,k,dk,C,Cs,Css=roof.curvej(s,1.)
    h,p,kk,Nb,Nz,Nzz=normal_profile(C[:,2],side)
    y1=p*Cs[:,2];y2=kk*Cs[:,2]**2+p*Css[:,2]
    zero=s*0;O=0*X;ey=lambda q:roof.evec(zero,zero,side*q)
    if not fan:
        return roof.move(np.array([X+ey(t*h),T+ey(t*y1),ey(h),roof.scale(k,N)+ey(t*y2),ey(y1),O]),1.)
    c=C+ey(h);dc=Cs+ey(y1);dd=Css+ey(y2)
    B1=roof.scale(Cs[:,2],Nz);B2=roof.scale(Cs[:,2]**2,Nzz)+roof.scale(Css[:,2],Nz)
    N1=-roof.scale(k,T);N2=-roof.scale(dk,T)-roof.scale(k*k,N)
    L=roof.normalize(np.array([roof.scale(1-t,N)+roof.scale(t,Nb),roof.scale(1-t,N1)+roof.scale(t,B1),Nb-N,
       roof.scale(1-t,N2)+roof.scale(t,B2),B1-N1,O]))
    return roof.move(np.array([c,dc,O,dd,O,O])+R*L,1.)

def turn(x):
    u=abs(x);t=np.clip((u-D+W)/W,0.,1.)
    # Integral of 1-S5 in the final transition, with half its width as total mass.
    jint=t**4*(2.5+t*(-3.+t));g=np.minimum(u,D-W)+W*(t-jint)
    f=np.sign(x)*g/(D-W/2);df=(1-smooth(t))/(D-W/2)
    return f,df

def derivative_data(p):
    z=p[:,1];a,v,ap,vp=angle_speed(z)
    return a,v,ap,vp

class SplitRoof:
    def __init__(self,p):
        self.p=p;self.x=p[:,0];self.z=p[:,1];zmax=3.409
        self.h0=float(initial_roof(np.zeros(1),np.zeros(1))[0,0,1])
        self.zero=np.zeros(len(p))
        # Only points in the flat profile occur in the whole material neck |x|<=D.
        if np.any((abs(self.x)<=D)&(abs(self.z)>A+1e-10)):raise ValueError('receiver outside flat neck')
        transitions=[A,A+E]
        for q in (roof.a,roof.a+roof.width):
            def dy(z):
                _,_,_,n,_,_=normal_profile(np.array([z]));return core_height(np.array([z]))[0][0]+R*n[0,1]-q
            if dy(0)*dy(zmax)<0:transitions.append(brentq(dy,0,zmax,xtol=1e-14))
        mesh=np.unique(np.r_[self.z,np.arange(-zmax,zmax,.028),zmax,-zmax,0.,transitions,-np.array(transitions)])
        self.idx=np.searchsorted(mesh,self.z);self.origin=np.searchsorted(mesh,0.);dz=np.diff(mesh)
        z=(mesh[:-1,None]+dz[:,None]*(1+GA)/2)
        a,v,_,_=angle_speed(z.ravel());a=a.reshape(z.shape);v=v.reshape(z.shape)
        self.A=np.stack((a,np.sin(2*a),np.sin(4*a)),axis=-1);self.weight=v*GL*dz[:,None]/2
        self.a,self.v,self.ap,self.vp=derivative_data(p)
        # For the hinge integrate a single fixed signed arclength graph. Outside, continue by its end tangent.
        self.u=np.clip(self.x,-D,D)
        lattice=np.unique(np.r_[self.u,0.,-D,-D+W,D-W,D])
        self.xi=np.searchsorted(lattice,self.u);self.xo=np.searchsorted(lattice,0.)
        dx=np.diff(lattice);qx=lattice[:-1,None]+dx[:,None]*(1+GA)/2
        self.f=turn(qx)[0];self.xweight=dx[:,None]*GL/2
        self.ft,self.dft=turn(self.u)
    def six(self,c):
        h,m,s2,s4,dz,al,be,tilt=c
        f=self.ft;theta=al*f+be*f*f;dtheta=(al+2*be*f)*self.dft
        at=al*self.f+be*self.f**2
        def primitive(v,w,idx,origin):
            v=np.r_[0.,np.cumsum(np.sum(v*w,axis=1))];return v[idx]-v[origin]
        ax=primitive(np.cos(at),self.xweight,self.xi,self.xo)
        ay=primitive(np.sin(at),self.xweight,self.xi,self.xo)
        half=np.c_[np.cos(theta),np.sin(theta),self.zero]
        perp=np.c_[-np.sin(theta),np.cos(theta),self.zero]
        ez=np.c_[self.zero,self.zero,1+self.zero]
        beta=self.A@np.array([m,s2,s4])
        yy=primitive(-np.sin(beta),self.weight,self.idx,self.origin)
        zz=primitive(np.cos(beta),self.weight,self.idx,self.origin)
        bt=m*self.a+s2*np.sin(2*self.a)+s4*np.sin(4*self.a)
        bz=(m+2*s2*np.cos(2*self.a)+4*s4*np.cos(4*self.a))*self.ap
        Y=np.c_[ax,ay+h,zz+dz]+roof.scale(self.x-self.u,half)+roof.scale(yy,perp)
        T=-roof.scale(np.sin(bt),perp)+roof.scale(np.cos(bt),ez)
        N=roof.scale(np.cos(bt),perp)+roof.scale(np.sin(bt),ez)
        O=0*Y
        J=np.array([Y,half,roof.scale(self.v,T),roof.scale(dtheta,perp),O,roof.scale(self.vp,T)-roof.scale(self.v*bz,N)])
        # A true rigid pitch of the entire upper cap about its own longitudinal centre.
        cs=np.cos(tilt);sn=np.sin(tilt);Q=np.array([[1.,0,0],[0,cs,-sn],[0,sn,cs]])
        pivot=np.array([0.,h,dz]);J[0]-=pivot;J=J@Q.T;J[0]+=pivot
        return J,N@Q.T,np.maximum(abs(dtheta),abs(bz/self.v))
    def at_world(self,c):
        j,n,k=self.six(c);return j[0],n,k

def init(raw,out):
    from scipy.spatial import cKDTree
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra
    from scipy.spatial.distance import cdist
    src=np.load(raw);h,p=src['h'],src['p'];out=Path(out);out.mkdir(parents=True,exist_ok=True)
    s=np.linspace(0,cycle.PERIMETER,1552,endpoint=False);S,V=np.meshgrid(s,np.linspace(.0001,.9999,31),indexing='ij')
    cloud=[];summary={}
    for fan in (True,False):
        for side in (-1,1):
            J=boundary(S,V,fan,side);kl,kh,_=roof.curvature(J);name=f'{"fan" if fan else "wall"}-{side}'
            summary[name]=[len(J[0]),float(kl.min()),float(kh.max())]
            np.savez_compressed(out/(name+'.npz'),six=J,S=S.ravel(),V=V.ravel());cloud.append(J[0])
    st=np.linspace(0,cycle.QUARTER,821);C=roof.curvej(st,1.)[5]
    vals=np.linspace(-1,1,77);x=np.broadcast_to(C[:,0,None],(len(C),len(vals))).ravel();z=(C[:,2,None]*vals).ravel()
    for side in (-1,1):
        J=initial_roof(np.r_[x,-x],np.r_[z,z],side);kl,kh,_=roof.curvature(J);summary[f'roof-{side}']=[len(J[0]),float(kl.min()),float(kh.max())]
        cloud.append(J[0]);np.savez_compressed(out/f'roof-{side}.npz',six=J)
    hw,_=graph.wall(h,1);up=initial_roof(p[:,0],p[:,1])[0];down=initial_roof(p[:,0],p[:,1],-1)[0]
    anchors=np.vstack((hw,up,down));cloud=np.vstack(cloud)
    _,cells=np.unique(np.floor(cloud/.10).astype(int),axis=0,return_index=True)
    X=np.vstack((anchors,cloud[np.sort(cells)]));pairs=cKDTree(X).query_pairs(.62,output_type='ndarray')
    length=np.linalg.norm(X[pairs[:,0]]-X[pairs[:,1]],axis=1)
    rad=.9954;edge=2*rad*np.arcsin((length+4e-8)/(2*rad));i,j=pairs.T
    mat=csr_matrix((np.r_[edge,edge],(np.r_[i,j],np.r_[j,i])),shape=(len(X),len(X)));tab=np.empty((len(anchors),len(anchors)));pred=[]
    for i in range(0,len(anchors),48):
        ids=np.arange(i,min(i+48,len(anchors)));v,pr=dijkstra(mat,indices=ids,return_predecessors=True);tab[ids]=v[:,:len(anchors)]
        if i<len(h):pred.append(pr[:min(len(pr),len(h)-i)].astype(np.int32))
    if not np.all(np.isfinite(tab)):raise ValueError('new reference graph not connected')
    np.savez_compressed(out/'capsule-material-table.npz',h=h,p=p,X=X,receiver_X=anchors,D=tab,radius=rad,edges=len(edge))
    np.savez_compressed(out/'capsule-material-predecessors.npz',predecessors=np.vstack(pred))
    prof=SplitRoof(p);c=np.array([prof.h0,1.,0,0,0,0,0,0]);original=initial_roof(*p.T)
    ja,_,_=prof.six(c);ref=np.max(abs(ja-original),axis=(1,2))
    probe,_,kk=prof.six([prof.h0,.7,.12,0,.1,.57,-.05,.18]);g=roof.metric(probe);g0=roof.metric(original)
    ri=[np.argmin(np.linalg.norm(h-np.array([k*cycle.QUARTER,0.]),axis=1)) for k in (1,3)]
    data=dict(pieces=summary,new_graph_points=len(X),edges=len(edge),h=len(h),p=len(p),width=float(tab[tuple(ri)]),repro=ref.tolist(),probe_metric=float(np.max(abs(g-g0))),probe_k=float(max(kk)))
    print('NEW_CAPSULE_INITIAL_GRAPH',json.dumps(data,separators=(',',':')),flush=True)
    (out/'summary.json').write_text(json.dumps(data,separators=(',',':')))
if __name__=='__main__':init(*sys.argv[1:])
