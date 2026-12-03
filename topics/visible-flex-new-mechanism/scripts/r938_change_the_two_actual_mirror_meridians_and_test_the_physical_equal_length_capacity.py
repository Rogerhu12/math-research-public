"""Change both mirror meridians in physical space and measure their finite length capacity."""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq, minimize
from scipy.special import roots_legendre

import r938_calibrate_the_true_free_waist_speed_and_fit_the_single_patch_sphere_against_a_frozen_metric as parent

prev, old, donor = parent.prev, parent.old, parent.donor
terms = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def dot(a,b):
    return np.sum(a*b,axis=-1)


class PhysicalFamily:
    """Cartesian horizontal/vertical multipliers, all affine in the chosen coefficients."""
    def __init__(self,S,z,opt):
        self.S,self.z,self.n=S,z,opt['radial_modes']
        self.required_radius=.2*opt['origin_limit']
        self.left=max(S.left,S.opt['t0'],opt['left'])
        self.right=opt['right_fraction']*S.T
        self.knots=np.r_[np.zeros(3),np.linspace(0,1,self.n+4),np.ones(3)]
        # clamped cubic, n+6 functions, first/last 3 omitted.
        self.spline=BSpline(self.knots,np.eye(self.n+6)[:,3:-3],3,extrapolate=False)
        self.size=6*self.n

    def basis(self,t,u):
        t,u=np.broadcast_arrays(t,u)
        x=(t-self.left)/(self.right-self.left)
        inner=((x>=0)&(x<=1))[...,None]
        b=[self.spline(np.clip(x,0,1),nu=i)*inner/(self.right-self.left)**i for i in range(3)]
        v=np.sin(u)**2;du=np.sin(2*u);ddu=2*np.cos(2*u)
        a=np.stack(((1-v)**2,2*v*(1-v),v**2),axis=-1)
        av=np.stack((-2*(1-v),2-4*v,2*v),axis=-1)
        aa=[a,av*du[...,None],av*ddu[...,None]+du[...,None]**2*np.array([2.,-4.,2.])]
        return [(aa[j][...,None]*b[i][...,None,:]).reshape(x.shape+(3*self.n,)) for i,j in terms]

    def deformation(self,W,t,u,c):
        terms0=self.basis(t,u)
        ab=np.stack([B@c.reshape(2,-1).T for B in terms0])
        ab=np.stack((ab[...,0],ab[...,0],ab[...,1]),axis=-1)
        ab[0]+=1.
        return prev.product(ab,W)

    def original_shape(self,W,t,u):
        f=self.S.split(self.z)[0]
        return prev.radial_xyz(W,self.S.jet(f,t,u,'height'))

    def material(self,W,t,u,c):
        grid=prev.Grid(self.S,t,u,self.deformation(W,t,u,c))
        return grid,grid.evaluate(self.z,True)


