"""Close two independently turning plane meridians first and select their shared positive radial metric."""
from math import comb
import numpy as np
from scipy.optimize import brentq, linprog
from scipy.special import beta
from scipy.spatial.transform import Rotation
import r938_close_two_real_polar_meridians_under_their_compatible_gauss_curvatures_and_registered_quarter_frames as prior

paid = prior.paid
d = prior.d
norm = prior.norm

def gauss(order):
    t,w=np.polynomial.legendre.leggauss(order)
    return (1+t)/2,w/2

class Curve:
    def __init__(self,nodes,angle,B):
        self.nodes=np.asarray(nodes)
        self.angle=angle
        self.B=B
    def heading(self,y):
        return .5*self.angle*y*(3-y*y)
    def turn(self,y):
        return 1.5*self.angle*(1-y)*(1+y)
    def speed(self,y,b):
        return self.turn(y)/self.B+prior.curve_basis(y,self.nodes)@b
    def integrals(self,y,b,order):
        y=np.atleast_1d(y);p=np.unique(np.r_[self.nodes,y])
        t,w=gauss(order);dx=np.diff(p)
        v=p[:-1,None]+dx[:,None]*t;th=self.heading(v)
        speed=self.speed(v.ravel(),b).reshape(v.shape)
        a=(speed*dx[:,None]*w)[:,:,None]*np.stack((np.ones_like(th),np.cos(th),np.sin(th)),axis=2)
        primitive=np.vstack((np.zeros(3),np.cumsum(np.sum(a,axis=1),axis=0)))
        return primitive[np.searchsorted(p,y)]
    def moments(self,order):
        t,w=gauss(order);dx=np.diff(self.nodes);y=self.nodes[:-1,None]+dx[:,None]*t
        weight=(dx[:,None]*w).ravel();z=y.ravel();th=self.heading(z)
        D=weight*np.array([np.ones(len(z)),np.cos(th),np.sin(th)])
        return D@prior.curve_basis(z,self.nodes),D@(self.turn(z)/self.B)
    def invert(self,x,b,R):
        # Exact polynomial arclength primitive on every speed interval.
        nodes=self.nodes
        s=self.integrals(nodes,b,5)[:,0]
        def one(want):
            if want<=0:return 0.
            if want>=s[-1]-2e-13:return 1.
            i=np.clip(np.searchsorted(s,want)-1,0,len(nodes)-2);lo=nodes[i];hi=nodes[i+1];width=hi-lo
            def residual(z):
                u=(z-lo)/width
                base=self.angle*(z-lo)*(3-z*z-z*lo-lo*lo)/(2*self.B)
                extra=(z-lo)*b[i]+width*(b[i+1]-b[i])*(u**3-u**4/2)
                return s[i]+base+extra-want
            return brentq(residual,lo,hi,xtol=5e-15)
        return np.array([one(v*R) for v in x])
    def tail_average(self,y,b):
        # Integrate toward 1 to avoid cancellation next to the common flat rim.
        p=np.unique(np.r_[self.nodes,y]);t,w=gauss(4);h=np.diff(p)
        z=p[:-1,None]+h[:,None]*t;v=self.speed(z.ravel(),b).reshape(z.shape)
        tail=np.r_[np.cumsum((h*(v@w))[::-1])[::-1],0.]
        i=np.searchsorted(p,y);out=np.full(len(y),b[-1],dtype=float)
        np.divide(tail[i],1-y,out=out,where=y<1)
        return out

