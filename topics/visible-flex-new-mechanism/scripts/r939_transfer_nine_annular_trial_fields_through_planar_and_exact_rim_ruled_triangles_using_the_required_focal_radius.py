"""Use retained true Gauss points as inscribed vertices. The real hard boundary arcs are sampled separately."""
import numpy as np
from r939_compare_every_continuous_pair_of_rim_phases_by_weighted_ordered_fourier_eigenvalues_and_explicit_polygon_collar_errors import coefficients,strip,smooth_error
TAU=2*np.pi

def lin(u,V):
    n=len(V);t=u*n/TAU;i=np.floor(t).astype(int);f=t-i
    return (1-f[:,None])*V[i%n]+f[:,None]*V[(i+1)%n]

def rows(raw,F):
    P=np.asarray(F['primal']);J=np.asarray(F['stream']);flux=np.asarray(F['flux']);na=len(raw['hard_trace'])//2;nr=len(raw['radial_grid'])-1
    p=np.r_[P[:na],P[-na:]];T,N,err=coefficients(p)
    vals=np.concatenate((P@T,J@T),axis=1);c=flux@T
    tri=raw['triangle'];Y=np.einsum('qk,nkm->nqm',raw['barycentric'],vals[tri]).reshape(-1,18)
    ledge=np.stack([np.linalg.norm(np.cross(F['T'][0,0],F['T'][0,1]))])
    sense=np.sign(np.dot(np.cross(F['T'][0,0],F['T'][0,1]),F['N'][0]))
    result=[]
    for i in range(nr):
        for block,target in [(1,1/6),(0,5/6)]:
            tr=(block*nr+i)*na+np.arange(na);h=np.diff(raw['radial_grid'])[i]
            xx=(np.asarray(raw['x'])[tr[0]*3:tr[0]*3+3]-raw['radial_grid'][i])/h
            which=np.flatnonzero(abs(xx-target)<1e-8)
            if len(which)!=2:raise ValueError(('The retained barycentric radial arrangement is different',xx,target))
            ix=(3*tr[:,None]+which).ravel();a=raw['u'][ix]%TAU;order=np.argsort(a);ix=ix[order];a=a[order]
            if np.max(abs((np.roll(a,-1)-a)%TAU-TAU/(2*na)))>2.e-10:raise ValueError('Nonuniform Gauss row')
            result.append(dict(X=F['X'][ix],N=F['N'][ix],Y=Y[ix],angle=a))
    return result,vals[:na],vals[-na:],c,sense,dict(native_polygon=N,canonical_error=err)

def add(sum_,metric,field,cost):
    # The two local difference rows use edge fractions, so the reference triangle has area one half.
    sum_+=np.einsum('n,nim,nij,njl->ml',cost,field,metric,field,optimize=True)

class Transfer:
    def __init__(self,r,sense):
        self.r=r;self.sense=sense;self.gram=np.zeros((18,18));self.upper=self.gram.copy()
        self.max_k=0.;self.bad=0;self.negative=0;self.mincos=1.;self.max_edge=0.;self.cells=0;self.hist=np.zeros(9,int)
    def apply(self,C,V,nodes,eta,short,weight,orientation):
        g=C@C.transpose(0,2,1);det=np.linalg.det(g);sqrt=np.sqrt(det)
        if np.min(det)<=0:raise ArithmeticError('A comparison element has a singular physical Jacobian')
        plane=orientation*self.sense*np.cross(C[:,0],C[:,1])/sqrt[:,None]
        dot=np.min(np.sum(plane[:,None,:]*nodes,axis=2),axis=1);bound=np.arccos(np.clip(dot,-1.,1.))+2*np.arcsin(np.minimum(1.,(short+eta)/(2*self.r)))
        self.negative+=int(np.sum(dot<=0));self.cells+=len(C);self.mincos=min(self.mincos,float(dot.min()))
        K=np.full(len(C),np.inf);safe=(bound<np.pi/2)&(eta<self.r)
        K[safe]=(self.r+eta[safe])/(self.r-eta[safe])/np.cos(bound[safe]);self.bad+=int(np.sum(~safe))
        self.max_k=max(self.max_k,float(K.max()));self.hist+=np.histogram(K,bins=np.r_[1,1.001,1.005,1.01,1.02,1.04,1.1,1.4,2.,np.inf])[0]
        A=np.linalg.inv(g)*sqrt[:,None,None];wt=np.broadcast_to(weight,(len(C),))
        add(self.gram,A,V,wt)
        if np.all(safe):add(self.upper,A,V,wt*K)
    def triangle(self,X,N,V,a,flux):
        c=np.stack((X[:,1]-X[:,0],X[:,2]-X[:,0]),axis=1);v=V[:,1:]-V[:,:1]
        u=(a[:,1:]-a[:,:1]+np.pi)%TAU-np.pi;v[:,:,9:]+=u[:,:,None]*flux
        H=np.maximum.reduce([np.linalg.norm(c[:,0],axis=1),np.linalg.norm(c[:,1],axis=1),np.linalg.norm(c[:,1]-c[:,0],axis=1)])
        self.max_edge=max(self.max_edge,float(H.max()));v0=H**2/3
        eta=np.where(H<self.r,v0/(self.r+np.sqrt(np.maximum(0.,self.r**2-v0))),np.inf)
        self.apply(c,v,N,eta,H/np.sqrt(3),.5,1.)
    def ruled(self,V,Nv,Yv,av,edge,j,flux,sign,wt):
        X,N,du,Y,Yt,a,au=edge
        c=np.stack((X-V,du),axis=1);d=np.stack((Y-Yv,Yt),axis=1);d[:,0,9:]+=((a-av+np.pi)%TAU-np.pi)[:,None]*flux
        d[:,1,9:]+=au*flux
        H=np.linalg.norm(c[:,0],axis=1);v0=.25*H**2;self.max_edge=max(self.max_edge,float(H.max()))
        eta=np.where(H<self.r,v0/(self.r+np.sqrt(np.maximum(0.,self.r**2-v0))),np.inf)
        self.apply(c,d,np.stack((Nv,N),axis=1),eta,H/2,.5*wt,sign)
    def report(self):
        return dict(total_face_evaluations=self.cells,nonpositive_raw_tangent_cosines=self.negative,failed_distortion_enclosures=self.bad,minimum_face_vertex_cosine=self.mincos,maximum_edge=self.max_edge,maximum_conditional_distortion=self.max_k if np.isfinite(self.max_k) else None,distortion_histogram=self.hist.tolist())

