"""Enlarged isometric spindle disks, true hard tests, and convex body sections with successive local turning bounds."""
import numpy as np
from scipy.optimize import linprog
import r939_join_two_new_spindle_heights_to_the_widening_shoulders_by_multiple_convex_center_sections_with_independent_curvature_jumps as parent
cm=parent.cm
hard=parent.hard
PER=2*np.pi

class Pair(parent.Pair):
    def __init__(self,shoulder,t,settings):
        S,alpha,h0,h1,H0,H1=settings['cap']
        h=(1-t)*h0+t*h1
        H=(1-t)*H0+t*H1
        super().__init__(shoulder,S,alpha,t,h,H,settings['r'])
        self.lo+=.001
        self.hi-=.0023
        self.reserve=min(self.reserve,(self.left_limit-self.lo)*.45) if hasattr(self,'left_limit') else self.reserve-.001
        self.anchor.update(lower_cut=self.lo,upper_cut=self.hi,actual_hard_clearances=[.006,.0048],
                           smoothing_width=settings['smoothing'][1])
        if settings['smoothing'][1]>=.0048:raise ValueError('Smoothing crosses the preserved original upper material boundary')

class Section(parent.Sections):
    def fit_local(self,opt,mode):
        u=np.linspace(0,np.pi/2,opt['angles'])
        P,Q,F=self.rows(u)
        zz=self.z;n=self.free*self.ncol
        heights=[zz[j//2] if j%2==0 else (zz[j//2]+zz[j//2+1])/2 for j in range(2*self.nseg+1)]
        nrow=len(u);radius=(1-self.p.t)*opt['initial_bound']+self.p.t*opt['final_bound']
        slopes=[];acc=[]
        for k,L in enumerate(np.diff(zz)):
            E,M,V=F[0,2*k:2*k+3]
            slopes.append([2*(M-E)/L,2*(V-M)/L]);acc.append((slopes[-1][1]-slopes[-1][0])/L)
        c0=(Q[0]-P[0])/(zz[-1]-zz[0]);starts=[]
        for k in range(self.nseg):
            st=[]
            for q in (0,1):
                t=(zz[k+q]-zz[0])/(zz[-1]-zz[0])
                attainable=P[1]/np.hypot(1,P[1])+opt['turn']*(zz[k+q]-zz[0])
                v=np.clip(attainable,-.85,.93)
                # Give a widening direction its true initial positive-speed ramp.
                st.append(np.where(c0>P[1],np.minimum(c0*1.45,v/np.sqrt(1-v*v)),c0))
            starts.append(st)
        history=[]
        for iteration in range(opt['sequential']):
            A=[];b=[]
            def add(row,hi,group=None,factor=1.):
                row=np.atleast_2d(row);j=np.zeros((len(row),n+3));j[:,:n]=factor*row[:,:-1]
                if group is not None:j[:,n+group]=-1
                A.append(j);b.extend(np.broadcast_to(factor*(hi-row[:,-1]),len(row)))
            for j in range(1,2*self.nseg):
                t=(heights[j]-zz[0])/(zz[-1]-zz[0])
                bound=np.sqrt(max(1e-8,(radius-self.p.r)**2-heights[j]**2))
                add(F[0,j],bound,1,19.)
                add(-F[0,j],-.02);add(-F[2,j],-.001)
                q0=4*t*(1-t)
                target=(1-t)*P[0]+t*Q[0]+q0*(mode[0]*np.cos(u)**2+mode[1]*np.sin(u)**2)
                add(F[0,j],target,2);add(-F[0,j],-target,2)
            add(slopes[0][0],P[1]-.0025,0)
            add(-slopes[-1][1],-Q[1]-.0025,0)
            for k in range(1,self.nseg):add(slopes[k][0]-slopes[k-1][1],-.0025,0)
            for k,(s0,s1) in enumerate(slopes):
                # One affine minorant must work throughout a cell. The minimum of the
                # convex (1+p^2)^(3/2) on the interval of slopes is at the point nearest zero.
                a,b0=starts[k];lo=np.minimum(a,b0);hi=np.maximum(a,b0)
                v=np.where(lo>0,lo,np.minimum(hi,0.));g=np.hypot(1,v);dv=3*v*g
                for slope in (s0,s1):add(acc[k]-opt['turn']*dv[:,None]*slope,opt['turn']*(g**3-dv*v),0)
            lp=linprog(np.r_[np.full(n,2e-6),24.,27.,.70],A_ub=np.vstack(A),b_ub=np.array(b),
                       bounds=[(0.,6.)]*n+[(0.,None)]*3,method='highs')
            if not lp.success:raise ArithmeticError(lp.message)
            y=np.r_[lp.x[:n],1.];nexts=[[a@y,b@y] for a,b in slopes]
            history.append(dict(slack=lp.x[n:].tolist(),cost=lp.fun))
            starts=nexts
            self.coeff=lp.x[:n].reshape(self.free,self.ncol)
        return history

def axis_range(pair,axis,r):
    u=np.array([axis]);left=pair.raw.left.raw(pair.lower_material+0*u,u)
    right=pair.raw.right.intrinsic(0*u,u);direction=np.array([np.cos(axis),np.sin(axis),0.])
    D=(right[0]-left[0])[0];dz=D[2];dy=D@direction
    q0=left[1,0]@direction;q1=right[1,0]@direction
    def upper(a,b):
        if abs(a-b)>dz/r:return -100.
        peak=(a+b+dz/r)/2
        if peak>1:return None
        return r*(np.sqrt(max(0.,1-a*a))+np.sqrt(max(0.,1-b*b))-2*np.sqrt(max(0.,1-peak*peak)))
    rows=[upper(q0,q1),upper(-q0,-q1)]
    return dict(dz=dz,dy=dy,radial_cosine=[q0,q1],feasible_width=[None if rows[1] is None else -rows[1],rows[0]])

def cap_section_radius(pair):
    cap=pair.raw.right;S,h,b,H=cap.S,cap.h,cap.b,cap.H;r=pair.r
    w=pair.hi-(H-b);a=0.;c=np.pi/2
    for _ in range(61):
        m=(a+c)/2;d=np.sqrt(1-h*h*np.sin(m)**2)
        if b*np.cos(m)-r*d>w:a=m
        else:c=m
    eta=(a+c)/2
    # Exact support at the two extremal positive-axis candidates of the cap of centers.
    from scipy.special import ellipeinc
    x=S*ellipeinc(eta,h*h)-r*h*np.sin(eta)
    return dict(eta=eta,center_radius_plus_r=r+max(H-r,np.hypot(x,pair.hi)),
                physical_minimum_height=pair.hi+r*np.sqrt(1-h*h*np.sin(eta)**2)*w/(b-r),
                final_horizontal_disk=S*np.sin(cap.alpha),pole=H)

def hard_checks(pair,hardX,hardN):
    from scipy.spatial import cKDTree
    r=pair.r;cap=pair.raw.right
    # Disjoint retained sets use the two actual restoration planes, including all original material points.
    width=pair.anchor['smoothing_width'];m=(hardX[:,2]<.54)&(hardX[:,2]-r*hardN[:,2]<pair.lo-width)
    X=hardX[m];N=hardN[m]
    z,u=np.meshgrid(np.linspace(pair.hi+width,cap.H-r-.0001,33),PER*np.arange(257)/257,indexing='ij')
    z=z.ravel();u=u.ravel();C=cm.center.outer(pair.right.section(z,u),z,u,r)
    Y=np.r_[C['X'],[[0.,0.,cap.H]]];M=np.r_[C['N'],[[0.,0.,1.]]]
    depth=[]
    for A,B,U in ((X,Y,N),(Y,X,M)):
        tree=cKDTree(B)
        depth.append([float(r-tree.query(A+sg*r*U)[0].min()) for sg in (-1,1)])
    return X,N,Y,M,dict(hard_pair_depths=depth,cap=cap_section_radius(pair),lower_radius=np.linalg.norm(X,axis=1).max(),
                         two_meridian_displacements=[axis_range(pair,a,r) for a in (0.,np.pi/2)])
