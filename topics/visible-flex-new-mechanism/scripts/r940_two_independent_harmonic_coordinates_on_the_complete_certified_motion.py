"""Common harmonic coordinates of both caps of the certified eleven-footprint sphere."""
from r940_fit_three_coordinate_amplitudes_at_every_quarter_of_the_actual_complete_motion import *
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore


def conductivity(D,Y):
    u=D.N.L*Y[1];v=D.N.C*Y[2]
    dot=lambda a,b:np.sum(a*b,axis=0)
    a,b,c=dot(u,u),dot(u,v),dot(v,v)
    root=np.sqrt(a*c-b*b)
    return np.stack((c/root,-b/root,a/root))


class HarmonicGrid:
    def __init__(self,v,phi,A):
        self.v=v;self.phi=phi
        self.s=-np.log1p(-v);self.h=np.diff(self.s)[:,None];self.w=phi[1]-phi[0]
        nx,ny=A.shape[1:];inds=np.arange(nx*ny).reshape(nx,ny)
        self.active=np.array(inds[:,1:-1],copy=True).ravel()
        self.slices=[(slice(None,-1),slice(None,-1)),(slice(1,None),slice(None,-1)),
                     (slice(None,-1),slice(1,None)),(slice(1,None),slice(1,None))]
        L=[0.,1.];self.Q=np.zeros((3,4,4))
        for a in ((1-1/np.sqrt(3))/2,(1+1/np.sqrt(3))/2):
            for b in ((1-1/np.sqrt(3))/2,(1+1/np.sqrt(3))/2):
                ds=np.array([b-1,1-b,-b,b]);dt=np.array([a-1,-a,1-a,a])
                self.Q+=.25*np.array([np.outer(ds,ds),np.outer(ds,dt)+np.outer(dt,ds),np.outer(dt,dt)])
        E=self.element(A)
        rows=[];cols=[];data=[]
        for i,ki in enumerate(self.slices):
            for j,kj in enumerate(self.slices):
                rows.append(inds[ki].ravel());cols.append(inds[kj].ravel())
                data.append(E[...,i,j].ravel())
        K=sparse.coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(nx*ny,nx*ny)).tocsc()
        active=self.active
        self.solve=splu(K[active][:,active].tocsc()).solve
        theta=np.broadcast_to(phi,(nx,ny)).copy()
        theta.ravel()[active]-=self.solve((K@theta.ravel())[active])
        self.theta=theta
        self.radius_free=inds[1:-1].ravel()
        free=self.radius_free
        self.solve_radius=splu(K[free][:,free].tocsc()).solve
        radial=np.broadcast_to((self.s/self.s[-1])[:,None],theta.shape).copy()
        radial.ravel()[free]-=self.solve_radius((K@radial.ravel())[free])
        self.radius=radial
        self.reference=self.charts(theta,radial,E)

    def element(self,A):
        a,b,c=sum(A[(slice(None),*q)] for q in self.slices)/4.
        return np.einsum('axy,aij->xyij',np.stack((a*self.w/self.h,b,c*self.h/self.w)),self.Q)

    def apply(self,E,T):
        y=np.zeros_like(T)
        blocks=np.stack([T[q] for q in self.slices],axis=-1)
        vals=np.einsum('abij,abj->abi',E,blocks)
        for j,k in enumerate(self.slices): y[k]+=vals[...,j]
        return y

    def charts(self,T,radius,E):
        # The quarter cylinder has angle pi/2. Its unit condenser potential
        # carries this angular flux after multiplication by (pi/2)/capacity.
        capacity=float(np.sum(radius*self.apply(E,radius)))
        assert capacity>0.
        G=(np.pi/2)/capacity*radius
        dr=CubicSpline(self.s,T,axis=0)(self.s,1)
        dr[0]=0.
        dp=CubicSpline(self.phi,T,axis=1,bc_type='natural')(self.phi,1)
        gs=CubicSpline(self.s,G,axis=0)(self.s,1)
        z=np.zeros(len(self.s))
        gt=CubicSpline(self.phi,G,axis=1,bc_type=((1,z),(1,z)))(self.phi,1)
        return G,T,gs,gt,dr,dp

    def derivative_bounds(self,f,fr,ft,frt):
        hv=np.diff(self.v)[:,None]/3.
        ha=self.w/3.
        B=np.empty((4,4,len(self.v)-1,len(self.phi)-1))
        for i,iv in enumerate((slice(None,-1),slice(1,None))):
            for j,jv in enumerate((slice(None,-1),slice(1,None))):
                at=(iv,jv)
                dx=(1-2*i)*hv
                dy=(1-2*j)*ha
                a,b=3*i,3*j
                c,d=1+i,1+j
                B[a,b]=f[at]
                B[c,b]=f[at]+dx*fr[at]
                B[a,d]=f[at]+dy*ft[at]
                B[c,d]=f[at]+dx*fr[at]+dy*ft[at]+dx*dy*frt[at]
        # Final cutoff is one through v=.93 and zero above v=.96.
        return (float(np.max(abs(np.diff(B,axis=0)/hv)))+63.*float(np.max(abs(B))),
                float(np.max(abs(np.diff(B,axis=1)/ha))))

    def displacement(self,A):
        E=self.element(A);T=self.theta.copy();steps=[]
        for _ in range(3):
            update=self.solve(self.apply(E,T).ravel()[self.active])
            steps.append(float(np.max(abs(update))))
            T.ravel()[self.active]-=update
        radial=self.radius.copy()
        for _ in range(3):
            residual=self.apply(E,radial).ravel()[self.radius_free]
            radial.ravel()[self.radius_free]-=self.solve_radius(residual)
        G,T,gs,gt,ts,tt=self.charts(T,radial,E)
        dG=G-self.reference[0];dt=T-self.reference[1]
        det=gs*tt-gt*ts
        assert det.min()>0.
        ds=(-tt*dG+gt*dt)/det
        da=(ts*dG-gs*dt)/det
        dv=-(1.-self.v[:,None])*np.expm1(-ds)
        chi,_=cutoff(self.v)
        dv*=chi[:,None];da*=chi[:,None]
        dv[0]=0.;da[:,0]=0.;da[:,-1]=0.
        z=np.zeros(dv.shape[1]);k=np.zeros(dv.shape[0])
        drv=CubicSpline(self.v,dv,axis=0,bc_type=((2,z),(1,z)))(self.v,1)
        dth=CubicSpline(self.phi,dv,axis=1,bc_type=((1,k),(1,k)))(self.phi,1)
        arv=CubicSpline(self.v,da,axis=0,bc_type=((1,z),(1,z)))(self.v,1)
        ath=CubicSpline(self.phi,da,axis=1,bc_type='natural')(self.phi,1)
        cross_r=CubicSpline(self.phi,drv,axis=1,bc_type=((1,k),(1,k)))(self.phi,1)
        cross_a=CubicSpline(self.phi,arv,axis=1,bc_type='natural')(self.phi,1)
        row1=self.derivative_bounds(dv,drv,dth,cross_r)
        row2=self.derivative_bounds(da,arv,ath,cross_a)
        maxrow=max(sum(row1),sum(row2))
        zeta=np.clip((self.v-.93)/.03,0,1)
        scale=(1-10*zeta**3+15*zeta**4-6*zeta**5)[:,None]
        slope=(-30*zeta**2*(1-zeta)**2/.03)[:,None]
        return (scale*dv,scale*da,scale*drv+slope*dv,scale*dth,
                scale*arv+slope*da,scale*ath),steps,float(det.min()),maxrow


