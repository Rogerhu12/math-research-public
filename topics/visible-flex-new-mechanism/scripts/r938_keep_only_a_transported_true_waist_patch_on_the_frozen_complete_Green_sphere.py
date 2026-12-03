"""Read an existing complete Green field and clamp one moving mark patch on the true waist."""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import betainc, comb, expit, roots_legendre

import r938_measure_the_global_Green_uniformization_of_four_frozen_plateau_radius_metrics as g

base = g.base
orders = g.base_orders
J = g.scalar_jets
mul = g.product
unary = g.unary


def smooth(a):
    def value(x):
        y = np.clip(x, 0., 1.)
        return y**3*(10-15*y+6*y*y)
    def first(x):
        y = np.clip(x, 0., 1.)
        return 30*y*y*(1-y)**2
    def second(x):
        y = np.clip(x, 0., 1.)
        return 60*y*(1-y)*(1-2*y)
    return unary(a, value, first, second)


def rec(x):
    return unary(x, lambda y: 1/y, lambda y: -1/y**2, lambda y: 2/y**3)


def root(x):
    return unary(x, np.sqrt, lambda y: .5/np.sqrt(y), lambda y: -.25/y**1.5)


def asinh(x):
    return unary(x, np.arcsinh, lambda y: 1/np.sqrt(1+y*y),
                 lambda y: -y/(1+y*y)**1.5)


def circle_constants(u, waist):
    # Original material arclength, increasing on one half; the second is an exact half turn.
    half = np.floor(u/np.pi).astype(int)
    target = u-half*np.pi
    lo = np.zeros_like(u)
    hi = lo+np.pi
    angle = target.copy()
    for _ in range(45):
        v, xyz = waist.point(angle)
        error = target-v
        active = abs(error)>3e-15
        if not np.any(active):
            break
        lo = np.where(active & (error>0), angle, lo)
        hi = np.where(active & (error<0), angle, hi)
        new = angle+error/density(angle)
        angle = np.where(active, np.where((lo<new)&(new<hi), new, (lo+hi)/2), angle)
    v, xyz = waist.point(angle)
    if np.max(abs(v-target))>3e-13:
        raise ValueError('Original arclength inverse failed')
    sign = np.where(half%2==0,1.,-1.)[:,None]
    x = xyz[:,:2]*sign
    e = np.stack((-np.sin(angle),np.cos(angle)),axis=1)*sign
    a = -np.stack((np.cos(angle),np.sin(angle)),axis=1)*sign/density(angle)[:,None]
    det = lambda x,y: x[:,0]*y[:,1]-x[:,1]*y[:,0]
    s = base.dot(x,x); first=base.dot(x,e)
    sj = J(s[None]);sj[2]=2*first;sj[5]=2*(1+base.dot(x,a))
    beta=J((u+np.angle((x[:,0]+1j*x[:,1])*np.exp(-1j*u)))[None])
    beta[2]=det(x,e)/s
    beta[5]=det(x,a)/s-2*first*beta[2,0]/s
    return sj,beta,np.stack((x,e,a)),float(abs(v-target).max())


def density(theta):
    distance = np.abs((theta % np.pi) - np.pi / 2)
    y = (distance - .09) / .03
    q = np.ones_like(y)
    q[y >= 1] = 0.
    interior = (0 < y) & (y < 1)
    x = y[interior]
    q[interior] = expit(1 / x - 1 / (1 - x))
    return .36 + (.64 * np.pi / .21) * q


class OriginalWaist:
    def __init__(self, order):
        self.x, self.w = roots_legendre(order)
        self.cuts = np.pi / 2 + np.array([-np.pi / 2, -.12, -.09, .09, .12, np.pi / 2])
        self.full = [np.zeros(3)]
        for a, b in zip(self.cuts[:-1], self.cuts[1:], strict=True):
            self.full.append(self.full[-1] + self.integral(a, np.array([b]))[0])
        self.full = np.array(self.full)
        self.A = -.5 * self.full[-1, 1]
        self.B = self.point(np.array([np.pi / 2]))[1][0, 1]

    def integral(self, a, b):
        h = (b - a) * .5
        raw = a + h[:, None] * (1 + self.x)
        w = density(raw) * self.w * h[:, None]
        return np.stack((w.sum(1), -(w*np.sin(raw)).sum(1), (w*np.cos(raw)).sum(1)), axis=1)

    def point(self, angles):
        if np.any(angles < 0) or np.any(angles > np.pi):
            raise ValueError('angle outside the registered upper half-period')
        idx = np.searchsorted(self.cuts[1:-1], angles, side='right')
        ans = np.empty((len(angles), 3))
        for j in np.unique(idx):
            take = (idx == j)
            ans[take] = self.full[j] + self.integral(self.cuts[j], angles[take])
        return ans[:, 0], np.column_stack((self.A + ans[:, 1], ans[:, 2], np.full(len(ans), .01)))



