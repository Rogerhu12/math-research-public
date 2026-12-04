"""Move the entire registered polar cap by rigid motion and search the full hard phase costs and the realized intervening curves."""
import numpy as np
from scipy.stats import qmc
from scipy.spatial.distance import cdist
from fractions import Fraction as Q
from flint import arb
import r938_select_a_new_wide_rotational_lapse_that_pays_every_registered_hard_rim_phase_on_the_complete_sphere as phase
from r938_restore_the_earlier_wide_donor_collars_on_true_common_height_and_azimuth_rays import product
a=phase.a
gate=phase.gate

def weights(z,z0,z1,kind):
    D=z1-z0;x=np.clip((z-z0)/D,0,1);inside=((z>=z0)&(z<=z1))
    if kind==0:return x**3*(10-15*x+6*x*x),30*x**2*(1-x)**2/D,60*x*(1-x)*(1-2*x)/D**2
    y=x*(1-x);yp=1-2*x
    return 64*y**3,192*y*y*yp/D,384*(y*yp*yp-y*y)/D**2*inside

def turn_jet(W,z0,z1,c):
    shape=W.shape;X=W.reshape(6,-1,3);z=X[:,:,2]
    w,p,pp=weights(z[0],z0,z1,0);v,q,qq=weights(z[0],z0,z1,1)
    def pull(f,d,dd):
        B=[f,d*z[1],d*z[2]]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):B.append(d*z[k]+dd*z[i]*z[j])
        return np.array(B)
    ang=c[0]*w;C=np.exp(1j*ang);wa=pull(w,p,pp);vb=pull(v,q,qq)
    e=pull(C,1j*c[0]*p*C,(1j*c[0]*pp-(c[0]*p)**2)*C)
    xy=product(e,X[:,:,0]+1j*X[:,:,1])+wa*(c[1]+1j*c[2])+vb*(c[4]+1j*c[5])
    return np.stack((xy.real,xy.imag,z+c[3]*wa),axis=-1).reshape(shape)

def map_points(X,z0,z1,c):
    z=X[...,2];w=weights(z,z0,z1,0)[0];v=weights(z,z0,z1,1)[0]
    q=(X[...,0]+1j*X[...,1])*np.exp(1j*c[0]*w)+w*(c[1]+1j*c[2])+v*(c[4]+1j*c[5])
    return np.stack((q.real,q.imag,z+c[3]*w),axis=-1)

def chord_length(world,r):
    cost=np.zeros(len(world[0]))
    for a,b in zip(world,world[1:]):
        d=cdist(a,b)/(2*r);v=np.where(d<1,2*r*np.arcsin(np.minimum(d,1)),np.inf)
        cost=(cost[:,None]+v).min(axis=0)
    return float(cost.min())

def hard_support(A,N,B,M,ids,r):
    A=A[None];N=N[None];b=B[ids];m=M[ids];d=b-A;dist=np.linalg.norm(d,axis=-1);e=d/dist[...,None]
    ni=np.einsum('lui,lui->lu',e,np.broadcast_to(N,d.shape));mi=(e*m).sum(axis=-1)
    # A second available supporting direction tilts toward the nearest hard-plane normal.
    g=N*ni[...,None]+m*mi[...,None];g-=e*(e*g).sum(axis=-1)[...,None]
    best=dist.copy()
    for w in (e,e+.25*g,e+.52*g):
        v=w/np.linalg.norm(w,axis=-1)[...,None]
        al=np.arcsin(np.clip(abs((v*N).sum(axis=-1)),0,1));be=np.arcsin(np.clip(abs((v*m).sum(axis=-1)),0,1))
        # Both actual half-paths are at least half the spatial chord. Angular charges may saturate earlier.
        def f(t):
            l=np.minimum(.5*dist/r,t)
            return r*(l-np.sin(t)+np.sin(t-l))
        best=np.maximum(best,(v*d).sum(axis=-1)+f(al)+f(be))
    return best.max(axis=1)

def propose(W,X,N,Y,M,clocks,bounds,cap,levels,z0,z1,opts):
    count=len(X);offsets=np.arange(count);idx=(offsets[:,None]+offsets)%count
    U=np.vstack([p[1] for p in clocks]);Ls=np.array([v[0] for v in clocks])
    rng=qmc.Sobol(7,scramble=True,seed=opts['seed']);t=rng.random_base2(opts['power'])
    span=np.array(bounds);data=t*(span[:,1]-span[:,0])+span[:,0];pool=[]
    for k,(yaw,dx,dy,dz,tx,ty,fp) in enumerate(data):
        c=np.array([yaw,dx,dy,dz,tx,ty]);b=int(np.rint(fp*count))%count
        H=cap[1]+dz
        if H<=0 or 1+min(0.,dz)*1.875/(z1-z0)<.22:continue
        C,S=np.cos(yaw),np.sin(yaw);Rot=np.array([[C,-S,0],[S,C,0],[0,0,1]])
        XX=Y@Rot.T+c[1:4];NN=M@Rot.T
        lower=hard_support(X,N,XX,NN,idx,H/5)
        world=map_points(W,z0,z1,c);Rm=abs(world).max()
        r=H/5;length=chord_length(world[levels],r)
        if not np.isfinite(length):continue
        # beta is the change of the upper material argument. For a fixed registered offset, the physical target is that offset plus beta.
        goal=lower[(np.arange(count)+b)%count]
        hard=(goal[None,:]-U).max(axis=1)
        radial=np.linalg.norm(world,axis=-1).max()
        cost=2.15*np.maximum(0.,hard)+2.35*np.maximum(0.,Ls-length)+3.4*max(0.,radial-1.54)+.026*abs(yaw)+.025*np.linalg.norm(c[4:])
        ix=np.argmin(cost)
        pool.append(dict(index=k,c=c.tolist(),phase_index=b,clock=int(ix),L=float(Ls[ix]),score=float(cost[ix]),hard_deficit=float(hard[ix]),
                         longest_allowed_by_path=length,upper_radius=float(radial),weak_same_phase_lower=float(goal[0])))
    pool.sort(key=lambda y:y['score']);chosen=[]
    for row in pool:
        if all(np.linalg.norm(np.array(row['c'])-np.array(v['c']))>.23 for v in chosen):
            chosen.append(row)
            if len(chosen)==opts['winners']:break
    return chosen,len(pool)