def herm(x):
    return (1-3*x*x+2*x*x*x,3*x*x-2*x*x*x),(x*(1-x)**2,x*x*(x-1))


def moved(D,Y,q,fraction):
    v,theta=D.N.v,D.N.phi;u=1.-v[:,None];C=D.N.C;L=D.N.L
    dv,da,rr,rt,ar,at=[fraction*z for z in q]
    rv=v[:,None]+dv;ra=theta[None,:]+da
    assert rv.min()>=-1.e-12 and rv.max()<=v[-1]+1.e-12
    assert ra.min()>=-1.e-12 and ra.max()<=theta[-1]+1.e-12
    i=np.clip(np.searchsorted(v,rv,side='right')-1,0,len(v)-2)
    j=np.clip(np.searchsorted(theta,ra,side='right')-1,0,len(theta)-2)
    hr=v[i+1]-v[i];ha=theta[j+1]-theta[j]
    R,VR=herm((rv-v[i])/hr);A,VA=herm((ra-theta[j])/ha)
    values=np.array([Y[1],u*Y[2]])
    dr=np.array([L*Y[3],L*u*Y[4]])
    dt=np.array([C*u*Y[4],C*u*u*Y[5]])
    val=np.zeros_like(values)
    # Bicubic Hermite interpolation of the two actual tangent vectors uses
    # their supplied pure first partials. The unsupplied mixed partial is set to zero.
    for l in (0,1):
        for k in (0,1):
            a,b=i+l,j+k
            val+=R[l]*A[k]*values[:,:,a,b]+hr*VR[l]*A[k]*dr[:,:,a,b]+ha*R[l]*VA[k]*dt[:,:,a,b]
    straight=values+dr*dv+dt*da
    difference=np.max(abs(val-straight))
    U=val[0]*(1+rr)+(C/L)*val[1]*ar
    V=(val[1]*(1+at)+(L/C)*val[0]*rt)/u
    det=(1+rr)*(1+at)-rt*ar
    return np.moveaxis(U,0,-1),np.moveaxis(V,0,-1),float(difference),float(det.min())


