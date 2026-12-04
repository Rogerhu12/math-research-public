"""One restored physical polar disk, its registered axis traces, and smooth Cartesian variations."""
import numpy as np
from scipy.interpolate import BPoly, BSpline, make_interp_spline
from r938_fit_a_whole_regular_positive_core_and_free_transition_to_the_registered_relief_shoulder import (
    World, ORD, TAU, norm, measures, archive)
from r938_enclose_the_original_short_polar_clock_and_restore_full_mirrored_cut_rows_of_the_same_shoulder import (
    SourceBank, CutShoulder)
from r938_select_one_regular_pole_and_two_true_mirror_meridians_from_an_entire_registered_waist_rim import (
    Receiver, Axes)

ALPHA=np.pi/2
HAF=np.pi/4


def body_metrics(values,profile,sg,H,B):
    """All five physical freedoms enter both frame columns and the world displacement."""
    th0,r0,z0,th1,r1,z1=values.T;p,v,acc=profile.T
    K=-acc/p
    t0=np.column_stack((np.sin(th0),0*p,np.cos(th0)));n0=np.column_stack((np.cos(th0),0*p,-np.sin(th0)))
    t1=np.column_stack((0*p,np.sin(th1),np.cos(th1)));n1=np.column_stack((0*p,np.cos(th1),-np.sin(th1)))
    e0=np.zeros_like(t0);e0[:,1]=1;e1=np.zeros_like(t0);e1[:,0]=-1
    F0=np.stack((e0,t0,n0),axis=-1);F1=np.stack((e1,t1,n1),axis=-1);D=np.column_stack((-r0,r1,z1-z0))
    d=(th1-th0)/2;m=(th1+th0)/2
    q=np.column_stack((np.cos(d),np.sin(d),np.cos(m),-np.sin(m)))/np.sqrt(2)
    def norm(x):return np.linalg.norm(x,axis=1)
    def spec(a):return np.linalg.svd(a,compute_uv=False)[:,0]
    def two(a,b):return spec(np.stack((a,b),axis=-1))
    vals={'chord':norm(D)/(ALPHA*p)-1,'axis0_sphere':np.hypot(r0,z0)/H-1,'axis1_sphere':np.hypot(r1,z1)/H-1,
        'axis0_radius':.005-r0,'axis1_radius':.005-r1}
    res=t1-t0-(v/p)[:,None]*D
    dcur=(B-K/B)/2
    if np.min(dcur)<=0:raise ValueError('The frozen material exceeds the curvature budget')
    vals['unconditional_two_columns']=two((n1-n0)/B,res/dcur[:,None])/(ALPHA*p)-1
    for label,sign in (('general',0.),('positive',sg)):
        c=sign*(B+K/B)/2
        b=p*dcur if label=='positive' else p*B
        pc=p*c;eta=np.hypot(pc,v);x=HAF*eta;S=np.sinc(x/np.pi)
        sh=HAF*S;ch=HAF**2*np.sinc(x/(2*np.pi))**2/2
        b0=HAF**2*(1/6-x*x/120+x**4/5040)
        np.divide(1-S,eta**2,out=b0,where=x>.01)
        rho=np.sqrt(b0*(1+S));omega=np.zeros((len(p),3,3))
        omega[:,0,1]=v;omega[:,1,0]=-v;omega[:,0,2]=-pc;omega[:,2,0]=pc
        I=np.eye(3)+ch[:,None,None]*(omega@omega)
        A=F1@(I-sh[:,None,None]*omega)-F0@(I+sh[:,None,None]*omega)
        delta=D-p[:,None]*(sh[:,None]*(e0+e1)+ch[:,None]*(v[:,None]*(t1-t0)-pc[:,None]*(n1-n0)))
        k=b0[:,None]*omega[:,:,0]
        J=np.concatenate((A,((delta+p[:,None]*np.einsum('nij,nj->ni',A,k))/(p*rho)[:,None])[:,:,None]),axis=2)
        qdot=q[:,0]*np.cos(x)-sh*(q[:,2]*pc+q[:,3]*v)
        add={'joint':spec(J)-ALPHA*b,'signed_spin':np.where(HAF*b<np.pi,np.cos(HAF*b)-qdot,-1.)}
        if label=='positive':
            add['two_columns']=two(n1-n0+c[:,None]*D,res)/(ALPHA*p*dcur)-1
        for key,row in add.items():vals[label+'_'+key]=np.where((K>0)&(sg!=0),row,-1.) if label=='positive' else row
    return vals



