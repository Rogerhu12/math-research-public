"""Use the actual center height as a spatial coordinate of a support envelope."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S

def spatial_basis(y,phi):
    ell=np.sqrt(1+y*y);ct,st=np.cos(phi),np.sin(phi)
    return np.column_stack((-y*ct/ell,-y*st/ell,1/ell)),np.column_stack((-st,ct,np.zeros_like(phi)))

class Centers(S.Support):
    def __init__(self,ends,r,n,opt):
        super().__init__(ends,r,n,opt)
        p,q=[m.data(S.tau*np.arange(n)/n) for m in self.rims]
        g0=p[:,1]-p[:,0]*p[:,2];g1=q[:,1]-q[:,0]*q[:,2]
        gain=q[:,0]-p[:,0];dz=q[:,2]-p[:,2]
        moment=(-p[:,0]-(g1-g0)/dz)/gain
        room=min(moment.min(),1-moment.max())
        if room<=0:raise ValueError('No strictly concave center-height section of the finite boundary')
        self.degree=max(2,int(np.ceil(1/room))+1)
        if self.degree>opt['maximum_density_order']:raise ValueError('Endpoint moment too near a simple atom')
        self.info['center_legendre_moment']=[float(moment.min()),float(moment.max())]
        self.info['center_density_degree']=self.degree

    def geometry(self,x,a,c,full=True):
        x,a=np.broadcast_arrays(np.atleast_1d(x),np.atleast_1d(a));J=S.Jet
        y0,b0,z0=self.rims[0].values(a);y1,b1,z1=self.rims[1].values(a)
        g0=b0-y0*z0;g1=b1-y1*z1;dz=z1-z0;dy=y1-y0
        X=J({(0,0):x,(1,0):np.ones_like(x)});z=z0+X*dz;inv=dz**-1
        m=(-y0-(g1-g0)*inv)*(dy**-1)
        k=self.degree;mix=((k+1)-(k+2)*m)*(1./k)
        W=(1-mix)*(X-(1-(1-X)**(k+2))*(1./(k+2)))+mix*X**(k+2)*(1./(k+2))
        if self.opt.get('cubic_base',False):W=(3*m-1)*X**2+(1-2*m)*X**3
        G=g0+dz*(-y0*X-dy*W)
        modes=2*np.arange(self.nh);tails={}
        for i in range(4):
            t=self.basis(x,nu=i)@c
            for j in range(4-i):
                tails[i,j]=(t*(modes**j*np.cos(a[:,None]*modes+j*np.pi/2))).sum(axis=1)/(S.factorial(i)*S.factorial(j))
        G=G+J(tails);Gz=G.der(0)*inv;zt=z.der(1);Gt=G.der(1)-zt*Gz
        H=(G+Gt.der(1)-zt*inv*Gt.der(0)).val();A=(-Gz.der(0)*inv).val()
        ct=S.trig_jet(a,1);st=S.trig_jet(a,1,True)
        cent=(ct*G-st*Gt,st*G+ct*Gt,z)
        C=S.vec([w.val() for w in cent])
        if not full:return np.column_stack((A,H)),C
        y=-Gz;rad=self.r*(1+y*y)**-.5;coords=(cent[0]+ct*rad,cent[1]+st*rad,z+y*rad)
        six=np.stack([S.vec([v.val(i,j) for v in coords]) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        # Tangent-basis support Hessian via the Legendre transform, only off a vertical fold.
        Az=Gz.der(1)-zt*inv*Gz.der(0);cross=Az.val()
        l=np.sqrt(1+y.val()**2)
        Q=np.full((len(a),2,2),np.nan);ok=np.abs(A)>1e-13
        Q[ok,0,0]=l[ok]**3/A[ok];Q[ok,0,1]=Q[ok,1,0]=l[ok]**2*cross[ok]/A[ok]
        Q[ok,1,1]=l[ok]*(H[ok]+cross[ok]**2/A[ok])
        return Q,C,six

    def columns(self,x,a):
        dl,dr=[m.data for m in self.rims]; z0=dl(a)[:,2];dz=dr(a)[:,2]-z0
        za0=dl(a,1)[:,2];da=dr(a,1)[:,2]-za0;za=za0+x*da
        zaa=dl(a,2)[:,2]+x*(dr(a,2)[:,2]-dl(a,2)[:,2]);w=za/dz
        k=2*np.arange(self.nh)
        B=[self.basis(x,nu=i) for i in range(3)];U=[k**j*np.cos(a[:,None]*k+j*np.pi/2) for j in range(3)]
        def bj(i,j):return (B[i][:,:,None]*U[j][:,None,:]).reshape(len(a),-1)
        f=bj(0,0);fx=bj(1,0);fxx=bj(2,0);h=bj(0,1)-w[:,None]*fx
        A=-fxx/dz[:,None]**2
        H=f+bj(0,2)-2*w[:,None]*bj(1,1)+w[:,None]**2*fxx+((2*w*da-zaa)/dz)[:,None]*fx
        return (A,H),(np.cos(a)[:,None]*f-np.sin(a)[:,None]*h,np.sin(a)[:,None]*f+np.cos(a)[:,None]*h)

    def solve(self,c,opt,level):
        nr,na=opt['solver_grid'][level]
        x,a=np.meshgrid(np.r_[0.,(np.arange(nr-2)+.5)/(nr-2),1.],S.tau*np.arange(na)/na,indexing='ij')
        x=x.ravel();a=a.ravel();vals,C=self.geometry(x,a,c,False);cols,dc=self.columns(x,a)
        normals=C/(np.maximum(np.linalg.norm(C,axis=1),1e-12)[:,None]);bound=opt['center_budget'];lim=opt['coefficient_trust'][level]
        n=len(x);m=c.size;rows=[];rhs=[]
        for i in (0,1):
            r=np.zeros((n,m+3));r[:,:m]=-cols[i];r[:,m+i]=-1
            rows.append(r);rhs.append(vals[:,i]-opt['convexity_floors'][i])
        r=np.zeros((n,m+3));r[:,:m]=normals[:,0,None]*dc[0]+normals[:,1,None]*dc[1];r[:,-1]=-1
        rows.append(r);rhs.append(bound-np.linalg.norm(C,axis=1))
        lp=linprog(np.r_[np.zeros(m),opt['convexity_weights'],opt['origin_weight']],A_ub=csr_matrix(np.vstack(rows)),
             b_ub=np.concatenate(rhs),bounds=[(-lim,lim)]*m+[(0.,None)]*3,method='highs',options={'time_limit':opt['lp_seconds']})
        return (lp.x[:m].reshape(c.shape) if lp.success else None),dict(success=bool(lp.success),message=lp.message,rows=3*n,
                  minimum_concavity_and_horizontal_radius=vals.min(axis=0).tolist(),epigraphs=(lp.x[-3:].tolist() if lp.success else None))

class Entropy:
    """The exact gradient and Hessian of the finite soft maximum, differentiated in the normal chart itself."""
    def __init__(self,model,centers,temperature):
        self.r=model.r;self.rims=model.rims;self.centers=centers;self.temp=temperature
    def geometry(self,x,a,c=None,full=True):
        pieces=[self.block(x[j:j+64],a[j:j+64]) for j in range(0,len(x),64)]
        return tuple(np.concatenate(z,axis=1 if i==2 else 0) for i,z in enumerate(zip(*pieces)))
    def block(self,x,a):
        X=S.Jet({(0,0):x,(1,0):np.ones_like(x)})
        y0=self.rims[0].values(a)[0];y1=self.rims[1].values(a)[0];y=y0+X*(y1-y0)
        ct=S.trig_jet(a,1);st=S.trig_jet(a,1,True);li=(1+y*y)**-.5
        njet=(li*ct,li*st,li*y);orders=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        n,nx,nt,nxx,nxt,ntt=(S.vec([w.val(i,j) for w in njet]) for i,j in orders)
        centers=self.centers;temp=self.temp
        a0=n@centers.T;shift=a0.max(axis=1);p=np.exp((a0-shift[:,None])/temp);sumw=p.sum(axis=1);p/=sumw[:,None]
        m=p@centers;ent=temp*np.log(sumw)+shift-S.dot(m,n);s=self.r+ent
        def column(v):return (v@centers.T-S.dot(m,v)[:,None])/temp
        def center_weight(j):return j@centers-j.sum(axis=1)[:,None]*m
        wx,wt=column(nx),column(nt)
        mx=center_weight(p*wx);mt=center_weight(p*wt);sx=-S.dot(mx,n);st0=-S.dot(mt,n)
        pos=m+s[:,None]*n
        sec=[]
        for na,nb,nab,wa,wb,ma,sa,sb in ((nx,nx,nxx,wx,wx,mx,sx,sx),(nx,nt,nxt,wx,wt,mx,sx,st0),(nt,nt,ntt,wt,wt,mt,st0,st0)):
            mab=center_weight(p*(wa*wb+column(nab)))
            sab=-S.dot(mab,n)-S.dot(ma,nb)
            sec.append(mab+sab[:,None]*n+sa[:,None]*nb+sb[:,None]*na+s[:,None]*nab)
        six=np.array([pos,mx+sx[:,None]*n+s[:,None]*nx,mt+st0[:,None]*n+s[:,None]*nt,*sec])
        ty,ta=spatial_basis(y.val(),a)
        u=column(ty);v=column(ta);Q=np.empty((len(x),2,2))
        Q[:,0,0]=ent+temp*(p*u*u).sum(axis=1);Q[:,1,1]=ent+temp*(p*v*v).sum(axis=1)
        Q[:,1,0]=Q[:,0,1]=temp*(p*u*v).sum(axis=1)
        return Q,pos-self.r*n,six
