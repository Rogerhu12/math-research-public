"""A welded two-pole shell, the reference tensor, and finite ordered ball inequalities in both signs."""
import numpy as np
from scipy.interpolate import BSpline
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import (
    field,poles,layout,EXT,R,MARKS,ORD,MUMIN)
from scipy.spatial.distance import cdist

def norm(z):return np.linalg.norm(z,axis=-1)
def dot(a,b):return np.einsum('...i,...i->...',a,b)

def lift_nodes(nr,na):
    k0,k1,k2,k3,end=layout()
    cuts=(0.,EXT,k0,k1,k2,k3,end);counts=[nr,2*nr,nr,nr,nr,2*nr]
    ss=np.unique(np.r_[np.concatenate([np.linspace(a,b,n+1) for a,b,n in zip(cuts[:-1],cuts[1:],counts)]),
                         end-1.,*[end-np.hypot(x,y)+u*r for x,y,r,_,_ in MARKS for u in (-.5,0,.5)]])
    ang=np.unique(np.r_[np.arange(na)*2*np.pi/na,
             *[(np.arctan2(y,x)+u*r/np.hypot(x,y))%(2*np.pi) for x,y,r,_,_ in MARKS for u in (-.5,0,.5)]])
    return ss[(ss>0)&(ss<end)],ang

def basis(s,p):
    edge=layout()[3];inside=(s>EXT)&(s<edge)
    a,b,c,_,_=layout();w=edge-EXT
    breaks=np.unique([EXT,EXT+.13,EXT+.29,a,a+.32*(b-a),a+.76*(b-a),b,
                      b+.36*(c-b),b+.75*(c-b),c,c+.28*(edge-c),c+.70*(edge-c),edge])
    knots=np.r_[np.repeat(EXT,5),breaks,np.repeat(edge,5)]
    spl=BSpline(knots,np.eye(len(knots)-6),5)
    rad=[spl(np.clip(s,EXT,edge),nu=k)[:,3:-3]*inside[:,None] for k in range(3)]
    angle=[]
    for k in range(3):
        modes=[np.ones(len(p)) if k==0 else np.zeros(len(p))]
        for j in (1,2,3,4):modes.extend([j**k*np.cos(j*p+k*np.pi/2),j**k*np.sin(j*p+k*np.pi/2)])
        angle.append(np.array(modes).T)
    return np.stack([np.einsum('ia,jb->ijab',rad[i],angle[j]).reshape(len(s)*len(p),-1) for i,j in ORD],axis=1)

def triangle_distance(w,tri):
    a,b,c=np.moveaxis(tri,1,0);ab=b-a;ac=c-a;v=w-a
    aa,bb,cc=dot(ab,ab),dot(ab,ac),dot(ac,ac);den=aa*cc-bb*bb
    ok=den>1.e-28;div=np.where(ok,den,1.)
    u=(dot(v,ab)*cc-dot(v,ac)*bb)/div;v2=(dot(v,ac)*aa-dot(v,ab)*bb)/div
    d=np.where(ok&(u>=0)&(v2>=0)&(u+v2<=1),norm(w-(a+u[:,None]*ab+v2[:,None]*ac)),np.inf)
    for l,r in ((a,b),(b,c),(c,a)):
        h=r-l;t=np.clip(dot(w-l,h)/np.maximum(dot(h,h),1.e-300),0,1)
        d=np.minimum(d,norm(w-l-t[:,None]*h))
    j=int(np.argmin(d));return float(d[j]),j

def ball_table(P,N,tau,number):
    positives=[];zero=[];D2=0.;pair=(0,0)
    for low in range(0,len(P),96):
        ids=np.arange(low,min(low+96,len(P)));d=P[None,:,:]-P[ids,None,:]
        rr=np.einsum('ijk,ijk->ij',d,d);pos=np.unravel_index(np.argmax(rr),rr.shape)
        if rr[pos]>D2:D2=float(rr[pos]);pair=(int(ids[pos[0]]),int(pos[1]))
        rr[np.arange(len(ids)),ids]=np.inf
        for ii,j in np.argwhere(rr==0)[:3]:zero.append((int(ids[ii]),int(j)))
        proj=np.einsum('ijk,ik->ij',d,N[ids]);sg=np.where(proj>=0,1.,-1.)
        score=2*tau*abs(proj)/np.where(rr>0,rr,np.inf)
        count=min(number,score.size);ind=np.argpartition(score.ravel(),-count)[-count:]
        ii,jj=np.unravel_index(ind,score.shape)
        positives.extend((float(score[i,j]),int(ids[i]),int(j),int(sg[i,j])) for i,j in zip(ii,jj))
    return sorted(positives,reverse=True)[:number],float(np.sqrt(D2)),pair,zero