def columns(model,W,t,u):
    # W is the already deformed parent's real position in its original material labels.
    # Keep physical frame components last for NumPy vector calculus.
    n=W.shape[1];m=model.size
    B=model.basis(t,u)
    rv=[]
    for j in range(m):
        k=j%(m//2);sel=np.array([1.,1.,0.]) if j<m//2 else np.array([0.,0.,1.])
        f=np.stack([q[:,k] for q in B])
        rv.append(prev.product(f[...,None],W)*sel)
    return np.stack(rv,axis=-2)


def panels(S,family,order):
    ends=np.unique(np.r_[0.,S.left,S.right,S.T,S.opt['t0'],S.opt['t1'],.01,
        S.mat.tl,S.mat.tr,.066,S.left+S.knots*(S.right-S.left),
        (1-S.state['r_nodes'])*S.T,S.mat.shoulder.s.x,S.mat.disk.s.x,np.linspace(0.,S.T,65),
        family.left+(family.right-family.left)*family.knots])
    ends=ends[(ends>=0)&(ends<=S.T)]
    ends=ends[np.r_[True,np.diff(ends)>1.e-12]]
    if S.T-ends[-1]<1.e-12:ends[-1]=S.T
    q,w=roots_legendre(order);half=.5*np.diff(ends)
    return (.5*(ends[1:]+ends[:-1])[:,None]+half[:,None]*q).ravel(),(half[:,None]*w).ravel()


class Lengths:
    def __init__(self,model,order):
        t,self.w=panels(model.S,model,order);self.t=t;self.required_radius=model.required_radius
        u=np.array([0.,np.pi/2])
        grid=parent.actual_grid(model.S,t,u)
        y=model.original_shape(grid.W,t[:,None],u[None,:])
        self.tangent=y[1]
        h=model.basis(t[:,None],u[None,:])
        raw=y[0][...,None,:]*h[1][...,None]+y[1][...,None,:]*h[0][...,None]
        self.d=np.concatenate((raw*np.array([1.,1.,0.]),raw*np.array([0.,0.,1.])),axis=-2)

    def read(self,c):
        T=self.tangent+np.einsum('tukj,k->tuj',self.d,c,optimize=True)
        norm=np.linalg.norm(T,axis=-1)
        grad=np.einsum('t,tuj,tukj->uk',self.w,T/np.maximum(norm,1e-14)[...,None],self.d,optimize=True)
        return self.w@norm,grad


def report_lengths(v,c):
    l,j=v.read(c)
    tangent=v.tangent+np.einsum('tukj,k->tuj',v.d,c,optimize=True)
    # In the two mirror planes the outward horizontal coordinates are +x and +y.
    radial=np.stack((tangent[:,0,0],tangent[:,1,1]),axis=1)
    vertical=tangent[...,2]
    waist=-(v.w@radial);rise=v.w@vertical
    outward=v.w@np.maximum(radial,0.);down=v.w@np.maximum(-vertical,0.)
    rho=v.required_radius;H0,H1=rise
    lower=np.hypot(waist[0]-rho,H0-rho)+np.pi*rho/2
    upper=waist[1]+H1+2*(outward[1]+down[1])-rho*(2-np.pi/2)
    return dict(lengths=l.tolist(),gap=float(l[0]-l[1]),tolerance=float(abs(l[0]**2-l[1]**2)/(l@l)),
        endpoint_displacements=dict(waist_radii=waist.tolist(),vertical_rise=rise.tolist()),
        outward_horizontal_travel=outward.tolist(),downward_travel=down.tolist(),
        under_target_curvature_assumption=dict(radius=rho,long_length_lower=float(lower),short_length_upper=float(upper),
            required_short_backtracking_for_equal_lengths=float(max(0.,(lower-waist[1]-H1+rho*(2-np.pi/2))/2)),
            actual_short_backtracking=float(outward[1]+down[1])),
        minmax_directional_derivatives=[float(j.min()),float(j.max())])


def samples(model,t,u):
    g=parent.actual_grid(model.S,t,u)
    y=model.original_shape(g.W,np.asarray(t)[:,None],np.asarray(u)[None,:])
    tv,uv=np.broadcast_arrays(np.asarray(t)[:,None],np.asarray(u)[None,:])
    return y.reshape(6,-1,3),tv.ravel(),uv.ravel()


class Guard:
    """The smaller eigenvalue of each signed Loewner matrix in a fixed orthonormal basis."""
    def __init__(self,model,y,t,u,radius):
        self.y=y;self.d=columns(model,y,t,u);self.radius=radius;self.cache=None
        E=dot(y[1],y[1]);F=dot(y[1],y[2]);G=dot(y[2],y[2])
        self.base=np.linalg.inv(np.linalg.cholesky(np.stack((E,F,F,G),axis=-1).reshape(-1,2,2)))
        self.t,self.u=t,u

    def read(self,c):
        if self.cache is not None and np.array_equal(c,self.cache[0]):return self.cache[1:]
        D=self.d
        W=self.y+np.einsum('inkj,k->inj',D,c,optimize=True)
        X,T,U=W[:3];cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1)
        den=np.maximum(area,1e-13);N=cross/den[:,None]
        dc=np.cross(D[2],T[:,None,:])+np.cross(U[:,None,:],D[1])
        dn=(dc-dot(dc,N[:,None,:])[...,None]*N[:,None,:])/den[:,None,None]
        I=np.stack((dot(T,T),dot(T,U),dot(U,U)),axis=-1)
        dI=np.stack((2*dot(D[1],T[:,None,:]),dot(D[1],U[:,None,:])+dot(D[2],T[:,None,:]),
                      2*dot(D[2],U[:,None,:])),axis=-1)
        II=np.stack([dot(v,N) for v in W[3:]],axis=-1)
        dII=np.stack([dot(dn,v[:,None,:])+dot(D[j],N[:,None,:]) for j,v in enumerate(W[3:],3)],axis=-1)
        R=self.radius;rho=.2*R
        rr=np.linalg.norm(X,axis=-1);sup=dot(X,N)
        vals=[(R-rr)/R,(sup-rho)/rho]
        deriv=[-dot(D[0],X[:,None,:])/(R*np.maximum(rr,1e-13)[:,None]),
               (dot(D[0],N[:,None,:])+dot(dn,X[:,None,:]))/rho]
        for sign in (-1,1):
            H=I+sign*rho*II;dH=dI+sign*rho*dII
            Z=H[:,[0,1,1,2]].reshape(-1,2,2)
            ev,vec=np.linalg.eigh(self.base@Z@self.base.swapaxes(1,2))
            q=(self.base.swapaxes(1,2)@vec[:,:,:1])[:,:,0]
            vel=np.stack((q[:,0]**2,2*q[:,0]*q[:,1],q[:,1]**2),axis=-1)
            vals.append(ev[:,0]);deriv.append(np.einsum('nki,ni->nk',dH,vel))
        value=np.concatenate(vals);jac=np.vstack(deriv)
        self.cache=(c.copy(),value,jac)
        return value,jac


