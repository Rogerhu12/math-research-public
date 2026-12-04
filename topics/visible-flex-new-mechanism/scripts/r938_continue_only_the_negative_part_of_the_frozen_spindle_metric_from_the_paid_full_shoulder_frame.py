"""Continue only new material past the saved relief shoulder, on the same fixed compatible metric."""
from fractions import Fraction as F
import numpy as np
import r938_develop_the_full_relief_waist_in_fixed_turning_labels_and_a_rising_negative_curvature as relief
import r938_bound_the_gaussian_curvature_and_tilted_geodesic_gates_of_a_new_exact_spindle_clock as gate

def negative_prefix(M,knobs,parts,limit):
    # Use precisely the directed enclosures that belong to these exact rational radial cells.
    d=M.edges[-1]*F(M.operator['endpoint_fraction']);end=M.edges[-1]
    edges=sorted(set(M.edges+[end*F(k) for k in M.operator['clock_knots']]+[d,end-d]))
    rows=gate.clocks(M,knobs,parts);stops=[];start=F(0)
    for l,r in zip(edges[:-1],edges[1:],strict=True):stops.extend([l+(r-l)*F(i,parts) for i in range(1,parts+1)])
    if len(stops)!=len(rows):raise ValueError('The directed curvature boxes and material labels differ')
    for x,(_,p,K) in zip(stops,rows,strict=True):
        if not K<0:return min(start,limit),dict(last_negative=str(start),next_bound=str(x),first_uncertain_K=str(K))
        start=x
        if x>=limit:return limit,dict(last_negative=str(x),next_bound=None,first_uncertain_K=None)
    return min(start,limit),dict(last_negative=str(start),next_bound=None,first_uncertain_K=None)


class NewClock:
    def __init__(self,M,knobs):self.M,self.k=M,knobs
    def data(self,t):
        P,v,a=self.M.values(np.array([t]));lam,prime=self.M.speed(np.array([t]),self.k)
        p=float(P[0]);q1=float(v[0]/lam[0]);q2=float((a[0]*lam[0]-v[0]*prime[0])/lam[0]**3)
        if q2<=0:raise ArithmeticError('New negative sector ends at this evaluation')
        return p,q1,q2,np.sqrt(q2/p)
    def speed(self,t):
        return float(self.M.speed(np.array([t]),self.k)[0][0])


class Outside(relief.Evolution):
    def __init__(self,clock,old,n):
        N=len(old['theta']);stride=N//n
        if stride*n!=N or n%4:raise ValueError('Must preserve the original turning labels')
        self.clock=clock;self.n=n;self.theta=old['theta'][::stride].copy();self.u=old['u'][::stride].copy()
        self.rho=old['rho'][::stride].copy();self.rhot=old['rhot'][::stride].copy()
        self.f=np.fft.rfftfreq(n,1/n);self.filter=(self.f<=n//3).astype(float)
        self.state=old['state'][:,::stride].copy();self.body=old['body'][:,::stride].copy()
        # Preserve the two independent physical shapes ell=1/(p C), m=Y/(p² C).
        # The tiny numerical p discrepancy is transferred into their coordinate coefficients.
        v=clock.data(0.)[1];prior=old['v']
        physical_C=(self.rho/np.sqrt(1-(self.rho*prior)**2)+self.state[0])*old['p']/clock.data(0.)[0]
        self.state[0]=physical_C-self.rho/np.sqrt(1-(self.rho*v)**2)
        self.state[1]*=clock.data(0.)[0]/old['p']
        self.steps=0;self.rejections=0;self.max_cfl=0.;self.max_speed=0.
    def rhs(self,t,fields,frame):
        first,second,speed=super().rhs(t,fields,frame);lam=self.clock.speed(t)
        return lam*first,lam*second,lam*speed
    def station(self,t):
        jets,sh,report=self.quantities(t)
        lam,prime=self.clock.M.speed(np.array([t]),self.clock.k);lam=float(lam[0]);prime=float(prime[0])
        primary=np.stack((jets[0],lam*jets[1],lam**2*jets[3]+prime*jets[1]))
        cf=np.fft.rfft(primary,axis=1,norm='forward');sym=np.zeros_like(cf)
        sym[:,1::2,0]=cf[:,1::2,0].real;sym[:,1::2,1]=1j*cf[:,1::2,1].imag;sym[:,::2,2]=cf[:,::2,2].real
        tables=[];k=self.f.copy()
        for j in range(3):
            mult=(1j*k)**j
            if j%2:mult[-1]=0.
            tables.append(np.fft.irfft(sym*mult[None,:,None],n=self.n,axis=1,norm='forward'))
        return np.stack(tables,axis=1),report


def basis_jet(z,step):
    # h00,h10,h20 and the three right-end cardinal functions.
    z=np.asarray(z);step=np.asarray(step)
    fixed=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]])
    out=np.empty((len(z),3,2,3))
    for side in (0,1):
        y=z if side==0 else 1-z;sg=1 if side==0 else -1
        for k in range(3):
            a=fixed[k]
            for d in range(3):
                v=np.polynomial.polynomial.polyval(y,a)
                out[:,d,side,k]=v*step**(k-d)*sg**(d+k)
                a=a[1:]*np.arange(1,len(a))
    return out


