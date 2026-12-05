"""Move localized physical principal bends and release the two azimuthal parities of both material coordinates."""
import numpy as np
import r939_resume_the_five_saved_bearing_worlds_and_validate_the_general_metric_direction_on_frozen_and_separated_principal_rays as joint

G=joint.G
moving=joint.moving


def reflected_patches(W,x,sites,hard_width):
    """Form C2 spatial functions on the registered surface from one common Cartesian two-jet."""
    if not sites:return np.zeros((6,len(x),0))
    centres=np.stack([v[0] for v in sites]);axes=np.stack([v[1] for v in sites])
    radius=np.array([v[2] for v in sites])[:,None]
    order=np.array([v[3] for v in sites])[:,None]
    flips=np.array([[1.,1.,1.],[-1.,1.,1.],[1.,-1.,1.],[-1.,-1.,1.]])
    q=G.Jet(x,1.,0.);a,b=hard_width
    active=G.smooth(G.clipjet((q-a)/(b-a),0.,1.))*G.smooth(G.clipjet((1-q-a)/(b-a),0.,1.))
    delta=[(G.Jet.array(W[:,:,k,None,None])-centres[:,k,None]*flips[None,:,k])/radius for k in range(3)]
    along=sum(d*axes[:,k,None]*flips[None,:,k] for k,d in enumerate(delta))
    interior=1-sum(v*v for v in delta);s=np.maximum(interior.a[0],0.)
    cutoff=interior.chain(s**4,4*s**3,12*s*s)
    radial=G.Jet.array(np.where(order==2,along.power(2).a/(.2*.8**4),
                       np.where(order==1,along.a/((1/3)*(8/9)**4),along.power(0).a)))
    angular=(radial*cutoff).a.mean(axis=-1)
    return moving.product(active.a[:,:,None],angular)


def polar_basis(raw,x,u,frequencies):
    modes=np.asarray(frequencies);theta=u[:,None]*modes
    v=np.column_stack((np.ones(len(u)),np.cos(theta),np.sin(theta)))
    d=np.column_stack((np.zeros(len(u)),-modes*np.sin(theta),modes*np.cos(theta)))
    dd=np.column_stack((np.zeros(len(u)),-modes**2*np.cos(theta),-modes**2*np.sin(theta)))
    c=[np.nan_to_num(raw(x,k),nan=0.) for k in (0,1,2)]
    return np.stack([(c[i][:,:,None]*y[:,None,:]).reshape(len(x),-1)
                     for i,y in ((0,v),(1,v),(0,d),(2,v),(1,d),(0,dd))])


