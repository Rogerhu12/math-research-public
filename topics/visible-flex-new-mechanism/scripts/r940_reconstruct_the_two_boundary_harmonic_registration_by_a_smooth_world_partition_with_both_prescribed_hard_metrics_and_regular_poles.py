"""Recover a smooth map on the physical carrier from the saved harmonic registration.

Every local function is an explicit quadratic polynomial in ambient coordinates.
Their compact weights are C4. The two genuine intrinsic hard charts enter through
independent C2 cutoffs and are preserved on open sets.
"""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
from scipy.special import ellipeinc
from scipy.spatial import cKDTree

cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
data=Path(sys.argv[3])
world=np.load(next(data.rglob(cfg["world_file"])))
ref=np.load(next(data.rglob("positive-angular-area-chart-with-both-exact-hard-cores-and-the-complete-soft-mask.npz")))
welded=np.load(next(data.rglob("complete-physical-harmonic-two-boundary-welded-sphere-vertices.npz")))
Wfull=world["world_six_global_rows"]
mid=(len(Wfull)-1)//2;W=Wfull[mid:]
nr,nu=W.shape[:2];P=float(world["period"]);sigma=2*np.pi/P
Qtarget=welded["Q_vertex"];target=Qtarget[:-2].reshape(-1,nu,3)[mid:].reshape(-1,3)
xyz=W[:,:,0].reshape(-1,3);normal=world["world_normal"][mid:].reshape(-1,3)
hard=world["hard_region"][mid:]
c=float(json.loads(str(welded["report"]))["modulus_c"])
R=float(world["spindle_R"]);aspect=float(world["spindle_a"])/R
wall=world["upper_wall_y"];sc=1.08+float(world["negative_full_width"])
s=world["material_s"]
pc=float(ref["cap_plane_radius"])
faces=world["F"]
tri=world["V"][faces]
area=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
mass=np.bincount(faces.ravel(),weights=np.repeat(area/6,3),minlength=len(Qtarget))[:-2].reshape(-1,nu)[mid:].ravel()
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def norm(a):return np.linalg.norm(a,axis=-1)

# Scalar second-order material jets in (s,v), in native F order.
class J:
    def __init__(self,*v):
        self.v=np.stack(np.broadcast_arrays(*(list(v)+[0.]*(6-len(v)))),axis=-1)
    @classmethod
    def arr(cls,x):
        a=object.__new__(cls);a.v=x;return a
    def __add__(self,o):
        o=jj(o);return J.arr(self.v+o.v)
    __radd__=__add__
    def __neg__(self):return J.arr(-self.v)
    def __sub__(self,o):return self+(-jj(o))
    def __rsub__(self,o):return jj(o)-self
    def __mul__(self,o):
        o=jj(o);a,b=np.broadcast_arrays(self.v,o.v)
        z=a*b[...,0,None]+b*a[...,0,None];z[...,0]=a[...,0]*b[...,0]
        z[...,3]+=2*a[...,1]*b[...,1];z[...,4]+=a[...,1]*b[...,2]+a[...,2]*b[...,1];z[...,5]+=2*a[...,2]*b[...,2]
        return J.arr(z)
    __rmul__=__mul__
    def chain(self,value,d,h):
        a=self.v;z=a*d[...,None];z[...,0]=value
        z[...,3]+=h*a[...,1]**2;z[...,4]+=h*a[...,1]*a[...,2];z[...,5]+=h*a[...,2]**2
        return J.arr(z)
    def inv(self):
        x=1/self.v[...,0];return self.chain(x,-x*x,2*x**3)
    def __truediv__(self,o):return self*jj(o).inv()
    def __rtruediv__(self,o):return jj(o)*self.inv()
    def sin(self):
        x=self.v[...,0];return self.chain(np.sin(x),np.cos(x),-np.sin(x))
    def cos(self):
        x=self.v[...,0];return self.chain(np.cos(x),-np.sin(x),-np.cos(x))
    def asin(self):
        x=self.v[...,0];d=(1-x*x)**-.5;return self.chain(np.arcsin(x),d,x*d**3)
    def sqrt(self):
        z=np.sqrt(self.v[...,0]);return self.chain(z,.5/z,-.25/z**3)