def angles(wa,U):
    # Monotone angle inversion in bounded batches, always in the original material coordinate.
    out=[]
    for us in np.array_split(np.mod(U,2*np.pi),max(1,int(np.ceil(len(U)/240)))):
        q=np.floor(us/(np.pi/2)).astype(int)
        h=np.where(q%2,(q+1)*np.pi/2-us,us-q*np.pi/2)
        lo=np.zeros_like(h);hi=np.full_like(h,np.pi/2);a=h.copy()
        for _ in range(64):
            delta=wa.quarter(a)[:,0]-h;bad=abs(delta)>2e-14
            if not bad.any():break
            lo=np.where(bad&(delta<0),a,lo);hi=np.where(bad&(delta>0),a,hi)
            t=a-delta/wa.radius(a)[0];a=np.where(bad,np.where((lo<t)&(t<hi),t,(lo+hi)/2),a)
        th=np.where(q%2,(q+1)*np.pi/2-a,q*np.pi/2+a)
        if np.max(abs(wa.evaluate(th)[0]-us))>2e-12:raise ArithmeticError('Turning-angle inverse changed the original label')
        out.append(th)
    return np.concatenate(out)


def read(t,u,rings,mesh,wa):
    if not len(t):return np.empty((6,0,3))
    theta=angles(wa,u);rho,rt=wa.radius(theta);nr,_,_,nt,_=rings.shape
    ri=np.searchsorted(mesh[1:],t,side='right').clip(0,nr-2);h=mesh[ri+1]-mesh[ri]
    it=(theta*nt/(2*np.pi)).astype(int)%nt;z=(theta*nt/(2*np.pi))%1.
    R=basis_jet((t-mesh[ri])/h,h);A=basis_jet(z,np.full(len(t),2*np.pi/nt))
    vals=np.zeros((3,3,len(t),3))
    for ss in (0,1):
        for jj in (0,1):
            # At each original angular and radial knot use the three-by-three jet
            # of one Cartesian position. Every evaluated derivative belongs to its biquintic interpolant.
            V=rings[ri+ss,:,:,((it+jj)%nt),:]
            vals+=np.einsum('nix,njy,nxyc->ijnc',R[:,:,ss],A[:,:,jj],V,optimize=True)
    return np.stack((vals[0,0],vals[1,0],vals[0,1]/rho[:,None],vals[2,0],
        vals[1,1]/rho[:,None],vals[0,2]/rho[:,None]**2-vals[0,1]*(rt/rho**3)[:,None]))


def develop(M,k,old,cut,field_shapes,op,store):
    wa=relief.Waist(op['waist'],op['angular_integration_order']);clock=NewClock(M,k)
    state=None;history=[]
    # Add the exact metric cell boundaries; never step across a splice fourth derivative.
    cn=float(cut);mesh=np.unique(np.r_[np.linspace(0,cn,op['stations']),M.t[(M.t>0)&(M.t<cn)],
        M.L*M.shape[(M.L*M.shape>0)&(M.L*M.shape<cn)], [a for a in (M.width,M.L-M.width) if 0<a<cn]])
    for n,h in op['levels']:
        evo=Outside(clock,old,n);rows=[];stats=[];last=0.
        for i,t in enumerate(mesh):
            if i:evo.advance(last,t,h,op['cfl'])
            tab,readout=evo.station(t);rows.append(tab);stats.append(readout);last=t
        ring=np.stack(rows);del rows
        worlds=[]
        for S,U in field_shapes:
            use=(S<=cn+1e-15);W=read(np.clip(S[use],0.,cn),U[use],ring,mesh,wa);worlds.append((use,W))
        delta=None if state is None else [np.max(np.linalg.norm(w-older[1],axis=-1),axis=1).tolist()
            for (mask,w),older in zip(worlds,state,strict=True)]
        history.append(dict(angles=n,stations=len(mesh),steps=int(evo.steps),cfl=float(evo.max_cfl),
            maximum_raw_Gram=float(max(d['gram'] for d in stats)),maximum_raw_k=float(max(d['k'] for d in stats)),
            end=stats[-1],change_from_coarse=delta));store(history,worlds)
        state=worlds
    return state,history