def solve_capacity(length,guard,model,opt,out,report,save):
    m=model.size;zero=np.zeros(m);bounds=[tuple(opt['bounds'])]*m
    longer,shorter=0,2
    group=np.tile(np.repeat(np.arange(3),model.n),2)
    def objective(c):
        ell,j=length.read(c)
        return ell[0],j[0]
    onlylong=[b if g==longer else (0.,0.) for b,g in zip(bounds,group)]
    mini=minimize(objective,zero,jac=True,method='L-BFGS-B',bounds=onlylong,
                  options={'maxiter':160,'ftol':1e-13,'gtol':2e-9})
    xl=mini.x;l,j=length.read(xl)
    blo=np.array([v[0] for v in onlylong]);bhi=np.array([v[1] for v in onlylong])
    supporting=float(l[0]+np.sum(j[0]*(np.where(j[0]>0,blo,bhi)-xl)))
    report['long_box_minimum']=dict(success=bool(mini.success),message=str(mini.message),
            achieved=float(l[0]),linear_tangent_lower=supporting,scope='Convex finite quadrature over the stated coefficient box; geometry omitted.')
    # Witnesses increase the short material arc. The sign of the first
    # variation picks a box corner; a smooth radial-bulge ray is independent.
    base,j0=length.read(zero)
    gradient=np.where(group==shorter,np.where(j0[1]>=0,opt['bounds'][1],opt['bounds'][0]),0.)
    bulge=np.zeros(m);bulge[2*model.n:3*model.n]=opt['bounds'][1]
    zs=[('unchanged',zero),('long-shortening',xl)]
    rays=[]
    for name,xs in [('short-tangent',gradient),('short-horizontal',bulge)]:
        for joint in (False,True):
            start=xl if joint else zero
            def f(v):return np.diff(length.read(start+v*xs)[0])[0]
            fl,fr=f(0.),f(1.)
            rr=dict(name=name,joint=joint,gap_start=float(-fl),gap_end=float(-fr))
            if fl*fr<=0:
                v=brentq(f,0.,1.,xtol=2e-13);c=start+v*xs
                rr.update(root=float(v),lengths=report_lengths(length,c))
                zs.append((name+('-joint' if joint else '-short'),c))
            rays.append(rr)
    report['rays']=rays;report['capacity_states']=[]
    for k,c in zs:
        vg,_=guard.read(c)
        report['capacity_states'].append(dict(name=k,length=report_lengths(length,c),worst_G=float(vg.min()),
           file=old.record(out/(k+'-capacity.npz'),coefficients=c)))
    save()
    # All middle-angle coefficients are free in the nonlinear solves. For
    # the hard equality branch the slack reports which geometric margin was paid.
    eq=[q for q in zs if 'joint' in q[0] or q[0].endswith('-short')]
    def severity(c):return max(0.,-float(guard.read(c)[0].min()))
    seed=min(eq,key=lambda k:severity(k[1]))[1] if eq else xl
    options=[('geometry-first',zero),('equal-length',seed)]
    candidates=list(zs)
    for name,x0 in options:
        hard=(name=='equal-length')
        def val(q):
            ell,j=length.read(q[:-1]);gap=(ell[0]-ell[1])/base[0]
            reg=opt['regularization']*np.mean(q[:-1]**2)
            value=q[-1]*(1 if hard else opt['slack_penalty'])+reg+(0 if hard else gap**2)
            deriv=2*opt['regularization']*q[:-1]/m
            if not hard:deriv=deriv+2*gap*(j[0]-j[1])/base[0]
            return value,np.r_[deriv,1 if hard else opt['slack_penalty']]
        def con(q):return guard.read(q[:-1])[0]+q[-1]
        def cj(q):
            M=guard.read(q[:-1])[1]
            return np.column_stack((M,np.ones(len(M))))
        def eql(q):
            ell,j=length.read(q[:-1]);return (ell[0]-ell[1])/base[0]
        def eqj(q):
            ell,j=length.read(q[:-1]);return np.r_[(j[0]-j[1])/base[0],0.]
        constraints=[dict(type='ineq',fun=con,jac=cj)]
        if hard:constraints.append(dict(type='eq',fun=eql,jac=eqj))
        q0=np.r_[x0,severity(x0)+1e-8]
        sol=minimize(val,q0,jac=True,bounds=bounds+[(0.,None)],constraints=constraints,method='SLSQP',
                     options={'maxiter':opt['iterations'],'ftol':3.e-9})
        c=sol.x[:-1]
        if not np.all(np.isfinite(c)):raise ValueError('Nonfinite shape candidate')
        record=dict(name=name,status=int(sol.status),message=str(sol.message),iterations=int(sol.nit),
            working_slack=float(sol.x[-1]),true_working_violation=severity(c),length=report_lengths(length,c),
            file=old.record(out/(name+'-working.npz'),coefficients=c))
        report['nonlinear'].append(record);save();candidates.append((name,c))
    return candidates