class Released(moving.Family):
    def __init__(self,previous,old,sites,settings):
        super().__init__(previous.leg,previous.clock,previous.options,previous.tau,settings)
        self.previous=previous;self.old=old.copy();self.ref=previous.ref;self.sites=sites
        self.frequencies=np.array(settings['released_nonzero_modes'])
        self.material_width=1+2*len(self.frequencies)
        self.sections=[];pos=0
        for size in [len(sites)]*3+[self.nrad*self.material_width]*2:
            self.sections.append(slice(pos,pos+size));pos+=size
        self.size=pos
        # All spatial and material additions initially vanish; the previous physical and label maps remain exact.
        self.layers=[]

    def basis(self,x,u,which):return polar_basis(self.raw,x,u,self.frequencies)

    def bounds(self,c):
        rows=[sum(abs(c[sl])) for sl in self.sections[:3]]
        q,a=[np.pad(c[sl].reshape(self.nrad,self.material_width),((3,3),(0,0))) for sl in self.sections[3:]]
        nt=len(q);i=np.arange(nt-1);den=self.knots[i+6]-self.knots[i+1]
        derivative=np.divide(5*np.diff(q,axis=0),den[:,None],out=np.zeros_like(q[:-1]),where=den[:,None]>0)
        m=len(self.frequencies)
        qbound=1+derivative[:,0]-np.hypot(derivative[:,1:m+1],derivative[:,m+1:]).sum(axis=1)
        abound=1-(np.hypot(a[:,1:m+1],a[:,m+1:])*self.frequencies).sum(axis=1)
        return min(1.,float(qbound.min())),min(1.,float(abound.min())),float(np.hypot(max(rows[0],rows[1]),rows[2]))

    def world(self,q,u,c,linear):
        W,_,gate=self.previous.world(q,u,self.old,False)
        Z=None
        if not linear and not self.layers and not np.any(c[:self.sections[2].stop]):return W,None,gate
        # Every saved spatial layer acts on the output of its predecessor. The sites remain in world coordinates.
        for i,d in enumerate([*self.layers,c[:self.sections[2].stop]]):
            b=reflected_patches(W,q,self.sites,self.fit['release_patch_collar'])
            margin=-sum(moving.product(W[:,:,k],W[:,:,k]) for k in range(3))/(2*self.R);margin[0]+=self.R/2
            width=self.fit['width_at_start']+self.tau*self.fit['width_slope']
            slab=-moving.product(W[:,:,1],W[:,:,1])/width**2;slab[0]+=1.
            v=[moving.product(margin,W[:,:,0])/self.R,
               moving.product(moving.product(margin,W[:,:,1]),slab)/self.R,margin]
            Y=W.copy()
            for k in range(3):Y[:,:,k]+=moving.product(v[k],b@d[self.sections[k]])
            if i==len(self.layers) and linear:Z=[moving.product(a[:,:,None],b) for a in v]
            W=Y
        return W,Z,gate

    def material(self,x,u,c,linear=False):
        # First apply the new positive triangular map. Carry all previous material jets by composition.
        xx=G.Jet(x,1.,0.).a;uu=G.Jet(u,0.,1.).a
        bq=self.basis(x,u,3);p=xx+bq@c[self.sections[3]]
        ba=self.basis(p[0],u,4);v=ba@c[self.sections[4]]
        a=uu+moving.pulled(v,p,uu)
        oldq=self.previous.basis(p[0],a[0],3)@self.old[self.previous.sections[3]]
        oq=G.Jet(p[0],1.,0.).a+oldq
        au=G.Jet(a[0],0.,1.).a
        va=self.previous.basis(oq[0],a[0],4)@self.old[self.previous.sections[4]]
        oa=au+moving.pulled(va,oq,au)
        Y,Z,_=self.world(oq[0],oa[0],c,linear)
        V=moving.pulled(Y,oq,oa);W=moving.pulled(V,p,a)
        det=(oq[1]*oa[2]-oq[2]*oa[1])*(p[1]*a[2]-p[2]*a[1])
        if not linear:return W,det
        J=np.zeros((2,len(x),3,self.size))
        for k,z in enumerate(Z):
            col=moving.pulled(moving.pulled(z,oq,oa),p,a)
            J[:,:,k,self.sections[k]]=col[1:3]
        dp=bq[:3];da=np.zeros_like(dp);da[0]=v[1,:,None]*dp[0]
        for j in (1,2):
            da[j]=(v[3]*p[j]+v[4]*uu[j])[:,None]*dp[0]+v[1,:,None]*dp[j]
        aCol=moving.pulled(ba,p,uu)
        for j in (1,2):
            vt=V[3]*p[j,:,None]+V[4]*a[j,:,None]
            va=V[4]*p[j,:,None]+V[5]*a[j,:,None]
            J[j-1,:,:,self.sections[3]]=(vt[:,:,None]*dp[0,:,None,:]+va[:,:,None]*da[0,:,None,:]
                    +V[1,:,:,None]*dp[j,:,None,:]+V[2,:,:,None]*da[j,:,None,:])
            J[j-1,:,:,self.sections[4]]=va[:,:,None]*aCol[0,:,None,:]+V[2,:,:,None]*aCol[j,:,None,:]
        return W,det,J

    def freeze_shape_layer(self,c):
        n=self.sections[2].stop;self.layers.append(c[:n].copy())
        ans=c.copy();ans[:n]=0.
        return ans


def sites_from_previous(f,c,hard,x,u,settings):
    W,N,k=f.geometry(x,u,c,False)
    T=W[1:3].transpose(1,0,2)
    g=T@T.transpose(0,2,1);S=-np.einsum('adk,dk->da',W[3:],N)
    II=np.stack((S[:,[0,1]],S[:,[1,2]]),axis=1)
    U=np.linalg.inv(np.linalg.cholesky(g));eig,V=np.linalg.eigh(U@II@U.transpose(0,2,1))
    V=U.transpose(0,2,1)@V
    sites=[]
    def append(i,axis,radius,order):
        centre=W[0,i];a=axis.copy();h=np.linalg.norm(a)
        if not .0015<x[i]<.9985 or h<1e-8:return False
        sv=np.array([abs(centre[0]),abs(centre[1]),centre[2]])
        for pos,vv,rr,oo in sites:
            v0=np.array([abs(pos[0]),abs(pos[1]),pos[2]])
            if oo==order and np.linalg.norm(v0-sv)<settings['release_site_separation']:return False
        sites.append((centre.copy(),a/h,radius,order));return True
    for i in np.argsort(abs(eig).max(axis=1))[::-1]:
        branch=abs(eig[i]).argmax();axis=V[i,:,branch]@T[i]
        append(i,axis,settings['release_bend_radius'],2)
        if len(sites)>=settings['release_bend_sites']:break
    X,n,nn,pairs,_=moving.contacts(W,N,hard,settings['tube_radius'],settings['release_contact_sites']*3)
    for i,j,sg in pairs:
        i0=i%nn;j0=j%nn
        if i0<len(x):
            ray=X[i]+sg*settings['tube_radius']*n[i]-X[j]
            direction=ray-np.dot(ray,n[i])*n[i]
            append(i0,direction,settings['release_contact_radius'],1)
        if j0<len(x):append(j0,N[j0],settings['release_contact_radius'],0)
        if len(sites)>=settings['release_bend_sites']+settings['release_contact_sites']:break
    return sites