def close_pair(curves,R,positions,ell,setup,order):
    q=len(curves[0].nodes);width=2*q+2
    rows=[];targets=[]
    def row():return np.zeros(width)
    for i,C in enumerate(curves):
        M,v=C.moments(order);k=i*q
        for a,target in zip(M,np.r_[R,positions[i]]-v):
            z=row();z[k:k+q]=a;rows.append(z);targets.append(target)
        z=row();z[k]=1;z[k+1]=-1;rows.append(z);targets.append(0.)
    z=row();ratio=np.sqrt(curves[1].angle*ell[1]/(curves[0].angle*ell[0]));z[2*q-1]=1;z[q-1]=-ratio
    rows.append(z);targets.append(0.)
    inequalities=[];rhs=[]
    for i,C in enumerate(curves):
        k=i*q;h=np.diff(C.nodes)
        for j,x in enumerate(C.nodes):
            z=row();z[k+j]=1;z[-2]=-1;inequalities.append(z);rhs.append(-C.turn(x)/C.B)
        for j in range(q-1):
            for sign in (-1,1):
                z=row();z[k+j]=-sign;z[k+j+1]=sign;z[-1]=-h[j]
                inequalities.append(z);rhs.append(0.)
    costs=np.zeros(width);costs[-2:]=[1.,setup['roughness']]
    low=setup['excess_speed_floor']
    bounds=[(low,None)]*(2*q)+[(0,None),(0,None)]
    for i,value in enumerate(setup['minimum_terminal_speeds']):
        bounds[(i+1)*q-1]=(max(low,value),None)
    result=linprog(costs,A_ub=inequalities,b_ub=rhs,A_eq=rows,b_eq=targets,bounds=bounds,method='highs')
    if not result.success:return None,dict(success=False,message=result.message)
    b=result.x[:2*q].reshape(2,q).copy()
    # These interior controls have pairwise disjoint supports. Their exact columns are
    # integrals of (1,cos theta,sin theta) on three ordered arcs shorter than pi.
    pivots=[q//5,q//2,4*q//5]
    fix=[]
    for i,C in enumerate(curves):
        M,v=C.moments(order+9);target=np.r_[R,positions[i]]
        correction=np.linalg.solve(M[:,pivots],target-v-M@b[i]);b[i,pivots]+=correction
        fix.append(dict(pivots=pivots,determinant=float(np.linalg.det(M[:,pivots])),correction=correction,
            new_terminal_residual=C.integrals([1.],b[i],order+15)[0]-target))
    if min(b.ravel())<=0:raise ValueError('A moment correction exhausted the positive excess speed')
    return b,dict(success=True,objective=float(result.fun),speed_cap=result.x[-2],slope_cap=result.x[-1],
        minimum_excess_speed=float(b.min()),terminal_ratio=ratio,moment_fixes=fix)

def bern(q,z):
    return np.stack([comb(q,j)*z**j*(1-z)**(q-j) for j in range(q+1)],axis=-1)
def clock_matrices(q,x):
    t,w=gauss(q+3);X=x[:,None]
    B=bern(q,x*x)
    D=x[:,None]**2*np.einsum('i,kij->kj',w*(1-t)*t,bern(q,(X*t)**2))
    V=x[:,None]**2*np.einsum('i,kij->kj',w*t,bern(q,(X*t)**2))
    return B,D,V
def measures(curves,b,R,x,order):
    curves_data=[]
    for C,controls in zip(curves,b):
        y=C.invert(x,controls,R);p=C.integrals(y,controls,order)
        curves_data.append(dict(y=y,theta=C.heading(y),n=C.turn(y)/C.speed(y,controls),
            v=C.speed(y,controls),tail=C.tail_average(y,controls),position=p[:,1:]))
    return curves_data
def clock_program(q,R,Pj,vj,curves,b,ell,B,grid,order):
    x=np.unique(np.r_[0.,grid,1.]);curvature,D,_=clock_matrices(q,x)
    data=measures(curves,b,R,x,order);n0=data[0]['n'][0]*data[1]['n'][0]
    nlast=3*curves[0].angle/b[0,-1]**2
    # K/n after cancelling its common simple zero at the hard shoulder.
    Kbar=bern(q-1,x*x)*q/(q-np.arange(q));Kbar=np.pad(Kbar,((0,0),(0,1)))
    blocks=[];right=[]
    for C,a in zip(curves,data):
        fac=(1+x)*a['v']*a['tail']/(1.5*C.angle*(1+a['y'])*R**3)
        # scaled excess in curvature units; the LP upper-bounds (ell-B)*d.
        blocks.append(fac[:,None]*Kbar+B*D);right.extend(np.full(len(x),B))
    # K and p remain within a physical envelope even when the mirror inequalities need slack.
    blocks.append(curvature+B*B*R**2*D);right.extend(np.full(len(x),B*B*R**2))
    A=np.concatenate(blocks);slack=np.r_[-np.ones(2*len(x)),np.zeros(len(x))]
    moments=np.array([.5*comb(q,j)*beta(j+1.5,q-j+1.) for j in range(q+1)])
    eq=np.vstack((np.ones(q+1),moments));bounds=[(0,None)]*(q+1)+[(0,None)]
    for i,val in [(0,R**2*n0),(q-1,nlast*ell[0]*R**2*Pj/(2*q)),(q,0.)]:
        bounds[i]=(val,val)
    res=linprog(np.r_[np.zeros(q+1),1.],A_ub=np.column_stack((A,slack)),b_ub=right,
        A_eq=np.column_stack((eq,np.zeros(2))),b_eq=[2*(q+1)*(1+vj),vj+Pj/R],bounds=bounds,method='highs')
    if not res.success:return None,dict(success=False,message=res.message,polar_K=n0,terminal_coeff=bounds[q-1][0])
    k=res.x[:-1];return k,dict(success=True,scaled_shape_slack=res.x[-1],polar_K=n0,terminal_coeff=k[-2],
        radius_moments=eq@k-[2*(q+1)*(1+vj),vj+Pj/R],minimum_k=float(min(k)))

def quarter(x,P,v,K,angle,pos,B):
    Q=np.pi/2;dx=np.column_stack((-pos[:,0,0],pos[:,1,0],pos[:,0,1]-pos[:,1,1]))[1:]
    a=(B+K[1:]/B)/2;d=(B-K[1:]/B)/2;P=P[1:];v=v[1:];s=np.sin(angle[1:]);c=np.cos(angle[1:])
    dn=np.column_stack((-s[:,0],s[:,1],c[:,1]-c[:,0]));dt=np.column_stack((c[:,0],-c[:,1],s[:,1]-s[:,0]))
    cols=np.stack((dn-a[:,None]*dx,dt+(v/P)[:,None]*dx),axis=2)
    body=np.column_stack((0*P,P*a,v));nu=norm(body)
    R=Rotation.from_rotvec(-Q*body).as_matrix();perp=np.cross(body,[1.,0.,0.])/nu[:,None]
    def U(q):
        t=np.atleast_1d(q)[None,:];a=nu[:,None]*t
        return (t*np.sinc(a/np.pi))[:,:,None]*[1.,0.,0.]+(.5*t*t*nu[:,None]*np.sinc(a/(2*np.pi))**2)[:,:,None]*perp[:,None,:]
    t,w=gauss(32);nodes=U(Q*t);mean=np.einsum('j,ijk->ik',w,nodes);std=np.sqrt(np.einsum('j,ijk,ijk->i',w,nodes-mean[:,None],nodes-mean[:,None]))
    F=[]
    for i,(er,et) in enumerate(((np.array([1.,0.,0.]),[0,1.,0]),(np.array([0,1.,0]),[-1.,0,0]))):
        ez=np.array([0.,0.,1.]);N=s[:,i,None]*er+c[:,i,None]*ez;T=-c[:,i,None]*er+s[:,i,None]*ez
        F.append(np.stack((np.broadcast_to(et,N.shape),T,N),axis=2))
    G=F[1]@R;A=G-F[0];p=(dx/P[:,None]-np.einsum('ijk,ik->ij',G,U(Q)[:,0])+np.einsum('ijk,ik->ij',A,mean))/std[:,None]
    total=np.concatenate((A,p[:,:,None]),axis=2);mid=np.mean(angle[1:],axis=1);diff=(angle[1:,1]-angle[1:,0])/2
    dot=(Q/2*np.sinc(Q*nu/(2*np.pi))*(np.sin(mid)*P*a+np.cos(mid)*v)+np.cos(diff)*np.cos(Q*nu/2))/np.sqrt(2.)
    return np.stack((norm(dx)/(Q*P)-1,np.linalg.svd(cols,compute_uv=False)[:,0]/(Q*P)-d,
        (np.cos(Q*P*d/2)-dot)/np.maximum(P**2,.001),np.linalg.svd(total,compute_uv=False)[:,0]/(Q*P)-d))

def read_pair(curves,b,R,k,H,F,B,ell_hard,x,order,cloud):
    dta=measures(curves,b,R,x,order);q=len(k)-1;M,D,V=clock_matrices(q,x);a=1-D@k;P=R*x*a;v=1-V@k
    if min(a)<=0:raise ValueError('Nonpositive radius during whole-profile read')
    K=M@k/(R*R*a);theta=np.stack([s['theta'] for s in dta],axis=1);pos=np.stack([s['position'] for s in dta],axis=1);n=np.stack([s['n'] for s in dta],axis=1)
    kt=bern(q-1,x*x)@(q*k[:-1]/(q-np.arange(q)))
    ell=np.stack([(1+x)*kt*s['v']*s['tail']/(a*1.5*C.angle*(1+s['y'])*R**3) for s,C in zip(dta,curves)],axis=1)
    four=quarter(x,P,v,K,theta,pos,B);ss=np.sin(theta);cc=np.cos(theta)
    r=pos[:,:,0];z=H-pos[:,:,1];h=r*ss+(z-F.O[2])*cc;fr=r*cc-(z-F.O[2])*ss
    arrays=dict(x=x,rho=R*x,P=P,P_rho=v,K=K,theta=theta,position=pos,n=n,ell=ell,
        f=(r*r+(z-F.O[2])**2)/2,f_rho=fr,f_rhorho=1-h*n,f_uu=P[:,None]**2*(1-h*ell)-P[:,None]*v[:,None]*fr,
        quarter_excess=four,shape_support=h)
    X=[[0,0,H]];N=[[0,0,1]]
    for j in range(2):
        er=np.eye(3)[j];ez=np.eye(3)[2]
        for sign in (-1,1):
            X.extend(sign*r[1:,j,None]*er+z[1:,j,None]*ez);N.extend(sign*ss[1:,j,None]*er+cc[1:,j,None]*ez)
    X=np.vstack((X,cloud[0]));N=np.vstack((N,cloud[1]));mirror=np.array([1.,1.,-1.]);X=np.vstack((X,X*mirror));N=np.vstack((N,N*mirror))
    ball=d.old.spatial.balls(X,N,H/5,24)
    return arrays,dict(shape_minimum=[n.min(axis=0),ell.min(axis=0)],shape_maximum=[n.max(axis=0),ell.max(axis=0)],
        shape_peak_x=[x[np.argmax(ell,axis=0)],x[np.argmax(n,axis=0)]],polar_gauss_residual=K[0]-n[0,0]*n[0,1],
        actual_rim_ell_residual=ell[-1]-ell_hard,maximum_Gauss_product_residual=float(np.max(abs(K[:,None]-n*ell))),
        measured_quarter_max=four.max(axis=1),quarter_peak_x=x[1:][four.argmax(axis=1)],minimum_support=float(h.min()),sampled_balls=ball,
        ball_test_radius=H/5,source_axis_ends=pos[-1],radius_end=[P[-1],v[-1]],maximum_K=float(K.max()))

def unconstrained_clock_moments(curves,b,R,Pj,vj,Bphysical,sub):
    # Exact dyadic speed controls; rescale the two integrated lengths exactly to the same R.
    # The end comparison uses only concavity, the two prescribed radius moments, and K/n <= B.
    from fractions import Fraction as Rat
    from bisect import bisect_right
    Q=lambda z:Rat.from_float(float(z))
    R,P,v,B=map(Q,(R,Pj,vj,Bphysical))
    if v<0:raise ValueError('An outward turn at the shoulder is required for this tangent bound')
    keys=[];rates=[]
    for C,coeff in zip(curves,b):
        th,Bgen=Q(C.angle),Q(C.B);nodes=list(map(Q,C.nodes));cs=list(map(Q,coeff))
        s=[Rat(0)];cap=[]
        for j,(a,e) in enumerate(zip(nodes,nodes[1:])):
            h=e-a
            for loc in range(sub):
                l=Rat(loc,sub);r=Rat(loc+1,sub);y=a+h*l;z=a+h*r
                ss=lambda t: t*t*(3-2*t)
                integ=lambda t: t**3-t**4/2
                speedmin=min(cs[j]+(cs[j+1]-cs[j])*ss(l),cs[j]+(cs[j+1]-cs[j])*ss(r))
                theta=3*th*(1-y*y)/2
                cap.append(theta/(theta/Bgen+speedmin))
                s.append(s[-1]+th*(z-y)*(3-y*y-y*z-z*z)/(2*Bgen)+h*((r-l)*cs[j]+(cs[j+1]-cs[j])*(integ(r)-integ(l))))
        length=s[-1];keys.append([x/length for x in s]);rates.append([x*length for x in cap])
    edges=sorted(set(keys[0]+keys[1]));cells=[];den=2**64
    for l,r in zip(edges,edges[1:]):
        active=[bisect_right(nodes,l)-1 for nodes in keys]
        bound=B*min(R*r,P+v*R*(1-l))*min(rates[j][i] for j,i in enumerate(active))
        cells.append((l,r,Rat(-(-bound.numerator*den//bound.denominator),den)))
    def weight(l,r,m,c):
        if m==0:return r-l
        aa,bb=m*(l-c),m*(r-c)
        if aa<=0 and bb<=0:return 0
        if aa>=0 and bb>=0:return (aa+bb)*(r-l)/2
        return max(aa,bb)**2/2
    candidates=[(0,Rat(0))]+[(m,Rat(j,64)) for j in range(65) for m in (-1,1)]
    found=None
    for m,c in candidates:
        moment=(1+v if not m else m*((P/R+v)-c*(1+v)))
        total=0
        for l,r,bound in cells:
            val=bound*weight(l,r,m,c)
            if val:total+=-(-val.numerator*den//val.denominator)
        excess=moment-Rat(total,den)
        if found is None or excess>found[0]:found=(excess,m,c,moment,Rat(total,den))
    gap,m,c,required,allowed=found
    return dict(normalized_equal_physical_lengths=True,curvature_bound=float(B),cells=len(cells),test_weights=len(candidates),
        maximum_strict_defect_lower=float(gap),exact_positive=bool(gap>0),weight=[m,str(c)],required_moment=str(required),
        interval_integrated_upper=str(allowed),exact_defect_fraction=str(gap),
        convention='For m=0 the weight is constant one; otherwise it is m(x-c). The upper integral charges only its positive part.')