def axis_gate(axis,data,H,B):
    r=axis.r[1:];p,v,K=axis.g.geometry(r)
    val=[]
    for i in (0,1):
        val.extend([ALPHA+data['theta'][1:,i],data['radial'][1:,i],H-data['drop'][1:,i]])
    obs=body_metrics(np.stack(val,axis=1),np.stack((p,v,-p*K),axis=1),np.ones_like(p),H,B)
    # The working diameter envelope is 1.25, independently of the chosen polar height.
    # Neither an arbitrary minimum clearance from the axis nor B(H) is a necessary condition.
    rows={k:a for k,a in obs.items() if 'radius' not in k and 'sphere' not in k}
    result={}
    for k,a in rows.items():
        i=int(np.argmax(a));result[k]=dict(excess=a[i],r=r[i],p=p[i],K=K[i])
    return dict(upper_curvature=B,rows=result,max_excess=max(x['excess'] for x in result.values()))


def recover_world(cfg,parent,prior,profile,doc):
    bank=SourceBank(cfg,parent)
    sh=CutShoulder(bank,float(profile['cut']),cfg['input_highest_original_mode'])
    w=World.__new__(World);w.sh=sh;w.g=Receiver(sh,profile['metric']);w.height=float(profile['height'])
    if int(profile['cut_row'])!=sh.i or not np.array_equal(profile['full_native_H_Q_spectrum'],sh.spect):
        raise ValueError('The registered cut row or its full spectrum changed')
    w.q1,w.qx1,_=w.g.jet(1.)
    with np.load(prior/'whole-1.npz',allow_pickle=False) as f:
        w.r=f['r_knots'];w.u=f['u_knots'];w.nworld=len(w.u)
        w.raw=BPoly(f['raw_bernstein'],w.r);w.width=float(f['clamp_width'])
        w.hw=BPoly.from_derivatives([1-w.width,1.],[[np.zeros(3)]*3,list(np.eye(3))])
        if float(f['pole_height'])!=w.height or not np.array_equal(f['target_q_polynomial'],w.g.co):
            raise ValueError('Restored polar position has different reference or height')
        ri=np.arange(0,len(f['held_r']),19);ui=np.arange(0,len(f['held_u']),17)
        r=f['held_r'][ri];u=f['held_u'][ui]
        W=w.jets(r,u);_,G,_,kap=measures(W,w.g.geometry(r)[0],f['held_s'][ri],u)
        errors=[np.max(abs(W[0]-f['xyz'][ri][:,ui])),np.max(abs(G-f['gram'][ri][:,ui])),
                np.max(abs(kap-f['principal'][ri][:,ui]))]
        doc['restored_parent_xyz_gram_kappa_errors']=errors
        if max(errors)>2e-8:raise ValueError('Cannot reproduce the archived actual fine Cartesian map')
    return w


def refine_small_endpoint_error(w,axis,y):
    # The five old constraints allowed a common height. Here the previously selected height is fixed.
    hist=[]
    for i in range(5):
        f=axis.read(y);res=np.r_[f['res'][:4],f['h']-w.height]
        hist.append(float(np.max(abs(res))))
        if hist[-1]<2e-13:break
        J=np.r_[f['jac'][:4],f['dh']]
        step=np.linalg.lstsq(J,-res,rcond=1e-12)[0]
        if max(abs(step))>.035:break
        y=y+step
    return y,axis.read(y),hist