def registered_envelope(A,original,cap,pose,old_shift,beta_index,hi,M):
    angle=a(float(pose[0]));dy=list(map(lambda y:a(float(y)),pose[1:4]));cs=angle.cos();sn=angle.sin()
    def rotate(v):return [cs*v[0]-sn*v[1],sn*v[0]+cs*v[1],v[2]]
    shift=rotate([a(float(v)) for v in old_shift]);dy=[x+y for x,y in zip(dy,shift)]
    # Translate after rotating the centered raw disk. beta_index registers complete original material turns.
    tops=[]
    for i in range(M):
        x,n=original[(i+beta_index)%M];y=rotate(x)
        tops.append(([p+q for p,q in zip(y,dy)],rotate(n)))
    S,H,cut,h,axis,L=cap;S,H,cut,h,L=map(a,(S,H,cut,h,L))
    theta=cut+(1-a(hi))*L/S;s=theta.sin();cs=theta.cos();d=(1-h*h*s*s).sqrt()
    delta=arb.pi()/M;dx=S*s*delta
    da=s*((1/(h*cs))**2+(h/d)**2).sqrt()*delta
    # All reported geometric upper bounds use the more demanding curvature
    # cap 1/.32 and also apply to the previous reach test with cap 10/(2H).
    B=a(Q(25,8));q=10**8;steps=128;angle=arb.pi()/(2*steps)
    # Every conversion to fixed-point is biased by an entire unit after the
    # floating approximation. Values are < 10^10 here, well inside 53 bits.
    def up(x):
        val=float(x.upper())*q
        if not abs(val)<1e10:raise ValueError('Fixed-point range exceeded')
        return int(np.ceil(val))+1
    def angle_index(sine,error):
        v=min(arb(1),abs(sine).upper());u=(v.asin()+error)/angle
        return min(steps,int(np.ceil(float(u.upper())))+1)
    cos=np.array([up((angle*k).cos()) for k in range(steps)],dtype=np.int64)
    f=np.array([up((k*angle-(k*angle).sin())/B) for k in range(steps+1)],dtype=np.int64)
    shifts=np.arange(1,steps+1)
    bound=[];origins=[]
    for k in range(M//2+1):
        dri=[];nr=[];mr=[];inflate=[]
        # Both signs and absolute angles. Native binary Fourier data need no assumed exact reflection.
        for sign in ({1,-1} if 0<k<M//2 else {1}):
            for j,(x,n,rx,rn) in enumerate(A):
                y,m=tops[(j+sign*k)%M];D=[b-a0 for a0,b in zip(x,y)];d0=gate.norm(D)
                if not d0>0:raise ValueError('Coincident hard reference centers')
                u=[b/d0 for b in D];dri.append(up(d0));inflate.append(up(rx+dx))
                nr.append(angle_index(gate.dot(u,n),rn));mr.append(angle_index(gate.dot(u,m),da))
        di=np.array(dri,dtype=np.int64)
        if di.max()>5*q:raise ValueError('Support bound outside fixed-point product range')
        # psi in [0,pi/2]; for later psi the chord projection is nonpositive.
        # Integer numerators <= (5q+1)(q+2); int64 accumulates without overflow.
        costs=(di[:,None]*cos[None,:]+q-1)//q
        costs+=f[np.minimum(steps,np.asarray(nr)[:,None]+shifts)]
        costs+=f[np.minimum(steps,np.asarray(mr)[:,None]+shifts)]
        upper=np.asarray(inflate)+np.maximum(costs.max(axis=1),2*f[-1])
        arg=int(upper.argmax());bound.append(int(upper[arg]));origins.append(arg%M)
    return bound,q,dict(angle_cells=M,pair_cells=M*M,support_direction_bins=steps,
        max_lower_displacement=str(max(x[2].upper() for x in A)),max_lower_normal_angle=str(max(x[3].upper() for x in A)),
        max_upper_displacement=str(dx.upper()),max_upper_normal_angle=str(da.upper()),charge_curvature_upper='25/8',
        worst_lower_center_by_offset=origins)