class Mesh:
    def __init__(self,nr,na):
        self.s,self.p=lift_nodes(nr,na);self.ns=len(self.s);self.na=len(self.p)
        self.b=basis(self.s,self.p);self.nvar=self.b.shape[-1]
        a=np.arange(self.na);top=self.ns*self.na;bottom=top+1
        pieces=[np.stack((np.full(self.na,top),a,np.roll(a,-1)),axis=1)]
        for i in range(self.ns-1):
            l=i*self.na+a;b=l+self.na
            pieces.extend((np.stack((l,b,np.roll(b,-1)),axis=1),np.stack((l,np.roll(b,-1),np.roll(l,-1)),axis=1)))
        l=(self.ns-1)*self.na+a;pieces.append(np.stack((l,np.full(self.na,bottom),np.roll(l,-1)),axis=1))
        self.tri=np.vstack(pieces);self.raw={};self.poles={};self.cached={}
        self.witness=int(np.argmin(abs(self.s-(layout()[4]-1))))*self.na+int(np.argmin(abs(self.p)))
        self.fixed=self.reference(0.)
        self.gram0=np.einsum('nik,njk->nij',self.fixed[:,1:3],self.fixed[:,1:3])
        self.white=np.linalg.inv(np.linalg.cholesky(self.gram0))
        pos=np.vstack((self.fixed[:,0],self.poles[0.][0]));self.initial_tri=pos[self.tri]
        self.initial_D=float(np.sqrt(np.max(cdist(pos,pos,'sqeuclidean'))))
    def reference(self,t):
        if t not in self.raw:
            self.raw[t]=field(self.s,self.p,t).reshape(-1,6,3);self.poles[t]=poles(t)
        return self.raw[t]
    def label(self,k):
        if k>=self.ns*self.na:return ['pole',int(k-self.ns*self.na)]
        i,j=divmod(int(k),self.na);return [float(self.s[i]),float(self.p[j])]
    def sample(self,q,t,tau=.28):
        key=(np.ascontiguousarray(q,dtype=float).tobytes(),tau)
        if t in self.cached and self.cached[t][0]==key:return self.cached[t][1]
        base=self.reference(t);coef=t*q[0]+4*t*(1-t)*q[1];Y=base+self.b@coef
        T,V,A,M,C=np.moveaxis(Y[:,1:],1,0)
        cross=np.cross(T,V);area=norm(cross)
        if not np.isfinite(area).all() or np.min(area)<=0:raise ValueError('actual parameterization has zero area')
        n=cross/area[:,None]
        G=np.einsum('nik,njk->nij',Y[:,1:3],Y[:,1:3])
        info=self.white@G@self.white.transpose(0,2,1);lam,directions=np.linalg.eigh(info)
        inv=np.linalg.inv(np.linalg.cholesky(G));S=np.stack([dot(A,n),dot(M,n),dot(M,n),dot(C,n)],axis=1).reshape(-1,2,2)
        curvature,frame=np.linalg.eigh(inv@S@inv.transpose(0,2,1))
        aux=inv.transpose(0,2,1)@frame;ev=self.white.transpose(0,2,1)@directions
        pos=np.vstack((Y[:,0],self.poles[t][0]));norms=np.vstack((n,self.poles[t][1]))
        balls,D,diam,zero=ball_table(pos,norms,tau,30)
        macro,face=triangle_distance(pos[self.witness],self.initial_tri)
        comp=G-self.gram0;den=np.sqrt(self.gram0[:,[0,1],[0,1]])
        rel=comp/(den[:,:,None]*den[:,None,:]);ri,rj=np.unravel_index(np.argmax(abs(rel).reshape(len(rel),4)),(len(rel),4))
        ki,kj=np.unravel_index(np.argmax(abs(curvature)),curvature.shape);si=int(np.argmin(lam[:,0]))
        metric=float(np.max(abs(lam-1)));bend=float(np.max(abs(curvature))*tau);ball=balls[0][0]
        hard=((self.s<=EXT)|(self.s>=layout()[3]));hard=np.repeat(hard,self.na)
        merit=(np.sqrt(np.mean((lam-1)**2))+1.7*np.log1p(metric)+np.log(max(1.,bend))+
               1.45*np.log(max(1.,ball))+2.*max(0.,.6-np.sqrt(max(0.,lam[si,0])))+8.*len(zero))
        result=dict(t=float(t),D=D,D0=self.initial_D,tau=tau,diameter_pair=[self.label(k) for k in diam],
             macro_distance_to_whole_initial_PL=macro,macro_ratio=macro/self.initial_D,closest_face=face,
             max_gram_operator=metric,max_normalized_component=float(abs(rel).max()),
             component_label=[self.label(ri),int(rj//2),int(rj%2)],hard_metric_operator=float(np.max(abs(lam[hard]-1))),
             curvature_ratio=bend,curvature_at=[self.label(ki),float(curvature[ki,kj]),lam[ki].tolist()],
             ordered_ball_ratio=ball,ordered_ball_at=[self.label(balls[0][1]),self.label(balls[0][2]),balls[0][3]],
             minimum_metric=[self.label(si),float(lam[si,0]),float(lam[si,1])],
             distinct_coincidences=[[self.label(i),self.label(j)] for i,j in zero],merit=float(merit))
        packet=result,(Y,n,G,ev,lam,aux,curvature,balls,pos,norms)
        self.cached[t]=(key,packet)
        return packet