def run(raw,F,exact,r,order):
    grid,bottom,top,c,sense,meta=rows(raw,F);memo=[];arcs=[];m=len(grid[0]['angle']);step=TAU/m
    for k,(point,Y,near) in enumerate([(0.,bottom,grid[0]),(1.,top,grid[-1])]):
        u=near['angle'];v=exact(np.full(m,point),u)
        error=np.array([np.mean(np.sum((near['X']-np.roll(v['X'],j,axis=0))**2,axis=1)) for j in range(m)]);shift=int(np.argmin(error))
        # The true rim reference is an arbitrary uniform-arclength circle phase.
        Y0=lin(u,Y);boundary=dict(X=np.roll(v['X'],shift,axis=0),N=np.roll(v['N'],shift,axis=0),Y=Y0,angle=u)
        memo.append(dict(phase_index=shift,mean_near_distance_squared=float(error[shift]),rim_speed_min=float(np.linalg.norm(v['T'][:,1],axis=1).min()),rim_speed_max=float(np.linalg.norm(v['T'][:,1],axis=1).max())))
        arcs.append((k,point,u,shift,Y0))
        if k==0:grid.insert(0,boundary)
        else:grid.append(boundary)
    form=Transfer(r,sense);lo=np.arange(m);hi=(lo+1)%m
    def tri(a,i,b,j,d,k):
        form.triangle(*[np.stack((a[key][i],b[key][j],d[key][k]),axis=1) for key in ('X','N','Y','angle')],c)
    for i,(a,b) in enumerate(zip(grid[:-1],grid[1:])):
        if i+1!=len(grid)-1:tri(a,lo,b,lo,b,hi)
        if i!=0:tri(a,lo,b,hi,a,hi)
    gx,gw=np.polynomial.legendre.leggauss(order)
    for k,point,u,shift,Y in arcs:
        near=grid[1] if k==0 else grid[-2];ids=hi if k==0 else lo
        for v,w in zip((1+gx)/2,gw/2):
            ang=u+v*step;Fq=exact(np.full(m,point),(ang-shift*step)%TAU)
            edge=(Fq['X'],Fq['N'],Fq['T'][:,1]*step,(1-v)*Y+v*Y[hi],Y[hi]-Y,ang,step)
            form.ruled(near['X'][ids],near['N'][ids],near['Y'][ids],near['angle'][ids],edge,ids,c,-1. if k==0 else 1.,w)
    def bounds(total):
        U=total[:9,:9];C=total[9:,9:];J=np.vstack((grid[0]['Y'][:,9:],grid[-1]['Y'][:,9:]));P=np.vstack((grid[0]['Y'][:,:9],grid[-1]['Y'][:,:9]))
        B=np.zeros((9,9))
        for sg,psi,p0 in ((-1.,J[:m],P[:m]),(1.,J[m:],P[m:])):
            normal=sg*((np.roll(psi,-1,axis=0)-psi)/step+c)
            B+=((p0+np.roll(p0,-1,axis=0))/2).T@normal*step
        return dict(upper=U,lower=B+B.T-C,stream=J,flux=c,core_flux_energy=C),P
    ordinary,P=bounds(form.gram);direct=strip(P,np.eye(9),ordinary,.002)[:2]
    certified=None
    if form.bad==0:
        cost,P=bounds(form.upper);certified=strip(P,np.eye(9),cost,.002)[:2]
    return direct,certified,dict(**form.report(),**meta,hard_rims=memo)
