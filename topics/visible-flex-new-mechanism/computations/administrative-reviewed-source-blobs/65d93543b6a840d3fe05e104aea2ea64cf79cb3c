"""Shoot two consecutive material directions in planes spanned by three measured Cartesian surfaces."""
import numpy as np
from r940c_restore_the_actual_two_wide_spatial_bodies_and_their_native_contact_labels import field
from r940c_two_independent_physical_differences_and_their_integrable_material_weights import value_near
from r940c_fit_two_integrable_material_hessians_to_the_gauss_equation_of_moving_spatial_planes import (
    normalized,scalar_basis,PAIRS)

SLOTS=np.array(((3,4),(4,5)))
E3=np.array([0.,0.,1.])


class SingularPatch(ValueError):
    pass


def unit_and_slopes(q,d):
    length=np.linalg.norm(q)
    if length<1.e-7:raise SingularPatch('zero plane direction')
    v=q/length
    return v,(d-np.outer(d@v,v))/length


class Frame:
    def __init__(self,y,V,ref):
        self.y=y;self.V=V;self.ref=ref
        self.g=ref[1:3]@ref[1:3].T
        self.C=np.linalg.cholesky(self.g);self.L=np.linalg.inv(self.C)
        self.Gamma=np.linalg.solve(self.g,ref[1:3]@ref[3:].T).T
        n=np.cross(*ref[1:3]);area=np.linalg.norm(n);self.area=area
        h=ref[3:]@(n/area)
        self.K=(h[0]*h[2]-h[1]**2)/area**2
        u,du=unit_and_slopes(V[0,:,0],V[1:3,:,0])
        z=np.cross(*V[0].T)
        dz=np.cross(V[1:3,:,0],V[0,:,1])+np.cross(V[0,:,0],V[1:3,:,1])
        self.e,self.de=unit_and_slopes(z,dz);e=self.e
        self.U=np.column_stack((u,np.cross(e,u)))
        self.dU=np.stack((du,np.cross(self.de,u)+np.cross(e,du)),axis=2)
        if np.linalg.cond(V[0])>2.e3:raise SingularPatch('dependent physical directions')
        self.pinv=np.linalg.pinv(V[0])
        self.dC=[]
        for i in range(2):
            dg=ref[SLOTS[i]]@ref[1:3].T;dg=dg+dg.T
            m=np.tril(self.L@dg@self.L.T);m[np.diag_indices(2)]*=.5
            self.dC.append(self.C@m)

    def seed(self,preferred,parity):
        a=self.L@self.y[1:3]@self.e
        D=self.L@np.einsum('icj,c->ij',self.V[1:3],self.e)
        w=value_near(a/.975,D/.975,np.asarray(preferred))
        best=None
        for angle in np.pi*np.arange(16)/8.:
            q=np.r_[w,angle];_,f,T=self.horizontal(q,parity)
            distance=np.linalg.norm(self.L@(T-self.y[1:3]))
            score=abs(f)/self.area+.06*distance
            if best is None or score<best[0]:best=score,q
        return best[1]

    def horizontal(self,q,parity):
        y,V=self.y,self.V;w=q[:2];c,s=np.cos(q[2]),np.sin(q[2])
        O=np.array(((c,-parity*s),(s,parity*c)))
        B=y[1:3]+V[1:3]@w
        W=self.L@B;a=W@self.e
        slack=1.-a@a
        if slack<1.e-5 or np.max(abs(w))>6.:raise SingularPatch('left compact transverse weight region')
        b=np.sqrt(slack);R=np.eye(2)-np.outer(a,a)/(1.+b)
        Z=np.outer(a,self.e)+R@O.T@self.U.T
        T=self.C@Z;N=np.cross(*T)/self.area
        dw=(T-B)@self.pinv.T
        RR=y[3:]+V[3:]@w
        for k,(i,j) in enumerate(PAIRS):
            RR[k]+=V[1+i]@dw[j]+V[1+j]@dw[i]
        h=((RR-self.Gamma@T)@self.e)/(parity*b)
        f=((h[0]*h[2]-h[1]**2)/self.area**2-self.K)*self.area/(parity*b)
        psi=np.cross(self.e,T);den=np.sum(psi**2)
        F=np.empty((2,3));F[:,:2]=dw
        nominal=self.Gamma@T+h[:,None]*N
        for i in range(2):
            dB=y[SLOTS[i]]+V[SLOTS[i]]@w+V[1:3]@dw[i]
            dW=self.L@(dB-self.dC[i]@W)
            da=dW@self.e+W@self.de[i]
            db=-a@da/b
            dR=-(np.outer(da,a)+np.outer(a,da))/(1.+b)+np.outer(a,a)*db/(1.+b)**2
            dZ=np.outer(da,self.e)+np.outer(a,self.de[i])+dR@O.T@self.U.T+R@O.T@self.dU[i].T
            dT=self.dC[i]@Z+self.C@dZ
            F[i,2]=np.sum(psi*(nominal[SLOTS[i]-3]-dT))/den
        return F,float(f),T