def jj(x):return x if isinstance(x,J) else J(x)
def smooth(x):
    z=np.clip(x.v[...,0],0,1)
    return x.chain(z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z))
def pack(items):return np.stack(np.broadcast_arrays(*(f.v for f in items)),axis=-1)
def splice(b,p,w):return pack([J.arr(b[...,k])+w*(J.arr(p[...,k])-J.arr(b[...,k])) for k in range(3)])
def normalize(Q):
    a=[J.arr(Q[...,k]) for k in range(3)];d=sum(x*x for x in a).sqrt()
    return pack([x/d for x in a])
def averaged_cells(x,y,n,weights,dx):
    boxes=np.floor(x/dx).astype(np.int64)
    cells,inv=np.unique(boxes,axis=0,return_inverse=True)
    total=np.bincount(inv,weights=weights)
    def avg(v):
        return np.column_stack([np.bincount(inv,weights=weights*c)/total for c in v.T])
    return avg(x),avg(y),avg(n),total
def design(uv):
    u,v=uv.T
    return np.c_[np.ones(len(uv)),u,v,.5*u*u,u*v,.5*v*v]
def fit_cloud(radius):
    sample,qsample,nsample,weight=averaged_cells(xyz,target,normal,mass,cfg["sample_voxel"])
    centers,_,ncenter,cweight=averaged_cells(sample,qsample,nsample,weight,radius*.33)
    tree=cKDTree(sample);neigh=tree.query_ball_point(centers,1.25*radius)
    ncenter/=norm(ncenter)[:,None]
    base=np.eye(3)[np.argmin(np.abs(ncenter),axis=1)]
    U=np.cross(ncenter,base);U/=norm(U)[:,None]
    V=np.cross(ncenter,U);frame=np.stack([U,V],axis=1)/radius
    fits=[];cn=0.
    for i,ids in enumerate(neigh):
        ids=np.asarray(ids);fit_radius=1.25*radius
        if len(ids)<48:
            dist,ids=tree.query(centers[i],k=64)
            fit_radius=max(fit_radius,1.12*float(dist[-1]))
        z=sample[ids]-centers[i]
        t=1-dot(z,z)/fit_radius**2
        wt=np.sqrt(weight[ids])*t*t
        A=wt[:,None]*design(z@frame[i].T)
        coef,_,rank,sing=np.linalg.lstsq(A,wt[:,None]*qsample[ids],rcond=1.e-11)
        if rank!=6:
            # Across sparsely sampled smooth sectors the nearest pixels may occupy one grid line.
            # A small quadratic ridge amounts to a local affine fit in those unresolved directions.
            ridge=1.e-6*np.sqrt((wt*wt).sum())*np.eye(6)
            aug=np.r_[A,ridge];rhs=np.r_[wt[:,None]*qsample[ids],np.zeros((6,3))]
            coef,_,rank,sing=np.linalg.lstsq(aug,rhs,rcond=1.e-13)
            if rank!=6:raise ValueError(("empty local chart",i))
        cn=max(cn,sing[0]/sing[-1]);fits.append(coef)
    coef=np.asarray(fits);lin=np.einsum("nia,nik->nak",frame,coef[:,1:3])
    H=np.einsum("nia,nijc,njb->nabc",frame,coef[:,[3,4,4,5]].reshape(-1,2,2,3),frame)
    return centers,cweight,coef[:,0],lin,H,cn
