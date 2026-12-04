"""Physical collar controls, an eliminated-radius fit and a worst-direction Cartesian shape step."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
import r938_vary_both_mirrors_and_all_three_fields_of_the_ordered_wide_cylindrical_annulus as old
import r938_read_the_pointwise_unique_horizontal_radius_and_its_actual_gradient_on_a_registered_wide_bridge as roots
from r938_register_the_two_wide_hard_rims_in_a_cylindrical_chart_with_controlled_azimuth_and_meridian_speed import ceiling


def root_summary(V):
    rows={}
    for key in ('local_best_metric','eliminated_metric','measured_window_violation','center_ball_incompatible','root_world_radius'):
        a=V[key];good=np.isfinite(a)
        if not np.any(good):rows[key]=None;continue
        idx=np.unravel_index(np.nanargmax(a),a.shape)
        rows[key]=dict(maximum=float(a[idx]),site=list(map(int,idx)),median=float(np.median(a[good])))
    rows['simple_sites']=int(V['simple'].sum());rows['total_sites']=int(V['simple'].size)
    return rows


class Collar(old.Layout):
    def __init__(self,graph,axes,hard,op,nx,nu,shift):
        super().__init__(graph,axes,hard,op,nx,nu,shift)
        offsets=np.array(op['rim_probe_fractions'])
        self.x=np.unique(np.r_[self.x,offsets,1-offsets])
        self.p=axes.at(self.x)[1][0,:,None];self.n=len(self.x)*len(self.u)
        self.v=axes.at(self.x)[1][1]
        count=graph.C.shape[1];self.controls=[]
        for field in range(3):
            rows=graph.active if field==0 else range(3,count-3)
            first=int(field==0)
            self.controls.extend((field,row,j) for row in rows for j in range(first,first+op['collar_modes']))
        self.B=5/graph.radius

    def root_proposal(self,C):
        g=self.graph;W=self.full(C)
        V=roots.read(W,self.p[:,0],self.v,g.lam,g.radius,self.op['root_eps'])
        ph,e,k=g.components(self.x,self.u,C)
        r=V['root_horizontal'];grad=V['root_gradient_sh_physical']
        eta=e[0];M,dM,_=ceiling(eta,g.radius,g.lam)
        rawgap=M-np.log(r);floor=self.op['root_log_radius_margin']
        newgap=np.maximum(rawgap,floor);w=np.where((rawgap>floor)&V['simple'],1.,0.)
        # Coordinates of the working spline are (s,phi); at constant phi, eta_s=e_s.
        rs=grad[...,1]*e[1];rp=grad[...,0]+grad[...,1]*e[2]
        K=np.log(newgap);Ks=(dM*e[1]-rs/r)/newgap;Kp=(dM*e[2]-rp/r)/newgap
        rows=[v for v in self.controls if v[0]==2];J=[]
        weights=(np.ones_like(r),w*self.op['root_slope_weight'][0],w*self.op['root_slope_weight'][1])
        def flatten(values):return np.concatenate([(a*b).ravel() for a,b in zip(values,weights,strict=True)])
        for _,i,j in rows:
            a=2*j*ph[0];co=np.cos(a);si=-2*j*np.sin(a);t=g.rad(self.x)[:,i,None];dt=g.rad(self.x,nu=1)[:,i,None]/g.L
            J.append(flatten((t*co,dt*co,t*si)))
        A=np.stack(J,axis=1);b=flatten((K-k[0],Ks-k[1],Kp-k[2]))
        scale=np.maximum(np.linalg.norm(A,axis=0),.01);a=A/scale
        z=np.linalg.solve(a.T@a+self.op['root_damping']*np.eye(len(rows)),a.T@b)/scale
        D=np.zeros_like(C)
        for col,v in zip(rows,z,strict=True):D[col]=v
        div=max(1.,np.max(abs(z))/self.op['root_coefficient_cap']);D/=div
        return D,dict(columns=len(rows),samples=self.n,root=root_summary(V),capped_at_ball=int(np.sum(rawgap<=floor)),
                      coefficient_trust_factor=float(div),squared_rhs=float(b@b),relative_linear_residual=float(np.linalg.norm(A@(z/div)-b)/max(1.,np.linalg.norm(b))))


def dot(a,b):return np.sum(a*b,axis=-1)


def quadratic(ray,forms):
    x,y=ray[...,0],ray[...,1]
    return forms[0]*x*x+2*forms[1]*x*y+forms[2]*y*y


def matrix(form):
    E,F,G=form
    return np.stack((np.stack((E,F),axis=-1),np.stack((F,G),axis=-1)),axis=-2)


def signed_rows(layout,W,delta,cuts):
    # Physical columns have the material u direction divided by common p for both I and II.
    P,T,U,A,H,D=W
    dP,dT,dU,dA,dH,dD=np.moveaxis(delta,0,1)
    p=layout.p;B=layout.B
    I,II,N,area,_,_,_,_=old.cart.geometry(W,p,B)
    im=matrix(I);bb=matrix(II)
    cross=np.cross(dU,T)+np.cross(U,dT)
    dN=(cross-N*dot(N,cross)[...,None])/area[...,None]
    dI=(2*dot(T,dT),(dot(T,dU)+dot(dT,U))/p,2*dot(U,dU)/p**2)
    dII=(dot(N,dA)+dot(dN,A),(dot(N,dH)+dot(dN,H))/p,(dot(N,dD)+dot(dN,D))/p**2)
    out=[]
    ev,Q=np.linalg.eigh(im)
    for idx,sg in [(0,-1.),(1,1.)]:
        out.append(('gram',sg*(ev[...,idx]-1.),sg*quadratic(Q[...,idx],dI)))
    chol=np.linalg.inv(np.linalg.cholesky(im));e,V=np.linalg.eigh(chol@bb@chol.swapaxes(-1,-2))
    rays=chol.swapaxes(-1,-2)@V
    for idx in range(2):
        ray=rays[...,idx];ev=e[...,idx]
        drv=(quadratic(ray,dII)-ev*quadratic(ray,dI))/B
        for sign in (1.,-1.):out.append(('curvature',sign*ev/B-1,sign*drv))
    pair,balls=cuts;a,b=pair[:,:2].astype(int).T;sa,sb,x,y=pair[:,2:].T;ix=np.arange(len(a))
    def rays_at(j,sg):
        val=I[0][ix,j]*x*x+2*sg*I[1][ix,j]*x*y+I[2][ix,j]*y*y
        dif=dI[0][:,ix,j]*x*x+2*sg*dI[1][:,ix,j]*x*y+dI[2][:,ix,j]*y*y
        return val,dif
    va,da=rays_at(a,sa);vb,db=rays_at(b,sb)
    out.append(('phase',np.log(vb/va),db/vb-da/va))
    pts,norms=layout.cloud(P,N);nn=layout.n
    def stack_der(i,jets):
        mask=i<nn*8
        ii=i[mask];m=jets.shape[0]
        y=np.zeros((m,len(i),3))
        y[:,mask]=jets.reshape(m,nn,3)[:,ii%nn]*layout.flips[ii//nn]
        return y
    for side,ii,jj in balls:
        d=pts[jj]-pts[ii];l=dot(d,d);s=2*side/B
        dd=stack_der(jj,dP)-stack_der(ii,dP);dn=stack_der(ii,dN)
        den=l+layout.op['chord_floor']**2;v=(s*dot(norms[ii],d)-l)/den
        w=(s*(dot(dn,d)+dot(norms[ii],dd))-(1+v)*2*dot(d,dd))/den
        out.append(('negative_ball' if side<0 else 'positive_ball',v,w))
    return out


GROUPS=('gram','curvature','phase','negative_ball','positive_ball')


def direction(layout,C):
    W,D=layout.full(C,True);cut=layout.choose(W);rows=signed_rows(layout,W,D,cut)
    n=len(D);ng=len(GROUPS);op=layout.op
    peaks=[max(0.,max(float(v.max()) for key,v,_ in rows if key==g)) for g in GROUPS]
    blocks=[];rhs=[]
    for name,v,jac in rows:
        # Include both curvature signs, all original material sites and the actual phase rays for every ring.
        j=GROUPS.index(name);v=v.ravel();a=csr_matrix(jac.reshape(n,-1).T)
        extra=csr_matrix((-np.ones(len(v)),(np.arange(len(v)),np.full(len(v),j))),shape=(len(v),ng))
        blocks.append(hstack((a,extra),format='csr'));rhs.append(-v)
    # Make all six actual Cartesian increments small at the working sites. A curved boundary
    # layer can change its large second derivative in proportion to its current value.
    for k,limit in enumerate(op['physical_absolute']):
        length=np.linalg.norm(W[k],axis=-1)
        bound=(limit+op['physical_relative'][k]*length)/np.sqrt(3.)
        fac=csr_matrix(D[:,k].reshape(n,-1).T)
        aug=hstack((fac,csr_matrix((fac.shape[0],ng))),format='csr')
        blocks.extend((aug,-aug));rhs.extend([np.repeat(bound.ravel(),3)]*2)
    c=np.r_[np.zeros(n),np.array(op['peak_weights'])/(1.+np.array(peaks))]
    result=linprog(c,A_ub=vstack(blocks,format='csr'),b_ub=np.concatenate(rhs),
                  bounds=[(-op['coefficient_box'],op['coefficient_box'])]*n+[(0,None)]*ng,
                  method='highs',options={'time_limit':op['lp_seconds']})
    rep=dict(status=int(result.status),message=str(result.message),columns=n,working_sites=layout.n,
             rows=int(sum(b.shape[0] for b in blocks)),initial_peaks=dict(zip(GROUPS,peaks,strict=True)))
    if not result.success:return None,rep
    v=result.x[:n];change=np.zeros_like(C)
    for idx,val in zip(layout.controls,v,strict=True):change[idx]=val
    sig=op['direction_check_scale']
    dw=np.einsum('i,ijsuk->jsuk',v,D,optimize=True)
    genuine=(layout.full(C+sig*change)-layout.full(C-sig*change))/(2*sig)
    rep.update(relative_direction_error=float(np.linalg.norm(genuine-dw)/max(1.,np.linalg.norm(dw))),
               predicted_peaks=dict(zip(GROUPS,result.x[n:].tolist(),strict=True)))
    return change,rep