def locations(sites,family,c,one,two,D):
    pool=[]
    for t,tags,X,S,ref,pairs,oldpairs in sites.frames:
        if min(t,2*np.pi-t)<.04:continue
        idx=[i for i,k in enumerate(tags) if (k[0]=='tube' and .11<k[1]<6.39) or
             (k[0] in ('upper','lower','upper-disk','lower-flat') and .12<k[1]<.88)]
        if not idx:continue
        idx=np.asarray(idx)
        y,J=family.apply(X[idx],S[idx],t,c,True)
        g=ref[idx,1:3]@ref[idx,1:3].swapaxes(1,2)
        T=np.linalg.solve(np.linalg.cholesky(g),y[:,1:3]);err=np.amax(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1.),axis=1)
        v=(J@one)[:,0];w=(J@two)[:,0]
        den=np.linalg.norm(v,axis=1)*np.linalg.norm(w,axis=1)
        angle=np.linalg.norm(np.cross(v,w),axis=1)/np.maximum(den,1.e-18)
        pick=np.flatnonzero((angle>.025)&(den>1.e-8*D*D))
        for j in pick[np.argsort(-err[pick])[:5]]:
            pool.append((float(err[j]),float(t),tags[idx[j]]))
    chosen=[]
    for p in sorted(pool,key=lambda z:-z[0]):
        _,t,(k,r,a)=p
        if any(abs(t-u[1])<.14 and k==u[2][0] and abs(r-u[2][1])<.16 and
               abs(np.angle(np.exp(1j*(a-u[2][2]))))<.25 for u in chosen):continue
        chosen.append(p)
        if len(chosen)>=4:break
    return chosen


def whole_patch(original,family,c,first,other,one,two,t,tag):
    name,r,p=tag
    dx=.029 if name=='tube' else .009
    dy=.026
    tags=[(name,r+(i-3)*dx,p+(j-3)*dy) for i in range(7) for j in range(7)]
    raw,sphere,ref=field(original,t,tags)
    y,J=family.apply(raw,sphere,t,c,True)
    v1=J@one;v2=J@two;d=np.stack((v1,v2),axis=-1)
    frames=[[Frame(y[7*i+j],d[7*i+j],ref[7*i+j]) for j in range(7)] for i in range(7)]
    block=J[:,:,:,30*other:30*(other+1)]-J[:,:,:,30*first:30*(first+1)]
    return frames,[scalar_basis(a,b) for a,b in zip(v1,block,strict=True)],dx,dy