def evaluate(Wb,centers,tree,weight,base,linear,hess,r):
    arr=tree.query_ball_point(Wb[:,0],r)
    ids=np.concatenate(arr).astype(int);ix=np.repeat(np.arange(len(Wb)),[len(v) for v in arr])
    X=Wb[ix];delta=X[:,0]-centers[ids];r2=r*r;t=np.maximum(0,1-dot(delta,delta)/r2)
    ws=np.empty((len(t),6));ws[:,0]=weight[ids]*t**5
    ds=-2*dot(delta,X[:,1])/r2;dv=-2*dot(delta,X[:,2])/r2
    f=5*weight[ids]*t**4;g=20*weight[ids]*t**3
    ws[:,1]=f*ds;ws[:,2]=f*dv
    a=linear[ids];H=hess[ids]
    hd=np.einsum("nabk,nb->nak",H,delta);grad=a+hd
    val=base[ids]+np.einsum("nak,na->nk",a+.5*hd,delta)
    p=np.empty((len(t),6,3));p[:,0]=val
    for j in (1,2):p[:,j]=np.einsum("nak,na->nk",grad,X[:,j])
    for j,l,q,dj,dl in [(1,1,3,ds,ds),(1,2,4,ds,dv),(2,2,5,dv,dv)]:
        ws[:,q]=g*dj*dl-2*f*(dot(X[:,j],X[:,l])+dot(delta,X[:,q]))/r2
        p[:,q]=np.einsum("nak,na->nk",grad,X[:,q])+np.einsum("nabk,na,nb->nk",H,X[:,j],X[:,l])
    def reduce(z):
        return np.stack([np.bincount(ix,weights=z[:,j],minlength=len(Wb)) for j in range(z.shape[1])],axis=1)
    w=J.arr(ws);sums=J.arr(reduce(ws))
    if np.min(sums.v[:,0])<=0:raise ValueError("uncovered physical patch")
    return pack([J.arr(reduce((w*J.arr(p[...,k])).v))/sums for k in range(3)])
