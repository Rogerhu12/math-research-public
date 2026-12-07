"""Upper initial crown at the fixed cropped phase. All lengths use the original physical scale."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.spatial import cKDTree
import r940_roll_the_complete_inner_parallel_of_the_shortened_longitude_against_a_convex_dome_and_measure_its_two_sided_normal_caps_and_marked_path as reg
import r940_join_both_complete_mixed_ear_rims_to_the_rolling_caps_and_integrate_the_true_wall_canal_and_parallel_roof_areas as pieces

g=reg.g
r=.998
S=3.991
eps=1.e-9
O=np.array([0.,0.,2.68487])
C0=np.array([0.,0.,3.1212])
ey=np.array([0.,1.,0.])
eye=np.eye(3)
def dot(a,b):return np.sum(a*b,axis=-1)
def outer(a,b):return a[..., :,None]*b[...,None,:]
def normalize(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def rule(n):
    x,w=leggauss(n)
    return (1+x)/2,w/2
def plane(n):
    a=eye[np.argmin(abs(n),axis=1)]
    e=normalize(np.cross(a,n))
    return np.stack((e,np.cross(n,e)),axis=1)
def cut(y):
    u=np.clip((y-.38)/.04,0,1)
    return u**3*(10+u*(-15+6*u)),30*u*u*(1-u)**2/.04,60*u*(1-u)*(1-2*u)/.04**2

class Initial:
    def __init__(self,profile_resolution=None):
        self.body=g.Body(261125/262144)
        self.cycle=g.PERIOD
        self.tree=None
        self.profile=lambda l:reg.profile(self.body,l)
        if profile_resolution is not None:self.install_profile(profile_resolution)
    def install_profile(self,resolution):
        # Piecewise interpolation is optional. Initial() takes all profiles from the original integral oracle.
        edges=np.unique(np.clip(pieces.breaks(self.body,int(np.ceil(resolution*self.cycle))),0,self.cycle))
        edges=edges[np.r_[True,np.diff(edges)>8.e-14]];edges[-1]=self.cycle
        # Integrate a Chebyshev approximation of the true tangent; all derivative
        # checks then apply to one position polynomial, including its unnormalized speed.
        order=16;x=np.cos(np.pi*(np.arange(order)+.5)/order)
        center=(edges[:-1]+edges[1:])/2;radius=np.diff(edges)/2
        def split_profile(l):
            out=[]
            for slab in np.array_split(l,max(1,(len(l)+999)//1000)):
                C,T,U,k,Q=reg.profile(self.body,slab)
                out.append(np.column_stack((C,T,k[:,None]*U)))
            return np.vstack(out)
        anchor=split_profile(center)
        values=split_profile((center[:,None]+radius[:,None]*x).ravel()).reshape(len(center),order,9)
        tang=values[:,:,3:6]-anchor[:,None,3:6]
        V=np.polynomial.chebyshev.chebvander(x,order-1)
        ct=np.einsum('ij,njk->ink',np.linalg.inv(V),tang)
        ct[0]+=anchor[:,3:6]
        pos=np.polynomial.chebyshev.chebint(ct,lbnd=0,axis=0)*radius[None,:,None]
        pos[0]+=anchor[:,:3]
        vel=np.zeros_like(pos);vel[:len(ct)]=ct
        acc=np.zeros_like(pos);dct=np.polynomial.chebyshev.chebder(ct,axis=0)/radius[None,:,None]
        acc[:len(dct)]=dct
        coeff=np.ascontiguousarray(np.concatenate((pos,vel,acc),axis=2).transpose(1,0,2))
        def polynomial(l):
            l=np.remainder(l,self.cycle)
            j=np.clip(np.searchsorted(edges,l,side='right')-1,0,len(center)-1)
            x0=((l-center[j])/radius[j])[:,None]
            b=np.zeros((len(l),9));c=b.copy()
            for h in range(order,0,-1):
                a=coeff[j,h]+2*x0*b-c;c,b=b,a
            return coeff[j,0]+x0*b-c
        def evaluate(l):
            A=polynomial(l);C=A[:,:3];T=A[:,3:6];speed=np.linalg.norm(T,axis=1)
            T=T/speed[:,None];U=np.cross(T,ey)
            k=dot(A[:,6:],U)/speed**2;Q=C+r*U
            return C,T,U,k,Q
        self.profile=evaluate
        targets=np.r_[center+.37*radius,center-.81*radius,center+.93*radius]
        pp=polynomial(targets);direct=split_profile(targets)
        self.profile_derivative_check=np.max(abs(pp-direct),axis=0)
        c,t,u,k,q=evaluate(targets)
        self.profile_check=np.max(abs(np.column_stack((c,t,k[:,None]*u))-direct),axis=0)
        self.speed_error=float(np.max(abs(np.linalg.norm(pp[:,3:6],axis=1)-1)))
        if np.max(self.profile_check)>2.e-7:raise ArithmeticError(('meridian interpolation',self.profile_check))
    def hard(self,l,y):
        l,y=np.broadcast_arrays(np.asarray(l,float),np.asarray(y,float))
        if np.max(np.abs(y),initial=0)>.38:raise ValueError('literal cylindrical collar ends at .38')
        W=self.body.eval(l.ravel(),0*l.ravel())
        W[0]+=y.ravel()[:,None]*ey
        return W
    def frame(self,l):
        C,T,U,k,Q=self.profile(np.asarray(l))
        b=np.sqrt(S*S-np.sum((Q-C0)**2,axis=1))
        G=-(Q-C0)/b[:,None]
        m=dot(G,T);gu=dot(G,U);w=np.sqrt(1+m*m);a=1-r*k
        mp=-(1+m*m)*a/b+k*gu
        P=Q+b[:,None]*ey
        t=(T+m[:,None]*ey)/w[:,None]
        v=(ey-m[:,None]*T)/w[:,None]
        phi=np.arctan2(w,gu)
        return C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi
    def canal_shape(self,F,n,h):
        C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi=F
        kn=(k*dot(n,U)+mp*n[:,1])/(a*w*w)
        if np.min(1-h*kn)<=0:raise ArithmeticError('edge focal factor')
        et=normalize(np.cross(t,n))
        return outer(et,et)/h[:,None,None]-(kn/(1-h*kn))[:,None,None]*outer(t,t)
    def prepare_tree(self):
        if self.tree is not None:return
        self.grid=np.linspace(0,self.cycle,65536,endpoint=False)
        q=np.vstack([self.profile(v)[-1] for v in np.array_split(self.grid,32)])
        self.tree=cKDTree(q[:,[0,2]])
    def raw(self,patch,l,y):
        l,y=np.broadcast_arrays(np.asarray(l,float),np.asarray(y,float))
        l=l.ravel();y=y.ravel()
        if patch=='roof':
            # Here l,y are horizontal physical coordinates of the skeleton roof.
            Q=np.column_stack((l,np.zeros_like(y),y))
            b=np.sqrt(S*S-np.sum((Q-C0)**2,axis=1))
            normals=(Q+b[:,None]*ey-C0)/S
            X=C0+(S+r)*normals
            shape=(eye-outer(normals,normals))/(S+r)
            self.prepare_tree()
            dist,idx=self.tree.query(Q[:,[0,2]])
            # |Q'|<=1+r on the original unit-speed cycle. The remaining thin edge zone
            # is contained in the unique projection tube of the inward parallel.
            mode=np.where(dist>(1+r)*self.cycle/(2*len(self.grid))+2.e-6,3,2)
            return X,normals,shape,(1+r/S)**2*S/b,self.grid[idx],mode
        F=self.frame(l);C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi=F
        if patch=='wall':
            if np.any(y>b+1.e-12):raise ValueError('above wall')
            return C+y[:,None]*ey,-U,k[:,None,None]*outer(T,T),np.ones_like(y),l,np.where(b-y>5.e-5,0,1)
        if patch!='canal' or np.any((y<0)|(y>1)):raise ValueError('invalid patch or edge angle')
        angle=phi*y
        n=-U*np.cos(angle)[:,None]+v*np.sin(angle)[:,None]
        h=np.full_like(y,r)
        kn=(k*dot(n,U)+mp*n[:,1])/(a*w*w)
        mode=np.where(angle<5.e-5,1,np.where(phi-angle<5.e-5,2,4))
        return P+r*n,n,self.canal_shape(F,n,h),r*phi*a*w*(1-r*kn),l,mode
    def wall_normal(self,X,l):
        for i in range(4):
            C,T,U,k,Q=self.profile(l)
            d=X-C
            step=dot(d,T)/(1-k*dot(d,U))
            if np.max(abs(step),initial=0)<2.e-14:break
            l=l+step
        C,T,U,k,Q=self.profile(l)
        d=X-C;u=dot(d,-U)
        if np.min(1+u*k)<=0:raise ArithmeticError('wall focal factor')
        return l,-U,(k/(1+u*k))[:,None,None]*outer(T,T),Q
    def roof_valid(self,X,l):
        foot=C0+S*normalize(X-C0)
        foot[:,1]=0.
        for i in range(9):
            C,T,U,k,Q=self.profile(l)
            d=foot-Q
            step=dot(d,T)/(1-r*k-k*dot(d,U))
            if np.max(abs(step),initial=0)<2.e-14:break
            l=l+step
        C,T,U,k,Q=self.profile(l)
        if np.max(abs(dot(foot-Q,T)),initial=0)>2.e-10:raise ArithmeticError('roof-side inverse')
        return dot(foot-Q,U)>=0
    def edge_normal(self,X,l):
        for i in range(6):
            F=self.frame(l);C,T,U,k,Q,b,m,w,a,mp,P,t,v,phi=F
            d=X-P
            step=dot(d,T+m[:,None]*ey)/(a*w*w-k*dot(d,U)-mp*d[:,1])
            if np.max(abs(step),initial=0)<2.e-14:break
            l=l+step
        F=self.frame(l);d=X-F[10];h=np.linalg.norm(d,axis=1);n=d/h[:,None]
        if np.max(abs(dot(n,F[11])),initial=0)>2.e-11:raise ArithmeticError('canal stationarity')
        return n,self.canal_shape(F,n,h)
    def nearby(self,X,l,mode):
        # Modes identify the analytic piece at the raw seed and which true neighboring
        # piece can meet its epsilon ball. In the overlap use the actual foot inequalities.
        n=np.zeros_like(X);H=np.zeros((len(X),3,3));edge=mode==4
        mask=(mode==0)|(mode==1)
        if mask.any():
            ii=np.flatnonzero(mask)
            ll,nn,hh,Q=self.wall_normal(X[ii],l[ii])
            b=np.sqrt(S*S-np.sum((Q-C0)**2,axis=1))
            wall=(mode[ii]==0)|(X[ii,1]<=b)
            n[ii[wall]]=nn[wall];H[ii[wall]]=hh[wall];edge[ii[~wall]]=True
        roof=mode==3
        if np.any(mode==2):
            ii=np.flatnonzero(mode==2);inside=self.roof_valid(X[ii],l[ii])
            roof[ii[inside]]=True;edge[ii[~inside]]=True
        if roof.any():
            v=X[roof]-C0;h=np.linalg.norm(v,axis=1)
            n[roof]=v/h[:,None];H[roof]=(eye-outer(n[roof],n[roof]))/h[:,None,None]
        if edge.any():n[edge],H[edge]=self.edge_normal(X[edge],l[edge])
        return n,H
    def radial(self,P,N,H,weight,npre):
        u=normalize(P-O);rho=np.linalg.norm(P-O,axis=1);f=plane(u);nu=dot(N,u)
        if np.min(nu)<=0:raise ArithmeticError('radial branch')
        dr=-rho[:,None]*np.einsum('ni,nai->na',N,f)/nu[:,None]
        T=rho[:,None,None]*f+dr[:,:,None]*u[:,None,:]
        B=T@H@T.swapaxes(1,2)
        nf=np.einsum('ni,nai->na',N,f)
        rr=rho[:,None,None]*np.eye(2)-(B+outer(dr,nf)+outer(nf,dr))/nu[:,None,None]
        acc=(rr-rho[:,None,None]*np.eye(2))[:,:,:,None]*u[:,None,None,:]+dr[:,:,None,None]*f[:,None,:,:]+dr[:,None,:,None]*f[:,:,None,:]
        W=np.stack((P,T[:,0],T[:,1],acc[:,0,0],acc[:,0,1],acc[:,1,1]))
        return dict(W=W,N=N,II=B,G=T@T.swapaxes(1,2),weight=weight,spherical_direction=u,spherical_frame=f,support=nu*rho,raw_mode=npre)
    def chart(self,patch,q,v,order=3,pull_area=None):
        P,N,H,jac,l,mode=self.raw(patch,q,v)
        exact_wall=(P[:,1]<=.38)&(mode==0);explicit=(mode==3);smooth=~(exact_wall|explicit)
        c,cp,cpp=cut(P[:,1]);u=normalize(P-O);rho=np.linalg.norm(P-O,axis=1);step=np.zeros(len(l))
        ns=N.copy();hs=H.copy()
        if explicit.any():
            # Intersect the SAME original ray with the smaller smoothed sphere.
            ds=-2*(eps**2/17)/((S+r)+np.sqrt((S+r)**2-4*eps**2/17))
            ii=np.flatnonzero(explicit);t=dot(P[ii]-C0,u[ii]);constant=ds*(2*(S+r)+ds)
            step[ii]=constant/(t+np.sqrt(t*t+constant))
            P1=P[ii]+step[ii,None]*u[ii];ns[ii]=normalize(P1-C0);hs[ii]=(eye-outer(ns[ii],ns[ii]))/(S+r+ds)
        if smooth.any():
            ids=np.flatnonzero(smooth)
            for ii in np.array_split(ids,max(1,(len(ids)+47)//48)):
                delta,gradient,hessian=self.smooth_job(P[ii],N[ii],H[ii],l[ii],mode[ii],order)
                grad=N[ii]+c[ii,None]*gradient+cp[ii,None]*delta[:,None]*ey
                step[ii]=-c[ii]*delta/dot(grad,u[ii])
                # Evaluate derivatives at the recovered ray root. The sub-ulp displacement
                # is retained independently in the weight, and in centered implicit residuals.
                base=P[ii]+step[ii,None]*u[ii]
                if np.array_equal(base,P[ii]):
                    nn,HH=N[ii],H[ii]
                    delta1,grad1,hess1=delta,gradient,hessian
                else:
                    nn,HH=self.nearby(base,l[ii],mode[ii])
                    delta1,grad1,hess1=self.smooth_job(base,nn,HH,l[ii],mode[ii],order)
                c1,cp1,cpp1=cut(base[:,1])
                gg=nn+c1[:,None]*grad1+cp1[:,None]*delta1[:,None]*ey
                aa=HH+c1[:,None,None]*(hess1-HH)+cp1[:,None,None]*(outer(ey,grad1)+outer(grad1,ey))+cpp1[:,None,None]*delta1[:,None,None]*outer(ey,ey)
                ns[ii]=normalize(gg);hs[ii]=aa/np.linalg.norm(gg,axis=1)[:,None,None]
        area=jac*(1+step/rho)**2*dot(N,u)/dot(ns,u)
        if pull_area is not None:area=area*pull_area
        result=self.radial(P+step[:,None]*u,ns,hs,area,mode)
        frame=plane(ns)
        physical_second=frame@hs@frame.swapaxes(1,2)
        pp=result['W'][0]
        result['physical_W']=np.stack((pp,frame[:,0],frame[:,1],-physical_second[:,0,0,None]*ns,-physical_second[:,0,1,None]*ns,-physical_second[:,1,1,None]*ns))
        result['physical_II']=physical_second
        result['ray_shift']=step
        return result
    def smooth_job(self,P,N,H,l,mode,order):
        # Integrate actual Hessians, avoiding subtraction of signed-distance values at 1e-9.
        # For displacement h, d(x+h)-d(x)-Dd(x)h=int(1-s)h'D2d(x+sh)h ds.
        rr,wr=rule(order+2);z,wz=leggauss(order+1);angles=2*np.pi*(np.arange(2*(order+2))+.314159)/(2*(order+2))
        zz,aa=np.meshgrid(z,angles,indexing='ij')
        direction=np.stack((np.sqrt(1-zz*zz)*np.cos(aa),zz,np.sqrt(1-zz*zz)*np.sin(aa)),axis=-1).reshape(-1,3)
        ns=len(direction);node=(eps*rr[:,None,None]*direction[None,:,:]).reshape(-1,3)
        # Normalize the discrete rule; its moments converge to those of the fixed kernel.
        wr=wr*rr**2*(1-rr*rr)**6;wr=wr/wr.sum()
        we=(wr[:,None]*np.repeat(wz/2/len(angles),len(angles))[None,:]).ravel()
        value=np.zeros(len(l));grad=np.zeros_like(P);hess=np.zeros_like(H)
        def read(s,h):
            xx=P[:,None,:]+s*h[None,:,:]
            return self.nearby(xx.reshape(-1,3),np.repeat(l,len(h)),np.repeat(mode,len(h)))[1].reshape(len(l),len(h),3,3)
        points,weights=rule(max(2,order))
        for lo in range(0,len(node),16):
            h=node[lo:lo+16];ww=we[lo:lo+16]
            hf=read(1,h)
            hess+=np.einsum('a,naij->nij',ww,hf)
            for s,w in zip(points,weights):
                hf=read(s,h);hv=np.einsum('naij,aj->nai',hf,h)
                grad+=w*np.einsum('a,nai->ni',ww,hv)
                value+=w*(1-s)*np.einsum('a,nai,ai->n',ww,hv,h)
        return value,grad,hess
    def roof_chart(self,slabs,degree):
        # Q'_z=(1-r*k)T_z. Split the polygon-free scanlines at the true turning heights.
        l=np.unique(np.clip(pieces.breaks(self.body,max(240,slabs*8)),0,self.cycle))
        tz=self.profile(l)[1][:,2];roots=[0.,self.cycle]
        roots.extend(l[abs(tz)<2.e-14].tolist())
        for i in np.flatnonzero(tz[1:]*tz[:-1]<0):
            roots.append(brentq(lambda h:self.profile(np.array([h]))[1][0,2],l[i],l[i+1],xtol=1.e-14))
        a=np.unique(roots)
        z=self.profile(a)[-1][:,2];z0=z[:-1];z1=z[1:]
        edges=np.unique(np.r_[z,np.linspace(z.min(),z.max(),slabs+1)])
        xg,wg=rule(degree)
        qx=[];qz=[];weights=[]
        for low,high in zip(edges[:-1],edges[1:]):
            if high-low<5.e-13:continue
            for v,w in zip(xg,wg):
                h=low+(high-low)*v
                ids=np.flatnonzero((np.minimum(z0,z1)<h)&(np.maximum(z0,z1)>h))
                xs=[]
                for i in ids:
                    t=brentq(lambda t:self.profile(np.array([t]))[-1][0,2]-h,a[i],a[i+1],xtol=1.e-14)
                    xs.append(float(self.profile(np.array([t]))[-1][0,0]))
                xs.sort()
                if len(xs)%2:raise ArithmeticError(('unpaired roof crossings',h,xs))
                for left,right in zip(xs[::2],xs[1::2]):
                    nq=max(1,int(np.ceil((right-left)*slabs/(2*S))))
                    for i in range(nq):
                        dx=(right-left)/nq
                        qx.extend(left+dx*(i+xg));qz.extend(np.full(len(xg),h));weights.extend(wg*dx*w*(high-low))
        return np.array(qx),np.array(qz),np.array(weights)
    def layout(self,slabs,degree):
        ll,wl=pieces.gauss_edges(pieces.breaks(self.body,slabs),degree)
        b=self.frame(ll)[5];z,w=rule(degree);ls=[];ys=[];ws=[]
        for lo,hi in [(0.,.30),(.30,.38),(.38,.42),(.42,b)]:
            hi=np.broadcast_to(hi,b.shape);h=hi-lo
            ls.extend(np.broadcast_to(ll[:,None],(len(ll),len(z))).ravel())
            ys.extend((lo+h[:,None]*z).ravel());ws.extend((wl[:,None]*h[:,None]*w).ravel())
        wall=[np.asarray(ls),np.asarray(ys),np.asarray(ws)]
        canal=[np.repeat(ll,len(z)),np.tile(z,len(ll)),(wl[:,None]*w).ravel()]
        return [('wall',wall),('canal',canal),('roof',self.roof_chart(slabs,degree))]
    def marks(self):
        l=np.array([g.END-g.E,g.END+g.E,g.LH-g.END+g.E,g.LH-g.END-g.E])
        return l,self.hard(l,0*l)[0],g.Body(.02).eval(l,0*l)[0]