def shoot(frames,dx,dy,parity,order):
    ax,ay=order
    def node(i,j):return frames[i][j] if ax==0 else frames[j][i]
    delta=(dx,dy)
    def step(q,i,j,axis):
        f=node(i,j).horizontal(q,parity)[0][axis]
        mid=node(i+int(axis==ax),j+int(axis==ay)).horizontal(q+delta[axis]*f,parity)[0][axis]
        return q+2.*delta[axis]*mid
    bottom=node(0,0).seed((.38,.24),parity)
    qq=np.empty((4,4,3))
    for i in range(4):
        if i:bottom=step(bottom,2*(i-1),0,ax)
        qq[i,0]=bottom
        for j in range(1,4):qq[i,j]=step(qq[i,j-1],2*i,2*(j-1),ay)
    return qq if ax==0 else qq.swapaxes(0,1)


def shots(original,sites,family,c,first,D):
    other=1-first;one=family.inherited(other)-family.inherited(first)
    variants=[j for j,(i,op) in enumerate(family.variants) if i==first]
    if not variants:return [],[]
    j=variants[-1];k=len(family.sources)+j;two=np.zeros_like(c)
    two[:family.cut].reshape(family.count,30)[k,:10]=1.
    systems={s:[.00012*np.eye(30),np.zeros((30,2)),[]] for s in (-1,1)}
    failures=[]
    for _,t,tag in locations(sites,family,c,one,two,D):
        try:frames,basis,dx,dy=whole_patch(original,family,c,first,other,one,two,t,tag)
        except (SingularPatch,np.linalg.LinAlgError) as exc:
            failures.append(dict(tag=tag,time=t,error=str(exc)));continue
        for sign,(M,B,obs) in systems.items():
            try:
                q=shoot(frames,dx,dy,sign,(0,1));rev=shoot(frames,dx,dy,sign,(1,0))
                loop=float(np.max(abs(q[:,:,:2]-rev[:,:,:2])))
                d0,d1=np.gradient(q[:,:,:2],2*dx,2*dy,axis=(0,1),edge_order=2)
                d00,d01=np.gradient(d0,2*dx,2*dy,axis=(0,1),edge_order=2)
                d10,d11=np.gradient(d1,2*dx,2*dy,axis=(0,1),edge_order=2)
                local=[];F=[]
                for i in range(4):
                    for l in range(4):
                        fr=frames[2*i][2*l];ix=14*i+2*l
                        ff,err,_=fr.horizontal(q[i,l],sign);F.append(abs(err)/fr.area)
                        tar=np.stack((q[i,l,:2],d0[i,l],d1[i,l],d00[i,l],.5*(d01[i,l]+d10[i,l]),d11[i,l]))
                        A=normalized(basis[ix],fr.L,fr.Gamma)
                        target=normalized(tar,fr.L,fr.Gamma)
                        scale=np.array((1.,.11*D,.11*D,.013*D*D,.013*D*D,.013*D*D))
                        scale/=np.maximum(1.,scale*np.linalg.norm(target,axis=1)/3.)
                        local.append((A*scale[:,None],target*scale[:,None]))
                wt=1./(1.+min(15.,D*D*np.mean(F))+2.*min(loop,5.))
                for A,z in local:M+=wt*A.T@A;B+=wt*A.T@z
                obs.append(dict(native_center=tag,phase=t,reverse_sweep_weight_difference=loop,
                    signed_Gauss_forcing_magnitude_range=[min(F),max(F)],native_half_steps=[dx,dy]))
            except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
                failures.append(dict(tag=tag,time=t,parity=sign,error=str(exc)))
    choices=[];out=[]
    for sign,(M,B,obs) in systems.items():
        if not obs:continue
        co=np.linalg.solve(M,B);co/=max(1.,np.max(abs(co))/2.)
        update=c*0.;p=update[:family.cut].reshape(family.count,30)
        p[other]+=co[:,0];p[first]-=co[:,0];p[k]+=co[:,1]
        name='true_position_four_by_four_sweep_'+str(sign)
        choices.append((name,update));out.append(dict(name=name,patches=obs,assigned_coefficients=co))
    return choices,dict(proposals=out,unresolved=failures,
                        continuous_sweep_bounds_certified=False,quadratic_weights_from_actual_discrete_positions=True)
