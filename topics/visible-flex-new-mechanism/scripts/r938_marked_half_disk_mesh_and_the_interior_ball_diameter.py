"""Two fixed material meshes of the R938 thick wall and its complete long moving sleeve."""
import numpy as np
from scipy.spatial import Delaunay, cKDTree
from scipy.spatial.distance import pdist
from r859_material_two_jets_with_variations import variable
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import (
    T, RB, RI, TAU, ZTOP, EDGE, BUFFER, FLAT, END, MID, MARKS, SIX,
    hard, fields, material, side, sample_marks)

PHASES=(0., np.pi/4, np.pi/2, np.pi)


def forms(y):
    p,a,b,aa,ab,bb=np.moveaxis(y,-2,0)
    dot=lambda x,z: np.sum(x*z,axis=-1)
    v=np.cross(a,b); area=np.linalg.norm(v,axis=-1)
    if np.any(area<1e-13) or not np.isfinite(y).all():
        raise ArithmeticError('singular or nonfinite physical two-jet')
    n=v/area[...,None]
    e,f,g=dot(a,a),dot(a,b),dot(b,b)
    l,m,h=dot(aa,n),dot(ab,n),dot(bb,n)
    tr=(l*g+h*e-2*m*f)/area**2
    det=(l*h-m*m)/area**2
    k=abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-det))
    return p,n,k,e,f,g


def ring(phi,r,z):
    return np.stack(np.broadcast_arrays(r*np.cos(phi),r*np.sin(phi),z+0*phi),axis=-1)


def rotate(x,angle):
    c,s=np.cos(angle),np.sin(angle)
    y=x.copy()
    y[...,0],y[...,1]=c*x[...,0]-s*x[...,1],s*x[...,0]+c*x[...,1]
    return y