class AxisTraces:
    """Two finite C2 meridians. The angular cardinal projection is applied at every radius."""
    def __init__(self,w,r,data):
        self.w=w;self.r=np.asarray(r);g=w.g
        p,v,K=g.geometry(r);q,qx,_=g.jet(r*r);theta=data['theta']
        h=w.height-data['drop'];cs=np.cos(theta);sn=np.sin(theta)
        self.layouts=[(np.array([1,3,5]),1.,[(0,0),(1,1),(0,2)]),
                      (np.array([1,3,5]),-1j,[(1,0),(0,1),(1,2)]),
                      (np.array([0,2,4,6]),1.,[(0,0),(1,0),(0,2),(1,2)])]
        self.parts=[];self.inv=[];self.targets=[];self.projection=[]
        raw=w.raw_or_clamped(np.array([0.,1.]),np.array([0.,ALPHA]))
        q0=float(q[0]);n0,n1=data['n'][0]
        for dim,(modes,phase,sel) in enumerate(self.layouts):
            M=np.array([(phase*(1j*modes)**j*np.exp(1j*modes*a*ALPHA)).real for a,j in sel])
            self.inv.append(np.linalg.inv(M))
            vals=[];first=[];second=[]
            for a,j in sel:
                er=np.eye(3)[a];eu=np.array([0.,1.,0.]) if a==0 else np.array([-1.,0.,0.])
                T=cs[:,a,None]*er-sn[:,a,None]*[0.,0.,1.]
                N=-sn[:,a,None]*er-cs[:,a,None]*[0.,0.,1.]
                if j==0:
                    val=data['radial'][:,a]*er[dim]+h[:,a]*(dim==2)
                    d=T[:,dim]/q
                    dd=(data['n'][:,a]*N[:,dim]-2*r*q*qx*d)/q**2
                elif j==1:
                    val=p*eu[dim];d=v/q*eu[dim]
                    dd=(-p*K-2*r*qx*v)*eu[dim]/q**2
                else:
                    val=-p*v*T[:,dim]+p*p*data['ell'][:,a]*N[:,dim]
                    smooth=make_interp_spline(r,val,k=5)
                    d=smooth(r,nu=1);dd=smooth(r,nu=2)
                val=val.copy();d=d.copy();dd=dd.copy()
                # Regular Cartesian Taylor jet at the pole, shared by the two axes.
                ang=a*ALPHA
                ejet=((1j)**j*np.exp(1j*ang))
                d0=np.array([ejet.real,ejet.imag,0.])[dim]/q0
                h0=(-.5*(n0+n1)*(j==0)-.5*(n0-n1)*((2j)**j*np.exp(2j*ang)).real)/q0**2
                at0=[w.height*int(j==0 and dim==2),d0,h0*int(dim==2)]
                donor=raw[:,j,1,a,dim]
                self.projection.append([float(abs(x[-1]-y)) for x,y in zip([val,d,dd],donor)])
                for x,c,b in zip((val,d,dd),at0,donor):x[0]=c;x[-1]=b
                vals.append(val);first.append(d);second.append(dd)
            J=np.stack((np.array(vals).T,np.array(first).T,np.array(second).T),axis=1)
            self.targets.append(BPoly.from_derivatives(r,list(J)))

    def delta(self,r,u):
        axes=self.w.raw_or_clamped(r,np.array([0.,ALPHA]))
        out=np.zeros((3,3,len(r),len(u),3))
        for dim,(modes,phase,sel) in enumerate(self.layouts):
            for i in range(3):
                have=np.stack([axes[i,j,:,a,dim] for a,j in sel],axis=1)
                co=(self.targets[dim](r,nu=i)-have)@self.inv[dim].T
                for j in range(3):
                    osc=(phase*(1j*modes[:,None])**j*np.exp(1j*modes[:,None]*u)).real
                    out[i,j,:,:,dim]=co@osc
        return out


def physical_parts(a,g,r):
    q,qx,_=g.jet(r*r);shape=(len(r),)+(1,)*(a[0,0].ndim-1)
    q=q.reshape(shape);b=(2*r*qx).reshape(shape)
    return np.array([a[0,0],-q*a[1,0],a[0,1],q*q*a[2,0]+q*b*a[1,0],-q*a[1,1],a[0,2]])