def hard_and_blend(jets):
    tr=np.arange(nu);ss=J(sigma*s,sigma)
    for idx,sign in [((-tr)%nu,[1,1,-1]),((nu//2-tr)%nu,[-1,1,1])]:
        reflection=jets[:,idx]*sign
        reflection[:,:,1]*=-1;reflection[:,:,4]*=-1
        jets=.5*(jets+reflection)
    count=np.searchsorted(wall,sc+cfg["shoulder_weld_width"],side="right")
    height=wall[:count]
    ode=solve_ivp(lambda v,y:[y[1],(.12*v)**2*y[0],sigma/y[0]],
                  [0,sc+cfg["shoulder_weld_width"]-1.08+.005],[1.,0.,sigma*1.08],
                  dense_output=True,method="DOP853",atol=2.e-15,rtol=2.3e-14)
    v=np.maximum(0,height-1.08);rad,rp,e=ode.sol(v);e=np.where(height<1.08,sigma*height,e)
    eta=J(e[:,None],0.,(sigma/rad)[:,None],0.,0.,(-sigma*rp/rad**2)[:,None])
    d=1/np.cosh(eta.v[...,0]);z=np.tanh(eta.v[...,0])
    cs=eta.chain(d,-d*z,d*(2*z*z-1));th=eta.chain(z,d*d,-2*d*d*z)
    hard_sh=pack([ss.cos()*cs,th,ss.sin()*cs])
    w=1-smooth((J(height[:,None],0.,1.)-sc)/cfg["shoulder_weld_width"])
    jets[:count]=splice(jets[:count],hard_sh,w)
    # The horizontal projection of the spindle has an explicit inverse on this whole patch.
    # z=R E(lat|a^2/R^2), x=a cos(lat) sin(phi), with the inverse spherical stereographic step below.
    hardtop=hard==3;yh=W[:,:,0,1][hardtop].min()
    xy2=W[:,:,0,0]**2+W[:,:,0,2]**2
    pin=cfg["polar_inner_world_radius"];pout=cfg["polar_outer_world_radius"]
    assert xy2[hardtop].max()<pin**2 and pc<pin
    sub=(xy2<pout*pout)&(W[:,:,0,1]>yh-.48)
    true=W[sub];xh,yhjet,zh=[J.arr(true[...,k]) for k in range(3)]
    latval=zh.v[:,0]/R
    for k in range(4):
        speed=np.sqrt(1-(aspect*np.sin(latval))**2)
        latval-=(R*ellipeinc(latval,aspect**2)-zh.v[:,0])/(R*speed)
    sn=np.sin(latval);cs=np.cos(latval);speed=np.sqrt(1-(aspect*sn)**2)
    lat=zh.chain(latval,1/(R*speed),aspect**2*sn*cs/(R**2*speed**4))
    cp=lat.cos();phi=(xh/(aspect*R*cp)).asin()
    den=1+cp*(aspect*phi).cos()
    xx=2*R*cp*(aspect*phi).sin()/den;zz=2*R*lat.sin()/den
    def stereographic(xx,zz):
        p2=xx*xx+zz*zz;d=c*c+p2
        return pack([2*c*xx/d,(c*c-p2)/d,2*c*zz/d])
    hardp=stereographic(xx,zz)
    wp=(1-smooth((xh*xh+zh*zh-pin*pin)/(pout*pout-pin*pin)))*smooth((yhjet-(yh-.48))/.38)
    jets[sub]=splice(jets[sub],hardp,wp)
    expected=ref["pole_stereographic_xi_1_and_2_six_upper_rows"]
    polar=stereographic(J.arr(expected[...,0]),J.arr(expected[...,1]))
    truep=np.flatnonzero(hardtop.all(axis=1))
    comparison=norm(jets[truep]-polar).max(axis=(0,1))
    jets=normalize(jets)
    # The registered regular Cartesian charts at both actual poles need no angular limit.
    pj=ref["regular_xi_pole_six"]
    poles=stereographic(J.arr(pj[:,:,0]),J.arr(pj[:,:,1]))
    poles[0]*=[1,-1,1]
    J0,j0,e0=ode.sol(float(world["negative_full_width"]))
    hardvals=dict(eta0=float(e0),etac=float(np.log(c/pc)),J=float(J0),Jprime=float(j0),polar_check=comparison.tolist())
    return jets,poles,hardvals
def lambda_at_edges(hv):
    e0,e1=hv["eta0"],hv["etac"];J0=hv["J"];jp=hv["Jprime"]
    lower=[2*np.log(J0*np.cosh(e0)/sigma),2*jp/sigma+2*np.tanh(e0),
           2*(.12*(sc-1.08))**2*J0**2/sigma**2+2/np.cosh(e0)**2]
    z=np.tanh(e1);k=c*c/(4*R*R);D=1+z+k*(1-z);D1=(1-k)*(1-z*z);D2=-2*z*D1
    upper=[2*np.log(c/D),-2*D1/D,-2*(D2/D-(D1/D)**2)]
    return np.array([lower,upper])
def fitted_density(eta,lo,hi,hv):
    e0,e1=hv["eta0"],hv["etac"]
    where=(eta>=e0)&(eta<=e1);t=eta[where].ravel()
    lower=lo[where].ravel();upper=hi[where].ravel()
    mesh=np.r_[[e0]*3,np.linspace(e0,e1,23),[e1]*3]
    m=len(mesh)-4
    fun=BSpline(mesh,np.eye(m),3)
    edge=np.stack([fun([e0,e1],nu=i) for i in range(3)],axis=1).reshape(6,m)
    limits=lambda_at_edges(hv).ravel()
    bins=np.minimum(511,(512*(t-e0)/(e1-e0)).astype(int))
    order=np.argsort(bins,kind="stable");groups=np.split(order,np.flatnonzero(np.diff(bins[order]))+1)
    ids=np.unique(np.r_[[g[lower[g].argmin()] for g in groups],[g[upper[g].argmax()] for g in groups]])
    for it in range(12):
        B=fun(t[ids]);ones=-np.ones((len(ids),1))
        result=linprog(np.r_[np.zeros(m),1.],A_ub=np.r_[np.c_[B,ones],np.c_[-B,ones]],b_ub=np.r_[-upper[ids],lower[ids]],
                       A_eq=np.c_[edge,np.zeros(6)],b_eq=limits,bounds=[(None,None)]*m+[(0,None)],method="highs")
        if not result.success:raise ValueError(result.message)
        spl=BSpline(mesh,result.x[:m],3)
        fit=spl(t);viol=np.maximum(upper+fit,-lower-fit)
        if viol.max()<result.x[-1]+2e-7:break
        ids=np.unique(np.r_[ids,[g[viol[g].argmax()] for g in groups]])
    full=spl(np.clip(eta,e0,e1))
    # In the lower hard region solve the scalar Jacobi equation versus eta itself.
    def lowrhs(e,y):
        v,J,j=y;return [J/sigma,j*J/sigma,(.12*max(v,0))**2*J*J/sigma]
    lower_ode=solve_ivp(lowrhs,[0,e0+1.e-5],[-1.08,1,0],method="DOP853",atol=2.e-14,rtol=2.3e-14,dense_output=True)
    low=eta<e0;full[low]=2*np.log(lower_ode.sol(eta[low])[1]*np.cosh(eta[low])/sigma)
    high=eta>e1;z=np.tanh(eta[high]);full[high]=2*np.log(c/(1+z+c*c*(1-z)/(4*R*R)))
    return full,mesh,result.x[:m],float(result.x[-1]),float(np.max(abs(edge@result.x[:m]-limits)))
def report(Q,poles,hv):
    refW=W[:,:,1:3,:];G=refW@refW.swapaxes(-1,-2)
    Li=np.linalg.inv(np.linalg.cholesky(G));dQ=Li@Q[:,:,1:3,:]
    eigen=np.linalg.eigvalsh(dQ@dQ.swapaxes(-1,-2))
    # Cross product order is immaterial here but the relative sign is measured with respect
    # to the exact positive hard chart and is kept at every other station.
    jac=dot(np.cross(dQ[:,:,0],dQ[:,:,1]),Q[:,:,0])
    orientation=np.sign(np.median(jac[hard==1]));signed=jac*orientation
    positive=(eigen[:,:,0]>0)
    lo=np.log(np.maximum(eigen[:,:,0],1.e-80));hi=np.log(np.maximum(eigen[:,:,1],1.e-80))
    eta=np.arctanh(np.clip(Q[:,:,0,1],-1+2e-16,1-2e-16))
    lval,knots,coefs,objective,match=fitted_density(eta,lo,hi,hv)
    err=np.maximum(np.abs(lo+lval),np.abs(hi+lval))
    full=np.r_[Q[:0:-1]*[1,-1,1],Q];full[:mid,:,[2,4]]*=-1
    v=np.r_[full[:,:,0].reshape(-1,3),poles[:,0]]
    area=np.cross(v[faces[:,1]]-v[faces[:,0]],v[faces[:,2]]-v[faces[:,0]])
    orient=dot(area,v[faces[:,0]]+v[faces[:,1]]+v[faces[:,2]])
    orient*=np.sign(np.median(orient))
    ix=np.unravel_index(err.argmax(),err.shape)
    return full,v,knots,coefs,dict(minimum_true_differential_area=float(signed.min()),
        nonpositive_true_differentials=int((signed<=0).sum()),maximum_sampled_differential_area=float(signed.max()),
        nonpositive_triangle_orientations=int((orient<=0).sum()),minimum_triangle_orientation=float(orient.min()),
        least_gram_eigenvalue=float(eigen.min()),unresolved_station_grams=int((~positive).sum()),
        true_derivative_log_anisotropy=float((hi-lo).max()),maximum_smooth_density_log_metric=float(err.max()),
        sampled_density_minimax=objective,density_endpoint_jet_residual=match,
        maximum_hard_shoulder_error=float(err[(hard==1)|(hard==2)].max()),maximum_hard_cap_error=float(err[hard==3].max()),
        peak_station=[int(ix[0]),int(ix[1])],peak_eta=float(eta[ix]),peak_log_raw_eigenvalues=[float(lo[ix]),float(hi[ix])],
        maximum_vertex_motion_from_previous_Q=float(norm(Q[:,:,0].reshape(-1,3)-target).max()),
        largest_unit_sphere_error=float(abs(dot(v,v)-1).max()),whole_faces=len(orient))
def ambient_fd(Wtest,params,r):
    def at(Wt):return evaluate(Wt,*params,r)
    ref0=at(Wtest);rng=np.random.default_rng(154)
    a=rng.uniform(-.7,.7,len(Wtest));b=rng.uniform(-.7,.7,len(Wtest))
    tang=a[:,None]*Wtest[:,1]+b[:,None]*Wtest[:,2]
    acc=a[:,None]**2*Wtest[:,3]+2*(a*b)[:,None]*Wtest[:,4]+b[:,None]**2*Wtest[:,5]
    first=a[:,None]*ref0[:,1]+b[:,None]*ref0[:,2]
    second=a[:,None]**2*ref0[:,3]+2*(a*b)[:,None]*ref0[:,4]+b[:,None]**2*ref0[:,5]
    h=2.e-5/np.maximum(1,norm(tang))
    yy=[]
    for sign in [-1,1]:
        t=Wtest.copy();t[:,0]+=sign*h[:,None]*tang+.5*h[:,None]**2*acc;yy.append(at(t)[:,0])
    return [float(norm((yy[1]-yy[0])/(2*h[:,None])-first).max()),
            float((norm((yy[1]+yy[0]-2*ref0[:,0])/h[:,None]**2-second)/np.maximum(1,norm(second))).max())]
def run_radius(radius):
    centers,weights,constants,linear,hes,cond=fit_cloud(radius)
    tr=cKDTree(centers);params=(centers,tr,weights,constants,linear,hes)
    vec=W.reshape(-1,6,3);res=np.empty_like(vec)
    for i in range(0,len(vec),512):
        res[i:i+512]=evaluate(vec[i:i+512],*params,radius)
    res,poles,hv=hard_and_blend(res.reshape(*W.shape))
    full,vertices,knots,coefs,meas=report(res,poles,hv)
    meas.update(radius=radius,fit_condition_maximum=cond,centers=len(centers),hard=hv,
                ambient_directional_FD=ambient_fd(vec[np.linspace(0,len(vec)-1,61).astype(int)],params,radius))
    print("smooth physical harmonic chart",json.dumps(meas),flush=True)
    return (full,vertices,poles,knots,coefs,centers,weights,constants,linear,hes),meas
best=None;stats=[]
for r in cfg["radii"]:
    dat,meas=run_radius(r);stats.append(meas)
    score=(meas["nonpositive_true_differentials"]+meas["nonpositive_triangle_orientations"],meas["maximum_smooth_density_log_metric"])
    if best is None or score<best:
        best=score
        full,v,poles,knots,coefs,centers,weights,constants,linear,hes=dat
        np.savez_compressed(out/"smooth-ambient-physical-harmonic-sphere-map-with-hard-two-jets.npz",
            Q_six_global_rows=full,Q_vertex=v,Q_pole_six=poles,soft_mask_six_global_rows=ref["soft_mask_six_global_rows"],
            soft_mask_pole_six=ref["soft_mask_pole_six"],hard_region=world["hard_region"],material_s=s,
            modulus_c=c,spindle_R=R,spindle_aspect=aspect,cap_plane_radius=pc,
            radial_log_density_knots=knots,radial_log_density_coefficients=coefs,
            radial_log_density_degree=3,radial_log_density_eta_boundaries=[meas["hard"]["eta0"],meas["hard"]["etac"]],
            ambient_centers=centers,ambient_weights=weights,ambient_constant=constants,
            ambient_gradient=linear,ambient_hessian=hes,ambient_radius=r,report=json.dumps(meas))
    del dat
(out/"all-smooth-physical-radii.json").write_text(json.dumps(stats,indent=2)+"\n")