class Grid:
    def __init__(self,nr,na):
        self.na=na
        self.phi=p=2*np.pi*np.arange(na)/na
        self.s=s=np.unique(np.r_[np.linspace(0.,END,nr+1),EDGE,EDGE+.12,
                EDGE+BUFFER,EDGE+BUFFER+1,EDGE+BUFFER+1+MID,END-FLAT-.12,END-FLAT])
        self.six,self.basis=fields(s,p)
        self.d=material(s)[0]
        rr=np.linspace(0.,T,max(5,nr//3)+1)[1:-1,None]
        rr=variable(rr,(1,0,0)); pp=variable(p[None,:],(0,1,0))
        f=hard(rr,pp)
        core=np.stack([np.stack([np.broadcast_to(j.at(i,k),(len(rr.value),na)) for j in f],
                              axis=-1) for i,k in SIX],axis=-2)
        self.core=forms(core)[:3]
        tt=np.unique(np.r_[np.linspace(0.,np.pi,max(12,nr)+1),
                      np.arccos(np.linspace(-1/16,1/16,9))])
        r,z,sn,cs,kr=side(tt)
        stationary=ring(p[None,:],r[:,None],z[:,None])
        normals=ring(p[None,:],sn[:,None],cs[:,None])
        ks=np.maximum(abs(sn/r),kr)[:,None]*np.ones((1,na))
        xy=np.concatenate([ring(p,q,0.)[:,:2] for q in np.linspace(0.,RI,max(5,nr//3)+1)[1:-1]])
        ids=[xy,np.array([[0.,0.]])]
        for a,b,rad in MARKS:
            ids.append(np.array([[a,b]]))
            for f0 in (.48,.83,1.):
                ids.append(np.array([a,b])+f0*rad*np.array([np.cos(p),np.sin(p)]).T)
        xy=np.unique(np.round(np.concatenate(ids),14),axis=0)
        h,normal=sample_marks(*xy.T)
        self.static=(np.vstack((stationary.reshape(-1,3),np.c_[xy,z[-1]-h])),
                     np.vstack((normals.reshape(-1,3),normal)),
                     np.r_[ks.ravel(),np.full(len(h),.314)])
        rings=len(rr.value)+len(s)+len(tt)
        self.ringcount=rings
        angles=np.arange(na)
        tri=[np.stack((np.zeros(na,dtype=int),1+angles,1+np.roll(angles,-1)),axis=1)]
        for i in range(rings-1):
            a=1+i*na+angles; b=a+na
            tri.extend((np.stack((a,b,np.roll(b,-1)),axis=1),
                        np.stack((a,np.roll(b,-1),np.roll(a,-1)),axis=1)))
        hull=np.vstack((stationary[-1,:,:2],xy))
        faces=Delaunay(hull).simplices
        start=1+(rings-1)*na
        tri.append((start+faces)[:,::-1])
        self.tri=np.concatenate(tri)
        self.active_start=1+len(rr.value)*na
        self.active_stop=self.active_start+len(s)*na

    def jets(self,q):
        return self.six+np.einsum('...ij,jk->...ik',self.basis,q.reshape(15,3))

    def state(self,q,beta):
        y=self.jets(q)
        i=int(round(beta*self.na/(2*np.pi)))
        roll=lambda z: np.roll(z,i,axis=1)
        rot=lambda z: rotate(roll(z),beta)
        p,n,k,e,f,g=forms(y)
        p0,n0,k0=self.core
        ps,ns,ks=self.static
        P=np.vstack((np.zeros((1,3)),rot(p0).reshape(-1,3),rot(p).reshape(-1,3),ps))
        N=np.vstack((np.array([[0.,0.,1.]]),rot(n0).reshape(-1,3),rot(n).reshape(-1,3),ns))
        K=np.r_[2.,roll(k0).ravel(),roll(k).ravel(),ks]
        F=roll(f/self.d[:,None]); E=roll(e); G=roll(g/self.d[:,None]**2)
        gram=np.stack((E,F,G),axis=-1)
        return P,N,K,gram

    def label(self,i):
        lo,hi=self.active_start,self.active_stop
        if lo<=i<hi:
            j,k=divmod(i-lo,self.na)
            return ['active',float(self.s[j]),float(self.phi[k])]
        return ['disk' if i<lo else 'stationary',int(i)]


def sphere_rows(P,N,tau):
    top=[]
    for i in range(0,len(P),128):
        v=P[None,:,:]-P[i:i+128,None,:]
        rr=np.einsum('bnk,bnk->bn',v,v)
        ii=np.arange(len(v))
        rr[ii,i+ii]=np.inf
        if np.any(rr==0):
            a,b=np.argwhere(rr==0)[0]
            raise ArithmeticError('distinct material vertices coincide: %d and %d'%(i+a,b))
        signed=2*tau*np.einsum('bnk,bk->bn',v,N[i:i+128])/rr
        flat=np.argpartition(abs(signed).ravel(),-4)[-4:]
        for z in flat:
            a,b=np.unravel_index(z,signed.shape)
            top.append((float(abs(signed[a,b])),int(i+a),int(b),float(np.sign(signed[a,b]))))
    return sorted(top,reverse=True)[:6]



def complementary_rows(P,N,tau):
    """R882 (2), normalized by the squared chord; both signs on the oriented mesh."""
    top=[]
    for i in range(0,len(P),96):
        delta=P[None,:,:]-P[i:i+96,None,:]
        chord2=np.einsum('bnk,bnk->bn',delta,delta)
        ii=np.arange(len(delta))
        chord2[ii,i+ii]=np.inf
        if np.any(chord2==0):
            a,b=np.argwhere(chord2==0)[0]
            raise ArithmeticError('coincident distinct complementary labels: %d and %d'%(i+a,b))
        dn=N[None,:,:]-N[i:i+96,None,:]
        norm2=np.einsum('bnk,bnk->bn',dn,dn)
        normal_sum=N[None,:,:]+N[i:i+96,None,:]
        projection=np.einsum('bnk,bnk->bn',delta,normal_sum)
        score=(tau*tau*norm2+2*tau*abs(projection))/chord2
        flat=np.argpartition(score.ravel(),-6)[-6:]
        for j in flat:
            a,b=np.unravel_index(j,score.shape)
            sign=1 if projection[a,b]>=0 else -1
            top.append((float(score[a,b]),int(i+a),int(b),sign))
    return sorted(top,reverse=True)[:6]


def interior_diameter(P,N,tau,D):
    # D is the full phase-zero mesh diameter. These are sampled smooth-center diagnostics.
    I=P-tau*N
    ball_ball=(-1.,0,0); ball_vertex=(-1.,0,0)
    for start in range(0,len(P),128):
        for other,two in ((I,True),(P,False)):
            d=I[start:start+128,None,:]-other[None,:,:]
            rr=np.einsum('bnk,bnk->bn',d,d)
            i,j=np.unravel_index(np.argmax(rr),rr.shape)
            ratio=(float(np.sqrt(rr[i,j]))+(2 if two else 1)*tau)/D
            candidate=(ratio,int(start+i),int(j))
            if two: ball_ball=max(ball_ball,candidate)
            else: ball_vertex=max(ball_vertex,candidate)
    return {'ball_ball':ball_ball,'ball_vertex':ball_vertex,
            'max_ratio':max(ball_ball[0],ball_vertex[0])}

def dist_triangle(p,faces):
    a,b,c=np.moveaxis(faces,1,0)
    ab=b-a; ac=c-a; v=p-a
    dot=lambda x,y: np.einsum('ij,ij->i',x,y)
    e,f,g=dot(ab,ab),dot(ab,ac),dot(ac,ac)
    dv,ev=dot(ab,v),dot(ac,v); det=e*g-f*f
    us=np.divide(g*dv-f*ev,det,out=np.zeros_like(e),where=det>0.)
    vs=np.divide(e*ev-f*dv,det,out=np.zeros_like(e),where=det>0.)
    n=np.cross(ab,ac); d=np.divide(dot(v,n)**2,dot(n,n),out=np.full_like(e,np.inf),where=det>0.)
    d=np.where((us>=0)&(vs>=0)&(us+vs<=1),d,np.inf)
    for x,y in ((a,b),(b,c),(c,a)):
        t=y-x; v=p-x; tt=dot(t,t)
        al=np.clip(np.divide(dot(v,t),tt,out=np.zeros_like(tt),where=tt>0.),0.,1.)
        v=v-al[:,None]*t; d=np.minimum(d,dot(v,v))
    ix=int(np.argmin(d))
    return float(np.sqrt(max(0.,d[ix]))),ix


def witnesses(source,target,tri):
    d=cKDTree(target).query(source)[0]
    ids=np.argsort(d)[-8:]
    cand=[]
    for j in ids:
        distance,face=dist_triangle(source[j],target[tri])
        cand.append((distance,int(j),face))
    return max(cand)


def check(grid,q):
    states=[grid.state(q,b) for b in PHASES]
    ref=states[0][0]
    dists=pdist(ref); D=float(np.max(dists))
    far=int(np.argmax(dists)); npt=len(ref)
    starts=np.cumsum(np.r_[0,np.arange(npt-1,0,-1)])
    first=int(np.searchsorted(starts,far,side='right')-1)
    dpair=[first,int(first+1+far-starts[first])]
    tau=.1*D
    interior=interior_diameter(ref,states[0][1],tau,D)
    sphere=[]; opposite=[]; curv=[]; metric=[]; macro=[]; geoms=[]
    for j,(P,N,K,g) in enumerate(states):
        s=sphere_rows(P,N,tau);sphere.append(s)
        opposite.append(complementary_rows(P,N,tau))
        curv.append((float(np.max(tau*K)),int(np.argmax(K))))
        e,f,z=np.moveaxis(g,-1,0)
        dev=np.abs((e+z)/2-1)+np.sqrt(((e-z)/2)**2+f*f)
        it=np.unravel_index(np.argmax(dev),dev.shape)
        metric.append((float(dev[it]),int(it[0]),int(it[1]),g[it].tolist()))
        if j:
            a,ai,af=witnesses(P,ref,grid.tri);b,bi,bf=witnesses(ref,P,grid.tri)
            macro.append((float(max(a,b)/D),j,[a/D,ai,af],[b/D,bi,bf]))
        r=np.linalg.norm(P[:grid.active_stop,:2],axis=1);zz=P[:grid.active_stop,2]
        geoms.append(float(max(np.max(r/1.53),np.max(zz/.31),np.max(-zz/1.30),
                               np.max(np.hypot(r+1.38,zz+1.75)/3.599))))
    return dict(diameter=D,diameter_pair=dpair,phase_zero_interior=interior,required_radius=tau,absolute_static_radius=.4,phases=list(PHASES),
                strain=max(row[0] for row in metric),gram=metric,
                curv=max(row[0] for row in curv),curvature=curv,
                ball=max(s[0][0] for s in sphere),contacts=sphere,
                absolute_radius_curvature=TAU*max(row[0] for row in curv)/tau,
                absolute_radius_ball=TAU*max(s[0][0] for s in sphere)/tau,
                fixed_holding_diameter_lower=2*RI,
                hold=max(a[0] for a in macro),macro=macro,diameter_envelope=max(geoms),
                complementary=max(s[0][0] for s in opposite),complementary_contacts=opposite,
                complementary_labels=[grid.label(i) for i in max(opposite,key=lambda ss:ss[0][0])[0][1:3]],
                finite_only=True,moving_vertices=grid.active_stop,total_vertices=len(ref),
                curvature_label=grid.label(curv[int(np.argmax([k[0] for k in curv]))][1]),
                ball_labels=[grid.label(i) for i in max(sphere,key=lambda ss:ss[0][0])[0][1:3]])