def main():
    cfg,af=[json.loads(Path(a).read_text()) for a in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for f in sys.argv[3:6]:plan.extend(json.loads(Path(f).read_text()))
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    x=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
    records=restore()
    assert len(records)==11 and sum(map(len,records.values()))==68
    az=int(sys.argv[6]);rad=2 if az<120 else 3
    D=Domain(setup,setup.sites,az,rad);V=basis(D,old,False)
    for _,_,mid,_ in position_stream(D,V,plan,x,records,1):pass
    grid=HarmonicGrid(D.N.v,D.N.phi,conductivity(D,mid))
    n=len(D.N.phi)//2+1
    U,Z=[np.moveaxis(mid[k][:,:,:n],0,-1) for k in (1,2)]
    dot=lambda a,b:(a*b).sum(-1)
    e=np.sqrt(dot(U,U));b=dot(U,Z)/e;d=np.sqrt(dot(Z,Z)-b*b)
    amounts=[0.,.03,.12,.35,1.,-.05]
    banks=[np.lib.format.open_memmap('iso-'+str(i)+'.npy',mode='w+',dtype='float32',
                      shape=(286,3,len(D.N.v),n)) for i in range(len(amounts))]
    extremes=np.zeros(5);smallest=np.ones(2)*np.inf
    for j,(_,_,Y,_) in enumerate(position_stream(D,V,plan,x,records,2)):
        q,steps,m,rbound=grid.displacement(conductivity(D,Y))
        extremes[4]=max(extremes[4],rbound)
        extremes[:3]=np.maximum(extremes[:3],[np.max(abs(q[0])),np.max(abs(q[1])),steps[-1]])
        smallest[1]=min(smallest[1],m)
        for k,amt in enumerate(amounts):
            U,Z,rem,jac=moved(D,Y,q,amt)
            extremes[3]=max(extremes[3],rem)
            smallest[0]=min(smallest[0],jac)
            for side in (0,1):banks[k][2*j+side]=whitened(U,Z,e,b,d,side,n)
    assert j==142
    angles,W=stress_matrix(16);result={}
    for k,amt in enumerate(amounts):
        banks[k].flush();result[str(amt)]=all_tangent_price(banks[k],angles,W,.004)
        result[str(amt)]['trace_half_range_ppm']=float(np.max(np.ptp(banks[k][:,0],axis=0))/2.)
        result[str(amt)]['largest_shear_from_middle_ppm']=float(np.max(np.hypot(banks[k][:,1],banks[k][:,2])))
        print('ACTUAL_CONFORMAL_GAUGE_TEST',amt,result[str(amt)],flush=True)
    result.update(max_radius_shift=float(extremes[0]),max_angle_shift=float(extremes[1]),
                  max_third_elliptic_correction=float(extremes[2]),max_tangent_interpolation_difference=float(extremes[3]),
                  all_cell_row_norm_bound=float(extremes[4]),min_material_jacobian=float(smallest[0]),min_chart_jacobian=float(smallest[1]))
    print('INDEPENDENT_HARMONIC_CHARTS',az,rad,extremes,smallest,flush=True)
    Path('harmonic-gauge-check.json').write_text(json.dumps(result,default=float))
if __name__=='__main__':main()