class CompatiblePole:
    """One hard Cartesian quadratic Taylor jet on the same round central metric."""
    def __init__(self,w):
        U=np.array([0.,np.pi/4,np.pi/2])
        P=w.jets(np.array([0.]),U)
        h=P[3,0,:,2]
        self.q0=float(w.g.jet(0.)[0]);self.K=float(w.g.geometry(np.array([0.]))[2][0])
        # The inherited Cartesian first jet is the unit horizontal tangent frame.
        self.old=np.array([[h[0],h[1]-.5*(h[0]+h[2])],[h[1]-.5*(h[0]+h[2]),h[2]]])
        if np.linalg.eigvalsh(self.old)[-1]>=0 or self.K<=0:
            raise ValueError('The old oriented polar shape is outside the recorded definite branch')
        new=self.old.diagonal()*np.sqrt(self.K/(self.old[0,0]*self.old[1,1]))
        self.new=np.diag(new)
        d=self.new-self.old
        self.c=np.array([.5*(d[0,0]+d[1,1]),.5*(d[0,0]-d[1,1]),d[0,1]])/(2*self.q0**2)
        self.cut=BPoly.from_derivatives([0.,.09,.36,1.],
                     [[1.,0.,0.],[1.,0.,0.],[0.,0.,0.],[0.,0.,0.]])

    def add(self,f,r,u):
        w=self.cut(r);dw=self.cut(r,nu=1);dd=self.cut(r,nu=2)
        rr=(r*r*w,2*r*w+r*r*dw,2*w+4*r*dw+r*r*dd)
        z,ac,bs=self.c;c=np.cos(2*u);s=np.sin(2*u)
        angle=(z+ac*c+bs*s,-2*ac*s+2*bs*c,-4*ac*c-4*bs*s)
        for i in range(3):
            for j in range(3):f[i,j,:,:,2]+=rr[i][:,None]*angle[j]


class Field:
    def __init__(self,w,cfg,traces):
        self.w=w;self.g=w.g;self.traces=traces;self.sh=w.sh;self.height=w.height
        self.polar=CompatiblePole(w) if traces is None else None
        knots=np.r_[[0.]*4,cfg['free_radial_breaks'],[1.]*4]
        self.sp=BSpline(knots,np.eye(len(knots)-4),3)
        self.nr=self.sp.c.shape[1]-6;self.nm=cfg['free_angular_count']
        self.n=self.nr*self.nm*3

    def base(self,r,u):
        f=self.w.raw_or_clamped(r,u)
        if self.traces is not None:f+=self.traces.delta(r,u)
        else:self.polar.add(f,r,u)
        return physical_parts(f,self.g,r)

    def factors(self,r,u):
        q,qx,_=self.g.jet(r*r);rd=[self.sp(r,nu=j)[:,3:-3] for j in range(3)]
        rad=[rd[0],-q[:,None]*rd[1],q[:,None]**2*rd[2]+(2*r*q*qx)[:,None]*rd[1]]
        s=np.sin(2*u);c=np.cos(2*u)
        W=[s**4,8*s**3*c,48*s*s*c*c-16*s**4] if self.traces else [1.,0.,0.]
        ang=[]
        for dim in range(3):
            m=2*np.arange(self.nm)+(dim<2)
            h=(-1j if dim==1 else 1.)*np.exp(1j*u[:,None]*m)
            a=[(h*(1j*m)**j).real for j in range(3)]
            ang.append([W[0]*a[0].T,W[0]*a[1].T+W[1]*a[0].T,
                        W[0]*a[2].T+2*W[1]*a[1].T+W[2]*a[0].T])
        return rad,ang

    def apply(self,base,factors,z):
        out=base.copy();R,A=factors
        for idx,(i,j) in enumerate(ORD):
            for d,C in enumerate(z.reshape(3,self.nr,self.nm)):
                out[idx,...,d]+=R[i]@C@A[d][j]
        return out

    def jets(self,r,u,z):
        return self.apply(self.base(r,u),self.factors(r,u),z)
