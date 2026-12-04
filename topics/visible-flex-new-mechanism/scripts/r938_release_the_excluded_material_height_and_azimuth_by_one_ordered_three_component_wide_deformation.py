"""Release material height and horizontal direction on the accepted annulus, preserving its open hard edges."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r938_control_both_material_stretches_of_an_affine_wide_radius_under_spatial_bending_and_contact_constraints as cone
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import cartesian,cylindrical,product
P=cone.P

class Deformation:
    def __init__(self,parent,control,options):
        self.parent=parent;self.control=control;self.world=parent.world
        port=self.world.P;spec=port.spec[0,:,2];lower=float(spec[0].real+abs(spec[1:]).sum())
        S,H,cut,h,axis,L=self.world.Q.cap
        theta=cut+(1-self.world.Q.t)*L/S
        if not 0<theta<h*np.pi/2 or not 0<h<=1:raise ValueError('The specified cap leaves the latitude range')
        # b*cos(w)=cos(theta)*cos(w)/cos(h*w); minimum at |w|=theta/h.
        upper=H-S*h*(1-np.cos(theta/h))
        self.lo=max(options['vertical_window'][0],lower+.004)
        self.hi=min(options['vertical_window'][1],upper-.004)
        self.span=self.hi-self.lo
        if self.span<.3:raise ValueError('The hard rims leave no adequate common height interval')
        k=np.array(options['vertical_knots']);self.knots=np.r_[[0.]*5,k,[1.]*5];n=len(self.knots)-6
        self.bank=BSpline(self.knots,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.degree=options['height_degree'];self.angular=BSpline(np.r_[[0.]*(self.degree+1),[1.]*(self.degree+1)],np.eye(self.degree+1),self.degree)
        self.n=(n-6)*(self.degree+1);self.size=3*self.n
        self.limits=np.asarray(options['ordered_limits'])
        if self.limits.shape!=(3,3):raise ValueError('Coefficient, height derivative and angular derivative limits required')
        # Include all adjacent padded controls. The angular scalar variable is sin(phi)^2.
        ids=np.eye(self.n).reshape(n-6,self.degree+1,self.n)
        pad=np.pad(ids,((3,3),(0,0),(0,0)))
        denom=self.knots[6:-1]-self.knots[1:-6]
        DX=(5*np.diff(pad,axis=0)/denom[:,None,None]).reshape(-1,self.n)
        DA=self.degree*np.diff(pad,axis=1).reshape(-1,self.n)
        M=[];bound=[]
        for j in range(3):
            for mat,mx in zip((np.eye(self.n),DX,DA),self.limits[j]):
                sub=mat[np.any(mat!=0,axis=1)]
                M.append(np.pad(sub,((0,0),(j*self.n,(2-j)*self.n))))
                bound.extend([mx]*len(sub))
        self.M=np.vstack(M);self.bound=np.array(bound)
        rb,rs,ru=self.limits[0];tb,ts,tu=self.limits[1];db,ds,du=self.limits[2]
        self.phis=ts/(1-rb)+tb*rs/(1-rb)**2
        self.phiu=(2*tb+tu)/(1-rb)+tb*ru/(1-rb)**2
        self.jac=(1-ds)*(1-self.phiu)-du*self.phis
        if rb>=1 or ds>=1 or self.phiu>=1 or self.jac<=0:raise ValueError('The physical height and azimuth can reverse')
    def scalar_jets(self,z,u):
        s=(z[0]-self.lo)/self.span;inside=(s>=0)&(s<=1);t=np.clip(s,0,1)
        b=[self.bank(t,nu=k)*inside[:,None] for k in range(3)]
        y=np.sin(u)**2;yp=np.sin(2*u)[:,None];ypp=2*np.cos(2*u)[:,None]
        v=[self.angular(y),self.angular(y,nu=1)*yp,self.angular(y,nu=2)*yp**2+self.angular(y,nu=1)*ypp]
        def tensor(i,j):return np.einsum('ni,nj->ijn',b[i],v[j]).reshape(self.n,-1)
        a,as_,au,ass,asu,auu=[tensor(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        sx,su,sxx,sxu,suu=z[1:]/self.span
        return np.stack((a,as_*sx,as_*su+au,ass*sx*sx+as_*sxx,ass*sx*su+asu*sx+as_*sxu,
                         ass*su*su+2*asu*su+auu+as_*suu))
    def prepare(self,x,u):
        old=self.parent.out(x,u,self.control);r,z,er,et=cylindrical(old,u)
        b=self.scalar_jets(z,u);sine=np.zeros_like(r);sine[0]=np.sin(2*u);sine[2]=2*np.cos(2*u);sine[5]=-4*sine[0]
        rb=product(r[:,None,:],b);tb=product(sine[:,None,:],rb)
        return old,np.moveaxis(rb,1,0),np.moveaxis(tb,1,0),self.span*np.moveaxis(b,1,0),er,et
    def evaluate(self,part,c,der=False):
        old,rad,tan,vert,er,et=part
        a,b,d=c.reshape(3,self.n)
        f=old+cartesian(np.tensordot(a,rad,axes=1),er,et)+cartesian(np.tensordot(b,tan,axes=1),et,-er)
        f[:,:,2]+=np.tensordot(d,vert,axes=1)
        if not der:return f
        vs=np.zeros(vert.shape+(3,));vs[:,:,:,2]=vert
        return f,np.concatenate((cartesian(rad,er,et),cartesian(tan,et,-er),vs))
    def out(self,x,u,c):return self.evaluate(self.prepare(x,u),c)
    def certificate(self,c):
        ratio=float(np.max(abs(self.M@c)/self.bound))
        if ratio>1+1e-8:raise ValueError('The continuous derivative control bounds were crossed')
        return dict(maximum_control_ratio=ratio,normalized_world_jacobian_lower=float(self.jac),
                    fixed_open_lower_edge=float(self.lo),fixed_open_upper_edge=float(self.hi))

def height_speed(mark,c,prof,state):
    a,p=prof.read(mark.ts,state);F=mark.field(c)
    z=F[1:3,:,:,2]*np.stack((np.sqrt(a),1/p))[:,:,None]
    s=np.sum(z*z,axis=0);i,j=np.unravel_index(s.argmax(),s.shape)
    return dict(maximum=float(s[i,j]),at=[float(mark.ts[i]),float(mark.angles[j])])

def solve(c,site,mark,hard,k0,prof,state,stage):
    _,data=P.old.stats(site,c,hard,k0,True);f,g,rows,balls,rad=data
    n=len(c);nc=n+4;A=[];b=[]
    def add(v,j,family):
        a=np.zeros((len(v),nc));a[:,:n]=j
        if family is not None:a[:,n+family]=-1
        A.append(a);b.append(-np.asarray(v))
    v,j=zip(*rows);add(v,np.stack(j),0)
    if balls:
        v,j=zip(*balls);add(1+6*np.asarray(v),6*np.stack(j),1)
    fit=site.fit;B=np.pad(fit.M,((0,0),(0,4)));A.extend((B,-B));mc=fit.M@c
    b.extend((fit.bound-mc,fit.bound+mc))
    tr=P.diam.trust_rows(f,g,stage['trust'],stage['trust_rows'])
    tr=np.pad(tr,((0,0),(0,4)));A.extend((tr,-tr));b.extend((np.ones(len(tr)),np.ones(len(tr))))
    C=cone.MetricCone(mark,c,prof,state);ds=np.zeros(n);it=[];lim=stage['limit']
    for i in range(stage['exchanges']):
        planes,positive,_=C.cuts(ds,100 if i==0 else 32)
        for v,j in planes:add(v,j,2)
        add(positive[0],positive[1],None)
        z=C.D[:,2,:]+np.tensordot(ds,C.J[:,:,2,:],axes=1)
        norm2=np.einsum('si,si->s',z,z);ix=np.argsort(-norm2)[:65]
        j=2*np.einsum('si,nsi->sn',z[ix],C.J[:,ix,2,:]);add(norm2[ix]-j@ds,j,3)
        sol=linprog(np.r_[np.zeros(n),stage['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                    bounds=[(-lim,lim)]*n+[(0,None),(1,None),(0,None),(0,None)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        ds=sol.x[:n];_,_,check=C.cuts(ds,0)
        z=C.D[:,2,:]+np.tensordot(ds,C.J[:,:,2,:],axes=1);height=float(np.max(np.sum(z*z,axis=1)))
        excess=max(check['upper_gram_excess']-sol.x[-2],check['lower_gram_bound']-sol.x[-2],
                   -check['minimum_symmetric_stretch'],height-sol.x[-1])
        it.append(dict(rows=sum(map(len,b)),violation=float(excess),last_height=height,epigraph=sol.x[n:].tolist()))
        if excess<=2e-5:break
    jets,frac=P.diam.fit.trust(f,np.tensordot(ds,g,axes=1),stage['trust'])
    return ds*frac,dict(exchanges=it,certificate=fit.certificate(c+frac*ds),trust_scale=float(frac),jets=jets)