class AngularSpline:
    """Evaluate the fixed bicubic/Fourier field at tensor or variable radial labels."""
    def __init__(self,r,values,u,kind,total):
        self.r,self.u,self.T,self.kind=r,u,total,kind
        ar = values.shape[1]
        if ar%2:
            raise ValueError('Mirror symmetrization expects an even source angular grid')
        s = (values+np.roll(values,ar//2,axis=1))/2
        s = (s + (1 if kind=='eta' else -1)*s[:,(-np.arange(ar))%ar])/2
        self.mirror_change=float(abs(s-values).max())
        self.remainder=0.
        if kind=='eta':
            self.remainder=float(abs(s[-1]).max())
            s[-1]=0.
        if kind=='phase':
            self.remainder=float(abs(s[0]).max())
            s[0]=0.
        c=g.coeff(s,1); k=np.arange(c.shape[1])
        ph=np.exp(1j*k[:,None]*u)
        self.columns=[]
        for j in range(3):
            y=(c @ (ph*(1j*k[:,None])**j)).real
            z=np.zeros_like(u)
            bc=((1,z),(2,z+(j==0))) if kind=='eta' else ((1,z),(1,z))
            self.columns.append(CubicSpline(r,y,axis=0,bc_type=bc).c)
    def get(self,t,i,j):
        r=np.broadcast_to(1-t/self.T,np.broadcast_shapes(t.shape,(1,len(self.u))))
        ix=np.clip(np.searchsorted(self.r,r,side='right')-1,0,len(self.r)-2)
        dx=r-self.r[ix]; a,b,c,d=self.columns[j][:,ix,np.arange(len(self.u))]
        if i==0: v=((a*dx+b)*dx+c)*dx+d
        elif i==1: v=(3*a*dx+2*b)*dx+c
        else: v=6*a*dx+2*b
        f=(-1/self.T)**i
        if self.kind=='eta':
            v=-v
            if j==0:
                v=v+([-np.log(r),-1/r,1/r**2][i])
        elif i==0 and j==0: v=v+self.u
        elif i==0 and j==1: v=v+1.
        return v*f
    def jets(self,t):
        return np.array([self.get(t,i,j) for i,j in orders])


def sym_material(mat,r,u):
    fs = mat.material(r,u)
    vs=np.array([fs[key] for key in g.names[:6]])
    sym=vs.copy()
    # This small projection defines one invariant scalar even for imperfect archived donor frames.
    for sig,shift in ((-1,0),(1,np.pi),(-1,np.pi)):
        other=mat.material(r,sig*u+shift)
        for k,(_,j) in enumerate(orders):
            sym[k]+=other[g.names[k]]*(sig**j)
    sym/=4
    return sym,fs['p'],[float(abs(a-b).max()) for a,b in zip(vs,sym,strict=True)]


def sj_const(v):
    return np.array([v,np.zeros_like(v),np.zeros_like(v),np.zeros_like(v),
                     np.zeros_like(v),np.zeros_like(v)])


def cylindrical_eta(t,sj):
    return asinh(mul(J(t,0),rec(root(sj))))


def edge_data(E,sj,left,right):
    t=np.array([[left]])
    a=cylindrical_eta(t,sj)
    d=rec(root(sj+J(t*t)))
    dd=mul(-left*mul(d,d),d)
    L=right-left
    return L,[(s[0],s[2],s[5]) for s in (a,d,dd)],[
        [E.get(np.array([[right]]),i,j) for j in range(3)] for i in range(3)]


def bridge_eta(E,t,sj,left,right,n):
    L,l,r=edge_data(E,sj,left,right)
    centers=[]
    cs=[]
    for j in range(3):
        delta=r[0][j]-l[0][j]
        a=L*l[1][j]; b=a+L*L*l[2][j]/n
        e=L*r[1][j]; d=e-L*L*r[2][j]/n
        c=((n+1)*delta-(a+b+d+e))/(n-3)
        cs.append(np.concatenate([a,b,c,d,e],axis=0))
        centers.append(l[0][j])
    x=np.clip((t-left)/L,0,1)
    ids=(0,1,n-1,n)
    def ber(m,j):
        return (comb(m,j)*x**j*(1-x)**(m-j)) if 0<=j<=m else np.zeros_like(x)
    def vec(parts,total):
        return np.concatenate([parts[0],parts[1],total-sum(parts),parts[2],parts[3]],axis=1)
    V=vec([betainc(j+1,n-j+1,x)/(n+1) for j in ids],x)
    D=vec([ber(n,j)/L for j in ids],np.ones_like(x)/L)
    DD=vec([n*(ber(n-1,j-1)-ber(n-1,j))/L**2 for j in ids],np.zeros_like(x))
    C=np.array([V@cs[0]+centers[0],D@cs[0],V@cs[1]+centers[1],
                DD@cs[0],D@cs[1],V@cs[2]+centers[2]])
    true=cylindrical_eta(t,sj); raw=E.jets(t)
    C=np.where((t<=left)[None],true,np.where((t>=right)[None],raw,C))
    return C,float(cs[0].min()),float((r[0][0]-l[0][0]).min())


def angular_mask(u,hard,outer):
    delta=(u%np.pi)-np.pi/2
    d=J(abs(delta)[None]);d[2]=np.sign(delta)
    return J(np.ones_like(d[0]))-smooth((d-J(np.full_like(d[0],hard)))/(outer-hard))


def inverse_comp(E,P,t,eta,base_eta,right,need):
    # At unchanged labels composition reduces to the identity in both derivatives.
    z=np.broadcast_to(t,eta.shape[1:]).copy()
    low=np.zeros_like(z);high=np.full_like(z,right)
    active=need & (abs(eta[0]-base_eta[0])>1e-14)
    for _ in range(44):
        if not np.any(active): break
        y=E.get(z,0,0)-eta[0]
        active=active & (abs(y)>8e-14)
        if not np.any(active): break
        low=np.where(active&(y<0),z,low); high=np.where(active&(y>0),z,high)
        step=z-y/E.get(z,1,0)
        z=np.where(active,np.where((step>low)&(step<high),step,.5*(high+low)),z)
    F=E.jets(z);Q=P.jets(z)
    res=float(np.max(np.where(need,abs(F[0]-eta[0]),0)))
    if res>2e-11 or np.min(F[1])<=0:
        raise ValueError('Inverse latitude outside monotone chart')
    xt=eta[1]/F[1]; xu=(eta[2]-F[2])/F[1]
    xtt=(eta[3]-F[3]*xt**2)/F[1]
    xtu=(eta[4]-(F[3]*xu+F[4])*xt)/F[1]
    xuu=(eta[5]-F[3]*xu**2-2*F[4]*xu-F[5])/F[1]
    return np.array([Q[0],Q[1]*xt,Q[1]*xu+Q[2],Q[3]*xt**2+Q[1]*xtt,
                     (Q[3]*xu+Q[4])*xt+Q[1]*xtu,
                     Q[3]*xu**2+2*Q[4]*xu+Q[5]+Q[1]*xuu]),res
def phase_read(G):
    a,b,c=G
    det=a*c-b*b
    if np.any(det<=0):
        return dict(valid=False)
    n=G.shape[-1]
    worst=0.;common=0.;where=None
    for j in range(1,n//4+1):
        aa,bb,cc=np.roll(G,-j,axis=2)
        tr=(c*aa+a*cc-2*b*bb)/det
        d=(aa*cc-bb*bb)/det
        x=.5*(tr+np.sqrt(np.maximum(0,tr*tr-4*d)))
        y=d/x
        err=np.maximum(x-1,1-y)
        i=np.unravel_index(np.argmax(err),err.shape)
        if err[i]>worst: worst=float(err[i]);where=[int(i[0]),int(i[1]),j]
        ro=np.maximum(x,1/y)
        common=max(common,float(np.max((ro-1)/(ro+1))))
    return dict(valid=True,max_relative_to_initial=worst,pairwise_common_metric_lower=common,
                worst_indices=where,sampled_phase_count=n//4,angle_spacing=2*np.pi/n)


def curve_patch_metric(W,t,u,xyz,radius,hard,left):
    active=(abs((u%np.pi)-np.pi/2)<hard-1e-9)
    rows=t[:,0]<left-1e-10
    if not active.any() or not rows.any(): raise ValueError('Missing protected patch samples')
    x,e,a=xyz
    s=(len(t),len(u))
    def planar(y,h):
        return np.concatenate((np.broadcast_to(y,s+(2,)),np.broadcast_to(h,s)[...,None]),axis=2)
    zero=np.zeros_like(x)
    reference=[planar(x,t),planar(zero,1),planar(e,0),planar(zero,0),planar(zero,0),planar(a,0)]
    errs=[float(np.max(np.linalg.norm((v-ref)[rows][:,active],axis=2)))
          for v,ref in zip(W,reference,strict=True)]
    return dict(exact_position_and_sixjet_sample_comparison=errs,
                protected_material_samples=int(rows.sum()*active.sum()),
                material_length_slack=2*hard-np.pi/2,circle_radius=radius)


class Layout:
    def __init__(self,mat,state,waist,t,u):
        self.mat,self.waist,self.t,self.u=mat,waist,t[:,None],u
        r=1-t/mat.total
        if np.any(r<=0): raise ValueError('Use a regular point grid and the archived polar Cartesian jet')
        self.E=AngularSpline(state['r_nodes'],state['green_regular_nodes'],u,'eta',mat.total)
        self.P=AngularSpline(state['r_nodes'],state['phase_periodic_nodes'],u,'phase',mat.total)
        self.E0=self.E.jets(self.t); self.P0=self.P.jets(self.t)
        self.sj,self.beta,self.xyz,self.inv_error=circle_constants(u,waist)
        self.w,self.p,self.symmetry=sym_material(mat,r,u)
        # Use only true waist data to remove the tiny radius discrepancy in the rigid subpatch.
        # The same finite scalar is used on both hemispheres and goes back to the incoming radius.
        f0,_,_=sym_material(mat,np.array([1.]),u)
        delta=J(self.sj[0]*.5-f0[0])
        delta[2]=.5*self.sj[2]-f0[2];delta[5]=.5*self.sj[5]-f0[5]
        self.radius_delta=delta
        self.correction=mul(delta,J(np.ones_like(self.t))-smooth((J(self.t,0)-J(np.full_like(self.t,.009)))/.057))
        self.oldR=root(2*self.w)
        self.raw=self.make(self.E0,self.P0,self.oldR)
    @staticmethod
    def make(eta,theta,radius):
        z=unary(eta,np.tanh,lambda x:1/np.cosh(x)**2,
                lambda x:-2*np.tanh(x)/np.cosh(x)**2)
        h=unary(eta,lambda x:1/np.cosh(x),lambda x:-np.tanh(x)/np.cosh(x),
                lambda x:(1-2/np.cosh(x)**2)/np.cosh(x))
        s=unary(theta,np.sin,np.cos,lambda x:-np.sin(x))
        c=unary(theta,np.cos,lambda x:-np.sin(x),lambda x:-np.cos(x))
        return np.stack([mul(radius,mul(h,c)),mul(radius,mul(h,s)),mul(radius,z)],axis=-1)
    def measure(self,opt):
        t,u=self.t,self.u; E,P=self.E,self.P
        left,right=opt['t0'],opt['t1']; hard=opt['hard_half_angle']
        one=J(np.ones_like(t+u))
        mu=angular_mask(u,hard,opt['outer_half_angle'])
        C,coef,height=bridge_eta(E,t,self.sj,left,right,opt['degree'])
        if coef<=0: return dict(status='nonpositive Bernstein density',minimum_coefficient=coef),None
        eta=self.E0+mul(mu,C-self.E0)
        az0=P.jets(np.zeros((1,1)))
        anchor=J(az0[0]);anchor[2]=az0[2];anchor[5]=az0[5]
        beta=self.beta if opt['global_beta'] else anchor+mul(mu,self.beta-anchor)
        if beta[2].min()<=0: return dict(status='nonpositive angular anchor',min_beta_u=beta[2].min()),None
        y0,y1=opt['eta0'],opt['eta1']
        if np.max(np.arcsinh(left/np.sqrt(self.sj[0])))>=y0:
            raise ValueError('Protected strip reaches latitude blending region')
        a=one-smooth((eta-J(np.full_like(eta[0],y0)))/(y1-y0))
        need=(a[0]<1)&(t<right)
        angular,res=inverse_comp(E,P,t,eta,self.E0,right,need)
        theta=angular+mul(a,beta-angular)
        newR=root(2*(self.w+self.correction))
        W=self.make(eta,theta,newR)
        phys,fields=base.world_forms(*W,self.p);first=fields['first'];second=fields['second']
        jac=eta[1]*theta[2]-eta[2]*theta[1]
        idx=np.unravel_index(np.argmin(jac),jac.shape)
        # Every unordered same-ring pair is reached by some moving interval of length pi/2.
        phases=phase_read(first)
        r2=base.dot(W[0],W[0])
        waist_err=curve_patch_metric(W,t,u,self.xyz,.36+.64*np.pi/.21,hard,left)
        raw_required=curve_patch_metric(self.raw,t,u,self.xyz,.36+.64*np.pi/.21,hard,left)
        change=[float(np.linalg.norm(new-old,axis=-1).max()) for new,old in zip(W,self.raw,strict=True)]
        area=np.linalg.norm(np.cross(W[2],W[1]),axis=-1)
        N=np.cross(W[2],W[1])/np.maximum(area,1e-40)[...,None]
        sup=base.dot(W[0],N); aa,bb,cc=first; h,j,k=second
        tr=(cc*h+aa*k-2*bb*j)/np.maximum(area**2,1e-40)
        K=(h*k-j*j)/np.maximum(area**2,1e-40)
        kp=.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr*tr-K))
        def extremum(f,fn):
            ir,iu=np.unravel_index(fn(f),f.shape)
            return [float(f[ir,iu]),float(t[ir,0]),float(u[iu])]
        recd=dict(status='finite map measured',options=opt,geometry=phys,
                  bernstein_min=coef,endpoint_latitude_gap=height,minimum_beta_u=float(beta[2].min()),
                  inverse_residual=res,angular_change_from_raw=np.max(abs(theta[0]-self.P0[0])),
                  minimum_latitude_speed=float(eta[1].min()),minimum_chart_jacobian=float(jac[idx]),
                  jacobian_worst=[float(t[idx[0],0]),float(u[idx[1]])],
                  observed_all_phase=phases,rigid_patch=waist_err,raw_necessary_patch_correction=raw_required,delta_sixjet_max=change,
                  maximum_curvature_and_t_u=extremum(kp,np.argmax),minimum_support_and_t_u=extremum(sup,np.argmin),
                  maximum_radius_and_t_u=extremum(np.sqrt(r2),np.argmax))
        arrays=dict(t=t[:,0],u=u,physical_jets=W,first=first,second=second,curvature=kp,support=sup,
                    corrected_spherical_chart_jets=np.stack([eta,theta]),radius_jets=newR,
                    input_radius_symmetry_changes=np.asarray(self.symmetry))
        return recd,arrays
    def baseline(self):
        met,forms=base.world_forms(*self.raw,self.p)
        return dict(geometry=met,all_phases=phase_read(forms['first']),radius_projection=self.symmetry,
                    angle_projection=[self.E.mirror_change,self.P.mirror_change],
                    enforced_equator_and_pole=[self.E.remainder,self.P.remainder],
                    true_waist_error_in_half_squared_radius_jets=np.max(abs(self.radius_delta),axis=(1,2)),
                    maximum_original_arclength_inverse_residual=self.inv_error)


def station_grid(mat,opts,n,shift):
    tt=np.linspace(0.,mat.total,n,endpoint=False)+shift*mat.total/n
    joins=np.unique([.009,.066,mat.cyl,mat.tl,mat.tr]+[v[k] for v in opts for k in ('t0','t1')])
    marks=np.unique(np.r_[0.,.002,.004,.006,.008,tt,joins,joins-.00013,joins+.00019,
                          mat.total*(1-1e-4),mat.total*(1-1e-3)])
    return marks[(marks>=0)&(marks<mat.total)]


def ranking(rec):
    # Search and independent physical validation both use the full six physical jets.
    if rec['status']!='finite map measured': return (float('inf'),)*3
    geo=rec['geometry'];chart=rec['minimum_chart_jacobian']
    curvature=geo['max_abs_principal_regular']
    if chart<=0 or curvature is None or geo['degenerate_parameter_points']:return (float('inf'),)*3
    slack=min(1-.30*curvature,(geo['minimum_actual_origin_support']-.30)/.30,
              (1.49-geo['maximum_actual_radius'])/1.49)
    return (max(0.,-slack),geo['target_metric_max_relative'],rec['observed_all_phase']['pairwise_common_metric_lower'])


def main():
    parser=argparse.ArgumentParser()
    for name in ('config','prior-config','shoulder','disk','parent-return','state','response','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    o=parser.parse_args();cfg=json.loads(o.config.read_bytes());parent=json.loads(o.parent_return.read_bytes())
    prior=json.loads(o.prior_config.read_bytes());out=o.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();rep=dict(status='entered',Green_solves=0,forced_systems_repeated=0,
                                         donor_solves=0,candidates=[],independent=[])
    def save():
        rep['science_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(base.clean(rep),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    try:
        for file,key in ((o.state,'state_sha256'),(o.response,'response_sha256'),(o.parent_return,'parent_sha256')):
            if base.digest(file)!=cfg[key]: raise ValueError('Unexpected input '+key)
        if parent['held_candidate']['physical']['field']['sha256']!=cfg['state_sha256'] or parent[
                'derivative_archive']['sha256']!=cfg['response_sha256']:
            raise ValueError('Returned fields disagree with the actual fourteenth entry')
        with np.load(o.response,allow_pickle=False) as resp:
            rep['inherited_response']={k:list(resp[k].shape) for k in resp.files}
        with np.load(o.state,allow_pickle=False) as npz:
            state={k:npz[k] for k in ('r_nodes','green_regular_nodes','phase_periodic_nodes','controls')}
        if not np.array_equal(state['controls'],np.array(parent['held_candidate']['controls'])):
            raise ValueError('Radius parameters differ from the frozen candidate')
        D=base.Donors(o,prior);mat=g.Complete(D,state['controls'],prior);ww=OriginalWaist(96);w2=OriginalWaist(128)
        pole_green=float(np.mean(state['green_regular_nodes'][0]))
        pole_radius=float(state['controls'][-1]);pole_scale=2*pole_radius*np.exp(pole_green)/mat.total
        wp,_,_=sym_material(mat,np.array([0.]),np.array([0.,np.pi/4,np.pi/2]))
        curve=(4*pole_radius*np.exp(2*pole_green)/mat.total**2-wp[3,0]/pole_radius)/pole_scale**2
        mix=curve[1]-(curve[0]+curve[2])/2
        rep['new_mirror_projected_pole']=dict(origin_support=pole_radius,radius=pole_radius,
                input_G_angular_range=float(np.ptp(state['green_regular_nodes'][0])),
                metric_factor=pole_scale**2,cartesian_principal=np.linalg.eigvalsh([[curve[0],mix],[mix,curve[2]]]))
        rep['source_geometry']=dict(A=ww.A,B=ww.B,axis_material_floor=ww.A-ww.B,
               second_quadrature=[w2.A,w2.B],sweep_margin=.18*(.36+.64*np.pi/.21)-np.pi/2,
               parent_reference_cartesian_pole=parent['held_candidate']['physical']['pole_cartesian_principal_curvatures'])
        opts=cfg['candidates'];rep['status']='parents restored';save()
        shortlist=[]
        for index,(nr,nu,radial_shift,angular_shift) in enumerate(cfg['layouts']):
            if index==0: ids=range(len(opts))
            else: ids=shortlist
            t=station_grid(mat,opts,nr,radial_shift);u=(np.arange(nu)+angular_shift)*2*np.pi/nu
            lay=Layout(mat,state,ww,t,u)
            rep['baseline_'+str(index)]=lay.baseline();save()
            rows=[]
            for j in ids:
                result,arrays=lay.measure(opts[j]);result['id']=j
                if arrays is not None:
                    if angular_shift==0:
                        ir=int(np.argmin(abs(t)))
                        if t[ir]==0 and nu%4==0:
                            ax=arrays['physical_jets'][0,ir,np.arange(4)*(nu//4)]
                            expected=np.array([[ww.A,0,0],[0,ww.B,0],[-ww.A,0,0],[0,-ww.B,0]])
                            result['four_waist_axes']=dict(positions=ax,position_error=base.normmax(ax-expected),
                                material_floor=.5*(np.linalg.norm(ax[2]-ax[0])-np.linalg.norm(ax[3]-ax[1])))
                    result['field']=base.archive(out/('map-%d-%d.npz'%(index,j)),**arrays)
                rows.append(result);rep['independent' if index else 'candidates'].append(result);save()
            if not index:
                ok=sorted((r for r in rows if np.isfinite(ranking(r)[0])),key=ranking)
                shortlist=[r['id'] for r in ok[:cfg['keep']]]
                rep['shortlist']=shortlist;save()
        rep['scope']='Face and angular/radial measurements are finite. The complete small-patch physical field is represented by the state and the displayed map construction. Marks were not placed. Protected single-patch data do not establish a common metric.'
        rep['status']='completed independent physical reads' if shortlist else 'held before map ranking'
        save();print('SINGLE_PATCH_RETURN',json.dumps(base.clean(rep),allow_nan=False),flush=True)
    except Exception as exc:
        rep.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':
    main()