def fresh_layout(S,z,n,m):
    s=np.unique(np.r_[np.linspace(0.,.035,12),(.447+np.arange(n))*S.T/n,
          np.linspace(.79,.94,23),1.09796+np.linspace(-.025,.025,12),S.mat.tl+3.e-5,
          S.mat.tr-3.e-5,S.mat.tr+3.e-5,S.T*(1-1.17e-4)])
    s=s[(s>=0)&(s<S.T)]
    u=(np.arange(m)+.213)*2*np.pi/m
    tt=np.broadcast_to(s[:,None],(len(s),m)).copy();lo=np.zeros_like(tt);hi=np.full_like(tt,S.T)
    h=S.split(z)[1]
    for _ in range(55):
        a=S.jet(h,tt,u[None,:],'level',1);e=tt+a[0]-s[:,None];use=abs(e)>7.e-14
        if not use.any():break
        lo=np.where(use&(e<0),tt,lo);hi=np.where(use&(e>0),tt,hi)
        t1=tt-e/(1+a[1])
        tt=np.where(use,np.where((lo<t1)&(t1<hi),t1,.5*(lo+hi)),tt)
    er=float(np.max(abs(tt+S.jet(h,tt,u[None,:],'level',0)[0]-s[:,None])))
    if er>2e-12:raise ValueError('New hold latitude inversion failed')
    W=np.empty((6,len(s),len(u),3))
    for j,uj in enumerate(u):
        W[:,:,j,:],_=prev.original_column(S.mat,S.state,S.waist,tt[:,j],uj,S.opt)
    return (tt,u,W),er


