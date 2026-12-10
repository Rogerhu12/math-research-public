"""Use material-direction-normalized chord and normal-surplus integrals for finite common rotated world fields."""
import numpy as np
from scipy.spatial import cKDTree
from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import pointset,dots
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import spatial
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import raw,HALF,TAU

class StableRolling:
    def __init__(self,world,n,order=6):
        self.world=world;self.n=n;self.order=order;self.cache={}
        # The shared fields and their first two derivatives vanish on the true cylindrical waist.
        u=np.linspace(0,TAU,12,endpoint=False);y=np.zeros_like(u)
        w=world.S.patch(y,u).sites.w
        X=raw(w,world.evaluate(0.,y,u))
        self.axial=float(X[0,1,2])
        if self.axial<=0 or abs(X[:,1]-[0.,0.,self.axial]).max()>1e-11:raise ArithmeticError('common axial collar coordinate')
    def differential(self,t,l,u,v,w):
        first=np.zeros((len(u),2*self.n+3));second=first.copy()
        for side in (-1,0,1):
            ix=np.flatnonzero(abs(l)<=HALF if side==0 else side*l>HALF)
            if not len(ix):continue
            y=(side*l[ix]-HALF)/self.axial if side else np.zeros(len(ix))
            P=self.world.S.patch(y,u[ix]);base=self.world.evaluate(t,y,u[ix])
            F=raw(P.sites.w,base)
            phi=raw(P.sites.w,spatial(P.sites,self.world.S,5)[0][:,:,:self.n])
            a=v[ix,None];b=w[ix,None]
            if side==0:
                first[ix,:3]=b*F[:,2];first[ix,2]=a[:,0]
                second[ix,:3]=b**2*F[:,5];second[ix,2]=0.
            else:
                a=side*a/self.axial;reflection=np.array([1.,1.,float(side)])
                first[ix,:3]=(a*F[:,1]+b*F[:,2])*reflection
                second[ix,:3]=(a*a*F[:,3]+2*a*b*F[:,4]+b*b*F[:,5])*reflection
                q1=a*phi[:,1]+b*phi[:,2];q2=a*a*phi[:,3]+2*a*b*phi[:,4]+b*b*phi[:,5]
                first[ix,3:3+self.n]=q1;first[ix,3+self.n:]=side*q1
                second[ix,3:3+self.n]=q2;second[ix,3+self.n:]=side*q2
        return first,second
    def build(self,t,p,q):
        delta=q-p;delta[:,1]=np.where(delta[:,1]>np.pi,delta[:,1]-TAU,np.where(delta[:,1]<-np.pi,delta[:,1]+TAU,delta[:,1]))
        norm=np.max(abs(delta),axis=1);v=delta/norm[:,None]
        split=[np.zeros(len(p)),np.ones(len(p))]
        for h in (-HALF,HALF):split.append(np.clip(np.divide(h-p[:,0],delta[:,0],out=np.zeros(len(p)),where=delta[:,0]!=0),0,1))
        cuts=np.sort(np.stack(split,axis=1),axis=1)
        D=np.zeros((len(p),2*self.n+3));H=D.copy();g,w=np.polynomial.legendre.leggauss(self.order)
        for lo,hi in zip(cuts[:,:-1].T,cuts[:,1:].T):
            active=np.flatnonzero(hi>lo);step=max(1,100//self.order)
            for i in range(0,len(active),step):
                ix=active[i:i+step];a=((hi[ix]+lo[ix])[:,None]+(hi[ix]-lo[ix])[:,None]*g)/2
                weight=(hi[ix]-lo[ix])[:,None]*w/2
                d,h=self.differential(t,(p[ix,0,None]+a*delta[ix,0,None]).ravel(),
                    (p[ix,1,None]+a*delta[ix,1,None]).ravel(),np.repeat(v[ix,0],self.order),np.repeat(v[ix,1],self.order))
                D[ix]+=np.einsum('ij,ijk->ik',weight,d.reshape(len(ix),self.order,-1))
                H[ix]+=np.einsum('ij,ijk->ik',weight*(1-a),h.reshape(len(ix),self.order,-1))
        return D,H
    def apply(self,t,p,q,c,N,sign,r):
        # Fold south into the northern copy; the true displacement and normal both reflect.
        # A short chord crossing the center of the cylinder sees exactly zero correction.
        p=p.copy();q=q.copy();N=N.copy();fold=(p[:,0]<=0)&(q[:,0]<=0)
        p[fold,0]*=-1;q[fold,0]*=-1;N[fold,2]*=-1
        labels=np.column_stack((p,q))
        unique,back=np.unique(labels,axis=0,return_inverse=True)
        keys=[(t,*v) for v in unique]
        need=np.array([i for i,k in enumerate(keys) if k not in self.cache],dtype=int)
        if len(need):
            D,H=self.build(t,unique[need,:2],unique[need,2:])
            for i,d,h in zip(need,D,H):self.cache[keys[i]]=(d,h)
        D,H=(np.stack([self.cache[k][i] for k in keys]) for i in (0,1))
        def response(z):
            return z[:,:3]+np.column_stack((z[:,3:3+self.n]@c[:,:2],z[:,3+self.n:]@c[:,2]))
        d=response(D)[back];h=response(H)[back]
        return 2*r*sign*dots(N,h)/dots(d,d)
    def price(self,t,X,y,u,c,r):
        v,N,Q=pointset(X,y,u,self.axial);tree=cKDTree(v);best=0.;rawbest=0.;count=0
        for s in (-1,1):
            _,ids=tree.query(v+s*r*N,k=10);dd=v[ids]-v[:,None];sq=dots(dd,dd)
            rawratio=2*r*s*np.einsum('nki,ni->nk',dd,N)/np.maximum(sq,1e-24)
            far=sq>(7e-5)**2;best=max(best,float(np.max(rawratio,where=far,initial=0)));rawbest=max(rawbest,float(rawratio.max()))
            a,b=np.nonzero(~far);j=ids[a,b]
            same=(Q[a,0]==Q[j,0])&((Q[a,1]-Q[j,1])%TAU==0)
            a=a[~same];j=j[~same]
            if len(a):best=max(best,float(self.apply(float(t),Q[a],Q[j],c,N[a],s,r).max()));count+=len(a)
        opp=float(cKDTree(v-r*N).query(v+r*N,k=1)[0].min()/(2*r))
        return [best,opp],rawbest,count
