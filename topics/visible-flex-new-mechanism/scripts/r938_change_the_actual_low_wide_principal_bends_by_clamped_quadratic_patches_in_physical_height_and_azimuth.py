"""Change the measured principal bends using their true tangent covectors in the physical height graph."""
import numpy as np
from scipy.optimize import linprog
import r938_prescribe_a_new_physical_height_speed_on_each_wide_material_meridian_and_invert_the_actual_complete_world as clock
import r938_control_both_material_stretches_of_an_affine_wide_radius_under_spatial_bending_and_contact_constraints as cone
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import product,function
P=cone.P;avg=cone.level.paid.paid

def chart(f):
    z=f[:,:,2];C=f[:,:,0]+1j*f[:,:,1];u=np.empty_like(z);u[0]=np.angle(C[0]);w=C[1:3]/C[0]
    u[1:3]=w.imag
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):u[k]=(C[k]/C[0]-w[i]*w[j]).imag
    return z,u

def anchors(bodies,options,hard):
    allrows=[]
    for idx,body in enumerate(bodies):
        f=body['physical'].reshape(6,-1,3);z,u=chart(f);r=np.linalg.norm(f[0,:,:2],axis=1)
        V=np.moveaxis(f[1:3],0,1);N=np.cross(f[2],f[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        radial=np.sum(N[:,:2]*f[0,:,:2],axis=1)/r
        g=V@V.swapaxes(1,2);L=np.linalg.cholesky(g);C=np.linalg.inv(L)
        II=np.zeros_like(g);nn=np.einsum('sij,ij->si',f[3:],N)
        II[:,0,0],II[:,0,1],II[:,1,0],II[:,1,1]=nn[0],nn[1],nn[1],nn[2]
        k,e=np.linalg.eigh(C@II@C.swapaxes(1,2));j=np.argmax(abs(k),axis=1);ids=np.arange(len(j))
        # Convert unit principal tangents to covectors of the actual coordinates z, phi.
        w=(C.swapaxes(1,2)@e[ids,:,j,None])[:,:,0];cov=(g@w[:,:,None])[:,:,0]
        jac=np.stack((z[1:3].T,u[1:3].T),axis=1)
        cov=np.linalg.solve(jac.swapaxes(1,2),cov[:,:,None])[:,:,0]
        fold=np.arctan2(abs(f[0,:,1]),abs(f[0,:,0]));sign=np.sign(f[0,:,1]*f[0,:,0])
        for i in np.argsort(-abs(k[ids,j]))[:options['anchor_pool']]:
            if hard[0]+.009<z[0,i]<hard[1]-.009 and abs(radial[i])>.12:
                allrows.append((float(abs(k[i,j[i]])),float(z[0,i]),float(fold[i]),float(cov[i,0]),float(cov[i,1]*sign[i]),
                                float(1/(r[i]*abs(radial[i]))),idx,int(i)))
    result=[]
    for row in sorted(allrows,reverse=True):
        if all(((row[1]-p[1])/options['anchor_spacing'][0])**2+((row[2]-p[2])/options['anchor_spacing'][1])**2>1 for p in result):
            result.append(row)
        if len(result)>=options['max_anchors']:break
    if not result:raise ValueError('No interior physical principal anchor is available')
    return result

def compact(x):
    v=x[0];b=np.maximum(0.,1-v*v)
    return function(x,b**4,-8*v*b**3,-8*b**3+48*v*v*b*b)

class Bend:
    def __init__(self,parent,c,bodies,options):
        self.parent=parent;self.control=c;self.world=parent.world;self.cap=options['patch_cap']
        self.selected=anchors(bodies,options,(parent.lo,parent.hi));rows=[];self.windows=[]
        for peak,z,p,lz,lu,scale,source,i in self.selected:
            for dz,dp in options['patch_widths']:
                dz=min(dz,.96*(z-parent.lo),.96*(parent.hi-z));j=len(self.windows)
                self.windows.append((z,p,dz,dp,lz,lu,scale))
                for center,sg in ((p,1),(-p,-1),(np.pi+p,1),(np.pi-p,-1)):
                    rows.append((z,center,dz,dp,lz,sg*lu,scale,j))
        self.size=len(self.windows);self.rows=np.array(rows);z,p,dz,dp,lz,lu,scale,j=self.rows.T
        self.ids=j.astype(int)
        # Full radial and angular support intervals; all potentially active reflected copies contribute.
        zd=np.unique(np.r_[z-dz,z+dz]);ud=np.unique(np.r_[0.,2*np.pi,(p-dp)%(2*np.pi),(p+dp)%(2*np.pi)])
        zz=(zd[:-1]+zd[1:])/2;uu=(ud[:-1]+ud[1:])/2
        zr=(abs(zz[:,None]-z)<dz);ur=(abs(np.angle(np.exp(1j*(uu[:,None]-p))))<dp)
        # For q in [-1,1], |q|(1-q^2)^2 <= 16/(25 sqrt(5)).
        bound=.5*scale*(abs(lz)*dz+abs(lu)*dp)**2*(16/(25*np.sqrt(5)))**2
        out=np.zeros((len(zz),len(uu),self.size))
        for k,idx in enumerate(self.ids):out[:,:,idx]+=bound[k]*(zr[:,k,None]&ur[None,:,k])
        self.pos=np.unique(out.reshape(-1,self.size),axis=0)
    def prepare(self,x,phi):
        base=self.parent.out(x,phi,self.control);Z,U=chart(base)
        z,p,dz,dp,lz,lu,scale,_=self.rows.T
        q=Z[:,None,:].copy()+np.zeros((1,len(z),1));q[0]-=z[:,None]
        a=U[:,None,:].copy()+np.zeros((1,len(p),1));a[0]=np.angle(np.exp(1j*(a[0]-p[:,None])))
        v=lz[None,:,None]*q+lu[None,:,None]*a
        bump=product(compact(q/dz[None,:,None]),compact(a/dp[None,:,None]))
        cc=.5*scale[None,:,None]*product(product(v,v),bump)
        b=cc.reshape(6,self.size,4,-1).sum(axis=2);h=base.copy();h[:,:,2]=0
        return base,b,h
    def evaluate(self,data,c,der=False):
        f,b,h=data
        F=f+product(np.einsum('i,kin->kn',c,b)[:,:,None],h)
        if not der:return F
        g=product(b[:,:,:,None],h[:,None,:,:]);return F,np.moveaxis(g,0,1)
    def out(self,x,u,c):return self.evaluate(self.prepare(x,u),c)
    def room(self,c):return float(np.max(self.pos@abs(c)))

class Site(avg.Site):
    def __init__(self,fit,x,u,material=False,register=None):
        if not material:super().__init__(fit,x,u);return
        self.fit=fit;self.ts=x;self.angles=u;self.maps=[];self.parts=[];self._c=None;self._basis=None
        travel,widths,lock=register;labels=clock.Labels(fit.parent,fit.control,travel,u)
        ident=np.zeros((6,len(u)));ident[0]=u;ident[2]=1
        for t in x:
            v=np.full_like(u,t);tau,_,_=labels.register(v,widths,lock)
            a,b=P.build.material_coordinates(fit.world,tau[0],u)
            a=P.pull(a[:,:,None],tau,ident)[:,:,0];b=P.pull(b[:,:,None],tau,ident)[:,:,0]
            self.maps.append((a,b));self.parts.append(fit.prepare(a[0],b[0]))

def direction(c,site,mark,hard,k0,prof,state,stage):
    _,sp=P.old.stats(site,c,hard,k0,True);f,g,rows,balls,rad=sp
    n=len(c);A=[];b=[]
    def add(vals,J,family):
        R=np.zeros((len(vals),n+3));R[:,:n]=J
        if family is not None:R[:,n+family]=-1
        A.append(R);b.append(-np.asarray(vals))
    vals,J=zip(*rows);add(vals,np.stack(J),0)
    if balls:
        vals,J=zip(*balls);add(1+6*np.array(vals),6*np.stack(J),1)
    tr=P.diam.trust_rows(f,g,stage['trust'],stage['trust_rows'])
    tr=np.pad(tr,((0,0),(0,3)));A.extend((tr,-tr));b.extend((np.ones(len(tr)),np.ones(len(tr))))
    C=cone.MetricCone(mark,c,prof,state);ds=np.zeros(n);hist=[]
    for i in range(stage['exchanges']):
        planes,positive,_=C.cuts(ds,140 if not i else 24)
        for v,j in planes:add(v,j,2)
        add(*positive,None)
        sol=linprog(np.r_[np.zeros(n),stage['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                 bounds=[(-stage['limit'],stage['limit'])]*n+[(0,None),(1,None),(0,None)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        ds=sol.x[:n];_,_,m=C.cuts(ds,0)
        gap=max(m['upper_gram_excess']-sol.x[-1],m['lower_gram_bound']-sol.x[-1],-m['minimum_symmetric_stretch'])
        hist.append(dict(rows=sum(map(len,b)),residual=float(gap),epigraph=sol.x[n:].tolist()))
        if gap<=3e-5:break
    jets,frac=P.diam.fit.trust(f,np.tensordot(ds,g,axes=1),stage['trust'])
    if site.fit.room(c+frac*ds)>site.fit.cap:
        lo=0.;hi=frac
        for _ in range(40):
            m=(lo+hi)/2
            if site.fit.room(c+m*ds)<=site.fit.cap:lo=m
            else:hi=m
        frac=lo
    return frac*ds,dict(exchanges=hist,trust_scale=float(frac),jets=jets,relative_radius_bound=site.fit.room(c+ds*frac))