def evaluate_layout(model,c,layout,bounds=False,field=None):
    t,u,W=layout
    tt=t if t.ndim==2 else t[:,None]
    grid,g=model.material(W,tt,u[None,:],c)
    # The source row lists a complete set of angular labels on each archived circle.
    row=parent.read(grid,model.z,g)
    base=model.original_shape(W,tt,u[None,:])
    row['relative_to_original_eighteenth_position']=float(np.max(np.linalg.norm(g['original_jets'][0]-base[0],axis=-1)))
    row['size']=list(g['s'].shape)
    if bounds:row['phase']=old.bounds(g)
    if field is not None:
        row['field']=old.record(field,correction=c,original_controls=model.z,original_t=t,original_u=u,
            original_position_jets=W,material_s=g['s'],longitude=g['clock'],new_physical_jets=g['Y'],
            metric=g['metric'],frozen_reference=g['ref'],curvature=g['k'],support=g['support'])
    return row


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','base-config','fifteen-config','donor-config','prior-return','prior-frozen',
              'prior-field','old-field','coarse','fine','failed','shoulder','disk','state','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    o=parser.parse_args();cfg=json.loads(o.config.read_bytes());out=o.out;out.mkdir(exist_ok=True,parents=True)
    rep=dict(status='entered',old_Green_or_forced_solves=0,old_fits=0,old_donor_ODEs=0,nonlinear=[])
    start=time.perf_counter_ns()
    def save():
        rep['science_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(rep,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for k,sha in cfg['inputs'].items():
            if old.digest(getattr(o,k))!=sha:raise ValueError('Different parent: '+k)
        d=json.loads(o.prior_return.read_bytes());basecfg=json.loads(o.base_config.read_bytes())
        if d['frozen']['sha256']!=cfg['inputs']['prior_frozen'] or d['independent']['field']['sha256']!=cfg['inputs']['prior_field']:
            raise ValueError('Parent summary, true controls and independent field disagree')
        opt=json.loads(o.fifteen_config.read_bytes())['candidates'][3]
        dc=json.loads(o.donor_config.read_bytes())
        with np.load(o.state,allow_pickle=False) as a:
            state={k:a[k] for k in ('r_nodes','green_regular_nodes','phase_periodic_nodes','controls')}
        D=donor.base.Donors(o,dc);mat=donor.g.Complete(D,state['controls'],dc);waist=donor.OriginalWaist(96)
        with np.load(o.prior_frozen,allow_pickle=False) as a:
            z=a['controls'];T=float(a['meridian']);window=a['window'];clock0=a['inherited_clock']
            if abs(T-mat.total)>1e-13:raise ValueError('Original meridian differs')
        with np.load(o.coarse,allow_pickle=False) as a:clock=a['controls']
        with np.load(o.failed,allow_pickle=False) as a:failed=a['controls']
        S=parent.WaistSpace(T,basecfg,clock,failed,mat,state,waist,opt);S.window=window
        if not np.array_equal(S.clock0,clock0):raise ValueError('Original material clock differs')
        settings=cfg['design'];model=PhysicalFamily(S,z,settings);zero=np.zeros(model.size)
        layouts=[]
        for k in ('coarse','fine','old_field','prior_field'):
            with np.load(getattr(o,k),allow_pickle=False) as a:
                W=a['original_position_jets' if k.endswith('field') else 'position_jets_in_original_labels']
                t,u=a['original_t'],a['original_u'];layouts.append((t,u,W))
                if k=='prior_field':
                    if not np.array_equal(a['controls'],z):raise ValueError('Different frozen material sphere')
                    _,g=model.material(W,t,u[None,:],zero)
                    err=float(np.max(abs(g['Y']-a['physical_jets'])))
                    if err>8e-11:raise ValueError('Actual position was not restored')
                    rep['parent_sixjet_error']=err
        n,m=basecfg['new_work']
        t=np.unique(np.r_[np.arange(n)*T/n,np.linspace(0,.04,13),np.linspace(.68,.82,20),S.T*(1-.00021)])
        u=(np.arange(m)+.132)*2*np.pi/m;g=parent.actual_grid(S,t,u);layouts.append((t,u,g.W))
        rep['guard_layouts']=['original coarse','original fine','seventeenth new levels','eighteenth new levels','eighteenth work hotspots'];save()
        L=Lengths(model,settings['working_order'])
        baseL=L.read(zero)[0]
        known=d['final_axis_test'][-1]['values']['whole']['lengths']
        if np.max(abs(baseL-known))>2e-7:raise ValueError('Actual meridian lengths were not restored')
        rep['restored_lengths']=baseL.tolist()
        t=np.unique(np.r_[np.linspace(model.left,model.right,settings['geometry_rings']),.70,.77,.85,.90,1.09796])
        t=t[(t>=model.left)&(t<=model.right)];u=np.linspace(0,np.pi/2,settings['geometry_angles'])
        Y,tv,uv=samples(model,t,u)
        guard=Guard(model,Y,tv,uv,settings['origin_limit'])
        direction=np.sin(.37+np.arange(model.size));direction/=np.linalg.norm(direction)
        eps=1e-6
        val,jac=guard.read(zero);plus=guard.read(eps*direction)[0];minus=guard.read(-eps*direction)[0]
        fd=(plus-minus)/(2*eps)
        rep['working_shape_derivative']=dict(rows=len(val),columns=model.size,
             maximum=float(abs(fd-jac@direction).max()),rms=float(np.sqrt(np.mean((fd-jac@direction)**2))))
        save()
        candidates=solve_capacity(L,guard,model,settings,out,rep,save)
        H=Lengths(model,settings['independent_order'])
        rep['all_existing_guards']=[]
        for name,c in candidates:
            r=[evaluate_layout(model,c,q) for q in layouts]
            k=max(x['max_curvature'] for x in r);radius=max(x['radius_max'] for x in r)
            sup=min(x['support_min'] for x in r);gap=report_lengths(H,c)
            row=dict(name=name,physical=gap,worst_pooled_curvature_budget=.2*radius*k-1,
                     pooled_support_margin=sup-.2*radius,pooled_origin_radius=radius,guards=r)
            rep['all_existing_guards'].append(row);save()
        def score(i):
            v=rep['all_existing_guards'][i]
            violation=max(0.,v['worst_pooled_curvature_budget'],-v['pooled_support_margin']/.3,
                          v['pooled_origin_radius']/settings['origin_limit']-1)
            return (violation>1.e-9,violation,v['physical']['tolerance'])
        best=min(range(len(candidates)),key=score)
        hard=min(range(len(candidates)),key=lambda i:(rep['all_existing_guards'][i]['physical']['tolerance']>1e-7,
              max(0.,rep['all_existing_guards'][i]['worst_pooled_curvature_budget'],
                  -rep['all_existing_guards'][i]['pooled_support_margin']/.3,
                  rep['all_existing_guards'][i]['pooled_origin_radius']/settings['origin_limit']-1),
              rep['all_existing_guards'][i]['physical']['tolerance']))
        rep['frozen_selections']=dict(geometry_first=candidates[best][0],hard_capacity=candidates[hard][0])
        save()
        layout,err=fresh_layout(S,z,*settings['fresh']);rep['new_inverse_error']=err;rep['new_fields']={}
        for i in dict.fromkeys((best,hard)):
            name,c=candidates[i]
            rep['new_fields'][name]=evaluate_layout(model,c,layout,True,out/(name+'-new-physical-field.npz'))
            save()
        rep['scope']='Lengths, positive reach budgets and normal curvatures are finite readings of the same physical functions. The original frozen material metric and both charts were kept. No continuous normal tube or isometric family is inferred.'
        rep['status']='complete';save()
        print('PHYSICAL_AXIS_LENGTH_CAPACITY_RETURN',json.dumps(rep),flush=True)
    except Exception as ex:
        rep.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
