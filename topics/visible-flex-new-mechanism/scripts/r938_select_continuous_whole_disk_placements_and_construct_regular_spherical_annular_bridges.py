"""Search scalar poses of existing complete polar donors and build only positive spherical-strip bridges."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import differential_evolution, minimize
from scipy.special import expit, logit

import r938_place_whole_polar_donors_and_build_world_space_bridges_clamped_to_both_registered_rims as old

TAU=2*np.pi
dot=lambda a,b:np.sum(a*b,axis=-1)
norm=lambda a:np.linalg.norm(a,axis=-1)

def periodic(phi,value):
    phi=np.unwrap(phi)
    if np.any(np.diff(np.r_[phi,phi[0]+TAU])<=1e-10):
        raise ValueError('boundary does not have strictly increasing lifted longitudes')
    xx=np.r_[phi,phi[0]+TAU]
    yy=np.concatenate([value,value[:1]],axis=0)
    return CubicSpline(xx,yy,axis=0,bc_type='periodic',extrapolate='periodic')

def cyclic(v):
    return periodic(np.arange(len(v))*TAU/len(v),v)

def native_data(o,cfg):
    _,Y,ts=old.inputs(o,cfg)
    if old.digest(o.shoulder)!=cfg['shoulder_sha256'] or old.digest(o.pose_summary)!=cfg['pose_summary_sha256']:
        raise ValueError('wrong physical archive')
    parent=json.loads(o.pose_summary.read_bytes())
    if parent['source_sha256']!=cfg['pose_source_sha256'] or len(parent['donors'])!=6:
        raise ValueError('wrong ninth return')
    with np.load(o.shoulder,allow_pickle=False) as f:
        six=f['world_sixjets']
        if six.ndim!=4 or six.shape[1]!=6 or six.shape[-1]!=3: raise ValueError('old shoulder layout changed')
        if f['t'][0]!=0. or np.max(np.abs(six[0,0,:,2]-.01))>1e-10:
            raise ValueError('initial physical station is not the top of the J12 waist cylinder')
        src=(six[:,0],old.unit(np.cross(six[:,2],six[:,1])))
    # Normals/signs from the true terminal material frame, not from a secant estimate.
    yy=(Y[:,0],old.unit(np.cross(Y[:,2],Y[:,1])))
    prefix=(np.r_[src[0].reshape(-1,3),yy[0]],np.r_[src[1].reshape(-1,3),yy[1]])
    small=(np.r_[src[0][::6,::8].reshape(-1,3),yy[0][::4]],
           np.r_[src[1][::6,::8].reshape(-1,3),yy[1][::4]])
    # True J12 waist projected to z=0, with the explicit finite turning-mass
    # coefficients of 5e76dbcc. The t=0 physical shoulder starts at z=.01.
    theta=TAU*np.arange(4096)/4096
    mass={j:12-abs(j) for j in range(-11,12)}
    z=np.zeros(len(theta),dtype=complex)
    for j in range(-22,23):
        cj=(old.Q(9,25) if j==0 else old.Q(0))+old.Q(16*(-1 if j%2 else 1),25*1156)*sum(
            val*mass.get(j-k,0) for k,val in mass.items())
        z+=float(cj/(1+2*j))*np.exp(1j*(1+2*j)*theta)
    w=np.c_[z.real,z.imag,np.zeros(len(z))];wn=np.c_[np.cos(theta),np.sin(theta),np.zeros(len(z))]
    waist=periodic(np.angle(z),abs(z))
    edge=src[0][0];foot_error=np.max(np.abs(waist(np.arctan2(edge[:,1],edge[:,0]))-norm(edge[:,:2])))
    if foot_error>1e-7: raise ValueError('wrong actual J12 waist-cylinder footprint')
    prefix=(np.r_[prefix[0],w],np.r_[prefix[1],wn])
    small=(np.r_[small[0],w[::16]],np.r_[small[1],wn[::16]])
    return Y,src,prefix,small,waist,ts,parent

def extrema(v):
    return [float(v.min()),float(v.max())]

class Model:
    def __init__(self,Y,cloud,waist,d,grid):
        self.Y=Y;self.ww=waist;self.d=d
        self.ids=np.arange(0,len(Y),grid)
        self.u=self.ids*TAU/len(Y)
        self.y=Y[self.ids,0];self.t0=old.unit(Y[self.ids,1])
        self.src=cloud[0];self.srcn=cloud[1]
        self.sdot=dot(self.src,self.srcn);self.szn=self.srcn[:,2]
        nz=self.szn!=0
        if np.min(self.src[:,2])<0:raise ValueError('archived upper shoulder descends below the waist plane')
        self.mirror_radius=float(np.min(self.src[nz,2]/np.abs(self.szn[nz]))) if nz.any() else None
        self.left_phi=np.arctan2(self.y[:,1],self.y[:,0]);self.r0=norm(self.y[:,:2])
        self.rv=self.ww(self.left_phi)
        self.e0=Y[self.ids,2]
        self.left_phi_rate=(self.y[:,0]*self.e0[:,1]-self.y[:,1]*self.e0[:,0])/self.r0**2
        self.P=float(d['p'][-1])
        self.edge=d['position'][-1];self.ef=d['frame'][-1];self.w=d['w']
        self.rim=cyclic(self.edge);self.rimt=cyclic(self.ef[:,:,1])
        self.rimphi=np.arctan2(self.edge[:,1],self.edge[:,0])
        self.re=norm(self.edge[:,:2])
        self.rphi=(self.edge[:,0]*self.ef[:,1,0]-self.edge[:,1]*self.ef[:,0,0])*self.P/self.re**2
        self.sph=periodic(self.rimphi,np.c_[self.re,self.edge[:,2]])
        self.kmax=float(np.max(d['c']*(1+np.exp(-self.w))))
        st=1 if grid==1 else 6
        self.x=d['position'][::st,::grid].reshape(-1,3)
        self.n=-d['frame'][::st,::grid,:,2].reshape(-1,3)
        self.rh=norm(self.x[:,:2]);self.ze=self.x[:,2]
        self.dsum=dot(self.x,self.n)
        self.smax=norm(self.src).max()

    def inspect(self,params,fermi,detail=False):
        P,L,chi,yaw,phase,diam=params; a=P/self.P;r=.1*diam
        n=self.n;hz=self.ze*a; rr=self.rh*a
        pos=self.rim(self.u+phase)
        T=old.unit(self.rimt(self.u+phase));R=old.mat(yaw,1,1)
        ro=pos@R.T;T=T@R.T
        angle=self.left_phi-yaw
        er=self.sph(angle);rR=er[:,0]
        # h-o=a chi. All independent constraints on h stay affine for fixed other parameters.
        sep=0.0002
        lower={'positive_aux_center':a*chi+sep,'disk_mirror':float((r*abs(n[:,2])-hz).max())}
        upper={'aux_center_in_ball':a*chi+diam/2-sep,
               'disk_diameter':float((np.sqrt(np.maximum(0,(diam/2)**2-rr**2))-hz).min())}
        lower['angular_strip_order']=float((self.y[:,2]+a*chi-(chi+er[:,1])*self.r0/rR+sep).max())
        independent={'disk_horizontal_ball':diam/2-rr.max(),'fixed_shoulder_diameter':diam/2-self.smax,
                     'fixed_shoulder_mirror_radius':(self.mirror_radius-r if self.mirror_radius is not None else diam),
                     'disk_positive_radial_support':float(a*np.min(self.dsum+chi*n[:,2])-sep),
                     'disk_curvature_radius':a/self.kmax-r,
                     'shoulder_rim_longitude':self.left_phi_rate.min(),'disk_rim_longitude':self.rphi.min()}
        def affine(label,b,c):
            # The gate is b+c*h >=0, not a division by a nearly horizontal normal.
            pos=c>1e-10;neg=c< -1e-10;mid=~(pos|neg)
            if pos.any(): lower[label]=float(np.max(-b[pos]/c[pos]))
            if neg.any(): upper[label]=float(np.min(-b[neg]/c[neg]))
            if mid.any(): independent[label]=float(np.min(b[mid])-2e-10)
        affine('source_support',self.sdot+a*chi*self.szn-sep,-self.szn)
        coef=1/self.rv-1/self.r0
        affine('waist_vs_shoulder',self.y[:,2]/self.r0-a*chi*coef-sep,coef)
        if fermi:
            lo,hi=old.vertical_cone(self.t0[:,2],T[:,2],L,r)
            lower['both_end_vertical_cones']=float((self.y[:,2]+lo-a*ro[:,2]).max())
            upper['both_end_vertical_cones']=float((self.y[:,2]+hi-a*ro[:,2]).min())
            dr=norm(a*ro[:,:2]-self.y[:,:2]);dz=np.sqrt(np.maximum(0,L*L-dr*dr))
            lower['unit_speed_chords']=float((self.y[:,2]-dz-a*ro[:,2]).max())
            upper['unit_speed_chords']=float((self.y[:,2]+dz-a*ro[:,2]).min())
            independent['horizontal_length']=L-dr.max()
            independent['endpoint_tangent_turn']=L-r*np.arccos(np.clip(dot(T,self.t0),-1,1)).max()
        lo=max(lower.values()); hi=min(upper.values()); h=(lo+hi)/2
        g=min(min(independent.values()),(hi-lo)/2)
        if not detail:return float(g)
        return dict(params=np.asarray(params),scale=a,chart_center=h-a*chi,pole_height=h,
                    h_window=[lo,hi],finite_margin=g,lower_heights=lower,upper_heights=upper,
                    independent_margins=independent,active_lower=max(lower,key=lower.get),
                    active_upper=min(upper,key=upper.get),retained_shoulder_samples=len(self.src),
                    retained_disk_samples=len(self.x),material_rim_samples=len(self.ids),fermi_checked=fermi,
                    waist_source='Exact finite turning-mass polynomial evaluated at z=0; vertical cylinder 0<=z<=.01 has the same footprint and horizontal normals. t=0 upper shoulder height checked separately.',
                    fixed_shoulder_mirror_radius=self.mirror_radius,raw_shoulder_mirror_margin=np.min(self.src[:,2]-r*abs(self.szn)),
                    fixed_shoulder_z_range=extrema(self.src[:,2]),fixed_shoulder_same_waist_zeros=int(np.count_nonzero((self.src[:,2]==0)&(self.szn==0))))

# A two-jet in the physical meridian coordinate. Angular derivatives are evaluated
# independently from the whole labelled circle of the resulting world positions.
class Jet:
    __array_priority__=2000
    def __init__(self,x,d=0.,h=0.):self.x=np.asarray(x,dtype=float);self.d=d;self.h=h
    def __add__(self,y):
        y=jet(y);return Jet(self.x+y.x,self.d+y.d,self.h+y.h)
    __radd__=__add__
    def __neg__(self):return Jet(-self.x,-self.d,-self.h)
    def __sub__(self,y):return self+(-jet(y))
    def __rsub__(self,y):return jet(y)+(-self)
    def __mul__(self,y):
        y=jet(y);return Jet(self.x*y.x,self.d*y.x+self.x*y.d,self.h*y.x+2*self.d*y.d+self.x*y.h)
    __rmul__=__mul__
    def __pow__(self,n):return self.apply(self.x**n,n*self.x**(n-1),n*(n-1)*self.x**(n-2))
    def __truediv__(self,y):return self*(jet(y)**-1)
    def __rtruediv__(self,y):return jet(y)*(self**-1)
    def apply(self,v,a,b):return Jet(v,a*self.d,b*self.d**2+a*self.h)
def jet(y):return y if isinstance(y,Jet) else Jet(y)
def spline(sp,y):return y.apply(sp(y.x),sp(y.x,1),sp(y.x,2))
def sin(y):return y.apply(np.sin(y.x),np.cos(y.x),-np.sin(y.x))
def cos(y):return y.apply(np.cos(y.x),-np.sin(y.x),-np.cos(y.x))
def sig(y):
    p=expit(y.x);return y.apply(p,p*(1-p),p*(1-p)*(1-2*p))
def log(y):return y.apply(np.log(y.x),1/y.x,-1/y.x**2)
def exp(y):
    z=np.exp(y.x);return y.apply(z,z,z)
def capped_inv(e,o,B,k):
    # Smooth lower radial exits for the intersection of the open upper half-space
    # and the centered physical ball. k>3 makes the negative-part power C2.
    v=e.x;g=np.sqrt(B*B-o*o+(o*v)**2);la=np.log((g+o*v)/(B*B-o*o))
    lb=np.full_like(v,-np.inf);nz=v < -1e-100;lb[nz]=np.log(-v[nz]/o)
    total=np.logaddexp(k*la,k*lb)/k;wa=np.exp(k*(la-total));wb=np.exp(k*(lb-total))
    a=o/g;aa=-o**3*v/g**3
    b=np.zeros_like(v);b[nz]=1/v[nz]
    mb=wa*a+wb*b;mbb=wa*aa-wb*b*b+k*wa*wb*(a-b)**2
    return e.apply(total,mb,mbb)

def spherical(X,T,TT,o):
    z=X-np.array([0,0,o]);R=norm(z);r1=dot(z,T)/R
    r2=(dot(T,T)+dot(z,TT)-r1*r1)/R;rad=Jet(R,r1,r2)
    w=Jet(z[:,2],T[:,2],TT[:,2])/rad
    h2=np.sum(z[:,:2]**2,axis=1)
    ph1=(z[:,0]*T[:,1]-z[:,1]*T[:,0])/h2
    ph2=(z[:,0]*TT[:,1]-z[:,1]*TT[:,0]-2*dot(z[:,:2],T[:,:2])*ph1)/h2
    phi=Jet(np.unwrap(np.arctan2(z[:,1],z[:,0])),ph1,ph2)
    return phi,w,rad

def liftq(Y,Q):
    return Jet(Y.x,Y.d/Q.d,(Y.h-Y.d/Q.d*Q.h)/Q.d**2)

def interp(q,left,right,n):
    H=q**3*(10-15*q+6*q*q);s=1-q
    return ((1-H)*left.x+H*right.x+
            s**n*(q*(1+n*q)*left.d+q*q*left.h/2)+
            q**n*(-s*(1+n*s)*right.d+s*s*right.h/2))

def quantile(x,L,qq):
    from scipy.special import betainc
    A=L*qq[0].d;B=L*qq[1].d
    for n in (6,10,16,32,64,128,256,512,1024,2048,4096):
        A1=A+L*L*qq[0].h/n;B1=B-L*L*qq[1].h/n
        C=(n+1-A-A1-B-B1)/(n-3)
        floor=min(A.min(),B.min(),A1.min(),B1.min(),C.min())
        if floor>0:break
    else:raise ValueError('positive Bernstein meridian density needs a higher degree')
    xx=x[:,None];one=1-xx
    out=C*xx
    dq=np.broadcast_to(C,out.shape).copy();ddq=np.zeros_like(out)
    for j,coef,be,de in ((0,A,one**n,-n*one**(n-1)),
                    (1,A1,n*xx*one**(n-1),n*one**(n-1)-n*(n-1)*xx*one**(n-2)),
                    (n-1,B1,n*one*xx**(n-1),-n*xx**(n-1)+n*(n-1)*one*xx**(n-2)),
                    (n,B,xx**n,n*xx**(n-1))):
        out+=(coef-C)*betainc(j+1,n-j+1,xx)/(n+1)
        dq+=(coef-C)*be;ddq+=(coef-C)*de
    return Jet(out,dq/L,ddq/L**2),n,float(floor/L)

def make_map(model,select,nrad,ns,limit,grid=1):
    P,L,chi,yaw,phase,diam=select['params'];u=np.arange(512)*TAU/512
    Y=model.Y;o=select['chart_center'];h=select['pole_height'];a=P/model.P
    R=old.mat(yaw,1,1);d=model.d
    xx=a*model.rim(u+phase)@R.T+np.array([0,0,h]); T=cyclic(d['frame'][-1,:,:,1])(u+phase)@R.T
    TT=cyclic(d['n'][-1,:,None]*d['frame'][-1,:,:,2])(u+phase)@R.T/a
    iend=[spherical(Y[:,0],Y[:,1],Y[:,3],o),spherical(xx,T,TT,o)]
    # Align only an integral deck lift. This keeps actual rim label/phase untouched.
    iend[1][0].x+=TAU*np.rint(np.mean(iend[0][0].x-iend[1][0].x)/TAU)
    f=[periodic(ph.x,w.x) for ph,w,rad in iend]
    Q=[]
    for i,(ph,w,rad) in enumerate(iend):
        left=spline(f[0],ph);right=spline(f[1],ph)
        if np.min(right.x-left.x)<=0:raise ValueError('longitude strip closes between fit points')
        Q.append((w-left)/(right-left))
    if min(z.d.min() for z in Q)<=0: raise ValueError('nonpositive endpoint derivative of strip coordinate')
    for k in (8,16,32,64,128,256):
        ratios=[log(rad)+capped_inv(w,o,diam/2,k) for ph,w,rad in iend]
        if max(z.x.max() for z in ratios)<-1.e-8:break
    else:raise ValueError('smooth inward radial exit touches a boundary')
    W=[liftq(v-log(1-exp(v)),z) for v,z in zip(ratios,Q,strict=True)]
    F=[liftq(z[0],v) for z,v in zip(iend,Q,strict=True)]
    x=np.linspace(0,1,nrad);q,n,floor=quantile(x,L,Q)
    phi=interp(q,*F,ns);wg=interp(q,*W,limit)
    e=(1-q)*spline(f[0],phi)+q*spline(f[1],phi)
    rad=sig(wg)*exp(-capped_inv(e,o,diam/2,k))
    hor=rad*(1-e*e)**.5
    p=[hor*cos(phi),hor*sin(phi),rad*e+o]
    X,TN,TTN=[np.stack([getattr(y,att) for y in p],axis=2) for att in ('x','d','h')]
    Xu=old.angular(X,1);Xtu=old.angular(TN,1);Xuu=old.angular(X,2)
    # Independently test longitude derivative at fixed q on a full uniform q grid.
    # This is distinct from d(phi(t,u))/du at fixed meridian coordinate.
    qgrid=Jet(np.broadcast_to(x[:,None],q.x.shape))
    fixed=interp(qgrid,*F,ns).x-u
    dl=1+old.angular(fixed[:,:,None],1)[:,:,0]
    if not np.isfinite(Xuu).all() or not np.isfinite(dl).all():raise ValueError('nonfinite sampled bridge')
    E=cyclic(d['frame'][-1,:,:,0])(u+phase)@R.T; Nin=cyclic(d['frame'][-1,:,:,2])(u+phase)@R.T
    m=cyclic(d['m'][-1])(u+phase);ell=cyclic(d['ell'][-1])(u+phase);V=d['v'][-1]
    ref=[P*E,V*E+model.P*m[:,None]*Nin,P*(-V*T+model.P*ell[:,None]*Nin)]
    tangential=[]
    for value,left,right in zip((Xu,Xtu,Xuu),(Y[:,2],Y[:,4],Y[:,5]),ref,strict=True):
        tangential.append([norm(value[0]-left).max(),norm(value[-1]-right).max()])
    mask=(slice(None),slice(None,None,grid))
    ans=(L*x,X[mask],TN[mask],Xu[mask],TTN[mask],Xtu[mask],Xuu[mask])
    return ans,dict(endpoint_Xu_Xtu_Xuu_errors_left_right=tangential,sampled_positive_longitude=bool(dl.min()>0),bernstein_degree=n,meridian_positive_floor=floor,longitude_at_fixed_q_min=dl.min(),
           endpoint_q_derivative=[extrema(v.d) for v in Q],soft_radial_order=k,
           endpoint_position_errors=[norm(X[0]-Y[:,0]).max(),norm(X[-1]-xx).max()],
           endpoint_tangent_errors=[norm(TN[0]-Y[:,1]).max(),norm(TN[-1]-T).max()],
           endpoint_normal_acceleration_errors=[norm(TTN[0]-Y[:,3]).max(),norm(TTN[-1]-TT).max()],
           terminal_interpolated_T_norm_error=abs(norm(T)-1).max(),physical_min_upper_height=np.min(X[:,:,2]),
           realized_bridge_antipodal=2*norm(X).max(),angular_correction_order=ns,radial_correction_order=limit)

def assembly(model,cloud,sel,J,N):
    P,L,chi,yaw,phase,D=sel['params'];a=P/model.P;R=old.mat(yaw,1,1)
    X=J[1];d=model.d;dc=a*d['position']@R.T+np.array([0,0,sel['pole_height']])
    dn=-d['frame'][:,:,:,2]@R.T
    x=np.concatenate([cloud[0][::max(1,len(cloud[0])//5000)],X[1:-1:2,::4].reshape(-1,3),
                      dc[1::2,::4].reshape(-1,3),dc[0,:1]])
    n=np.concatenate([cloud[1][::max(1,len(cloud[1])//5000)],N[1:-1:2,::4].reshape(-1,3),
                      dn[1::2,::4].reshape(-1,3),dn[0,:1]])
    # Shoulder input contains a half circle plus a complete endpoint; both spatial
    # images are included, along with the exact antipodal symmetry of the design.
    xx=np.r_[x,x*np.array([-1.,-1.,1.])];nn=np.r_[n,n*np.array([-1.,-1.,1.])]
    unique,ix=np.unique(xx,axis=0,return_index=True);dup=len(xx)-len(ix)
    xx=np.r_[unique,unique*np.array([1.,1.,-1.])];nn=np.r_[nn[ix],nn[ix]*np.array([1.,1.,-1.])]
    distance,id2=old.cKDTree(xx).query(xx,k=12,workers=1)
    dd=xx[id2]-xx[:,None,:];den=2*abs(np.einsum('ij,ikj->ik',nn,dd))
    rr=np.divide(distance**2,den,out=np.full_like(distance,np.inf),where=(den>1e-15)&(distance>0))
    best=np.unravel_index(np.argmin(rr),rr.shape)
    return dict(sampled_antipodal_diameter=2*norm(xx).max(),physical_upper_z_min=float(x[:,2].min()),
          minimum_origin_support=float(dot(xx,nn).min()),minimum_sampled_ordered_chord=float(rr[best]),
          witness=[int(best[0]),int(id2[best])],points=len(xx),
          repeated_sample_coordinates_before_waist_reflection=dup)

def search(model,bounds,fermi,seed,cfg):
    def loss(par):return -model.inspect(par,fermi)
    fit=differential_evolution(loss,bounds,popsize=cfg['population'],maxiter=cfg['generations'],
            seed=seed,tol=0.004,polish=False,workers=1,updating='immediate')
    pool=[(fit.fun,fit.x.copy())]
    order=np.argsort(fit.population_energies)
    for j in order[:3]:
        z=minimize(loss,fit.population[j],method='Powell',bounds=bounds,
             options=dict(maxiter=cfg['local_sweeps'],xtol=3e-5,ftol=2e-6))
        pool.extend([(z.fun,z.x.copy()),(fit.population_energies[j],fit.population[j].copy())])
    pool.sort(key=lambda p:p[0])
    return [q for _,q in pool]

def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parent-summary','rim-summary','xyz','shoulder','disk-dir','pose-summary','new-disk-dir','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--pose-checkpoint',type=Path)
    o=ap.parse_args();c=json.loads(o.config.read_bytes());o.out.mkdir(exist_ok=True,parents=True)
    t0=time.perf_counter_ns();A,B,D=old.waist()
    rep=dict(status='started',source_sha256=old.digest(Path(__file__)),config_sha256=old.digest(o.config),
           results=[],repeated_disk_integrations=0,repeated_shoulder_integrations=0,repeated_old_pose_grid=0,
           search_scope='Proper Northern polar placement, unshifted horizontal half-turn axis, continuously variable common twist/yaw/height/scale/L and an axial auxiliary center. Negative pole orientation was not selected. Numerical scalar search is not exhaustive.',
           scope='Existing whole physical donors under new similarities and variable centers/lengths. All pose and spherical-map readings are finite and numerical; no continuous full-chart, true common metric or reach certificate. Archived old shoulder interior ends .028 before the true outlet, whose sixjet is read separately.')
    def save(stage,short):
        rep['science_ns']=time.perf_counter_ns()-t0
        old.dump(o.out/'summary.json',rep)
        print('SPHERICAL_GRAPH_STAGE',stage,json.dumps(old.clean(short),allow_nan=False,separators=(',',':')),flush=True)
    try:
        Y,src,prefix,small,waist,tstar,prev=native_data(o,c)
        prior=None
        if 'restored_scalar_source' in c:
            ref=c['restored_scalar_source']
            if o.pose_checkpoint is None or old.digest(o.pose_checkpoint)!=ref['summary_sha256']:
                raise ValueError('different completed continuous-pose checkpoint')
            prior=json.loads(o.pose_checkpoint.read_bytes())
            if prior['source_sha256']!=ref['source_sha256'] or len(prior['results'])!=len(prev['donors']):
                raise ValueError('unexpected original pose receiver')
            rep['repeated_continuous_pose_solves']=0
            rep['restored_scalar_source']=ref
        for i,zold in enumerate(prev['donors']):
            row=dict(donor=i,checks=[],physical_trials=[]);rep['results'].append(row)
            loc=o.out/('donor-'+str(i));loc.mkdir(exist_ok=True)
            srcfile=(o.disk_dir/('disk-'+str(zold['spec']['archive_index'])+'.npz') if i<3
                      else o.new_disk_dir/('disk-'+str(i)+'.npz'))
            d=old.disk_from_file(srcfile,zold['physical_disk_sha256']);row['donor_sha256']=old.digest(srcfile)
            if not np.array_equal(d['position'].shape[:2],d['frame'].shape[:2]):
                raise ValueError('disk position and frame ring dimensions differ')
            try:
                coarse=Model(Y,small,waist,d,8);fine=Model(Y,prefix,waist,d,1)
            except ValueError as err:
                row['status']='archived boundary is not a positive azimuth graph in this axial chart'
                row['error']=str(err);save('blocked rim',row);continue
            bounds=[tuple(c['P_range']),tuple(c['L_range']),(.035,1.85*coarse.P),
                     (0,np.pi),(0,np.pi),(float(2*A)+.0002,float(D)-.0002)]
            selected=[]
            for j,fm in enumerate((True,False)):
                if prior is None:
                    params=search(coarse,bounds,fm,c['seed']+17*i+j,c)
                    checks=[fine.inspect(par,fm,True) for par in params]
                    checks.sort(key=lambda r:-r['finite_margin'])
                    best=checks[0];best['first_coarse_margin']=coarse.inspect(params[0],fm)
                else:
                    parentrow=prior['results'][i]
                    if (parentrow['donor']!=i or parentrow['donor_sha256']!=row['donor_sha256']
                        or len(parentrow['checks'])!=2 or any('fine' in a or 'coarse' in a for a in parentrow['physical_trials'])):
                        raise ValueError('incompatible or already completed actual physical donor')
                    best=parentrow['checks'][j].copy()
                    if best['fermi_checked']!=fm or best['finite_margin']<=0 or len(best['params'])!=6:
                        raise ValueError('wrong signed scalar pose or chart degree')
                    checks=[best]
                row['checks'].append(best)
                if i==2:
                    best['independently_certified_cap_tube_after_scaling']=.30*float(best['params'][0])
                    best['cap_certificate_vs_this_radius']=.30*float(best['params'][0])-.1*float(best['params'][-1])
                old.dump(loc/('scalar-branches-'+str(j)+'.json'),checks)
                if best['finite_margin']>c['margin_floor']:
                    if not fm and selected:
                        # An accepted Fermi pose already supplies the geometric mode.
                        pass
                    else:selected.append((fm,best))
                save('continuous parameter solve',dict(i=i,fermi=fm,best=best))
            for fm,sel in selected:
                seed=dict(fermi=fm,parameters=sel,choices=[]);row['physical_trials'].append(seed)
                trials=[]
                for degree in c['cutoff_orders']:
                    try:
                        J,r=make_map(fine,sel,c['rank_radial'],degree,degree,4)
                        if r['longitude_at_fixed_q_min']<=0:
                            seed['choices'].append(dict(degree=degree,selection='nonpositive sampled longitude',read=r));continue
                        N,meta=old.readings(J)
                        score=meta['all_phase_common_lower_sampled_directions']+np.log1p(meta['kappa']*.1*sel['params'][-1])
                        seed['choices'].append(dict(degree=degree,selection='positive sampled chart',
                           source_chart=r,read=old.trim(meta),score=score))
                        trials.append((score,degree))
                    except ValueError as e:
                        allowed=('longitude strip closes','nonpositive endpoint derivative','smooth inward radial exit','positive Bernstein meridian density','boundary does not have')
                        if not str(e).startswith(allowed): raise
                        seed['choices'].append(dict(degree=degree,selection='blocked',error=str(e)))
                if not trials:continue
                deg=min(trials)[1]
                for label,nr in (('coarse',c['shape_radial']),('fine',c['held_radial'])):
                    J,shape=make_map(fine,sel,nr,deg,deg,1)
                    N,meta=old.readings(J);x=assembly(fine,prefix,sel,J,N)
                    out=loc/('single-world-'+str(int(fm))+'-'+label+'.npz')
                    np.savez_compressed(out,physical_t=J[0],original_u=np.arange(512)*TAU/512,
                                    position=J[1],Xt=J[2],Xu=J[3],Xtt=J[4],Xtu=J[5],Xuu=J[6],
                                    source_pose_parameters=sel['params'],h=sel['pole_height'],o=sel['chart_center'],
                                    correction_order=deg,original_source_time=tstar,gtt=meta['mean_common_radial'],
                                    gtu=meta['mean_common_cross'],guu=meta['mean_common_p_squared'])
                    seed[label]=dict(source_chart=shape,physical=old.trim(meta),assembled=x,field=old.prev.prior.meta(out))
                    seed[label]['status']=('positive sampled spherical bridge' if shape['sampled_positive_longitude'] else 'archived field with failed independent longitude gate')
                    save('physical world field',dict(i=i,fermi=fm,level=label,read=seed[label]))
            row['status']='all prescribed new scalar and graph readings completed'
            save('finished donor',dict(i=i,physical_trials=len(selected)))
        rep['status']='completed new scalar poses, separate whole-piece projection gates, and admitted physical bridges'
        save('complete',rep['status'])
        print('SPHERICAL_GRAPH_RETURN',json.dumps(old.clean(rep),separators=(',',':'),allow_nan=False),flush=True)
    except Exception as err:
        rep['status']='partial; completed donors retained';rep['error']=repr(err);save('error',repr(err));raise

if __name__=='__main__':main()
