"""Correct the free transverse waist speed and fit the admitted physical sphere against a frozen metric."""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import linprog
import r938_release_the_material_latitudes_and_radius_against_one_frozen_metric_on_the_single_patch_sphere as prev

old=prev.old
donor=prev.donor
dot=old.dot


def smoothstep(x):
    return x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)


def saturation(y,low,high,width):
    """Identity on [low,high], smooth, with terminal values low-width/2, high+width/2."""
    side=np.where(y>high,1.,-1.)
    d=np.maximum(y-high,low-y);x=np.clip(d/width,0.,1.)
    step,dstep,_=smoothstep(x)
    g=x-2.5*x**4+3*x**5-x**6
    v=np.where(d>0,np.where(side>0,high,low)+side*width*g,y)
    return v,np.where(d>0,1-step,1.),np.where(d>0,-side*dstep/width,0.)


class WaistSpace(prev.Space):
    def __init__(self,T,cfg,clock,failed,mat,state,waist,opt):
        super().__init__(T,cfg,clock,failed)
        self.mat=mat;self.state=state;self.waist=waist;self.opt=opt
        self.lo,self.hi,self.width=cfg['speed_identity_and_width']
        self.window=cfg['windows'][0];self.speed_cache={}

    def speed(self,u):
        angles=np.asarray(u).reshape(-1);key=angles.tobytes()
        if key in self.speed_cache:return self.speed_cache[key]
        E=donor.AngularSpline(self.state['r_nodes'],self.state['green_regular_nodes'],angles,'eta',self.mat.total)
        rr=donor.root(donor.circle_constants(angles,self.waist)[0])
        mu=donor.angular_mask(angles,self.opt['hard_half_angle'],self.opt['outer_half_angle'])
        one=donor.J(np.ones((1,len(angles))))
        vals=donor.J(E.get(np.zeros((1,1)),1,0))
        vals[2]=E.get(np.zeros((1,1)),1,1);vals[5]=E.get(np.zeros((1,1)),1,2)
        jets=one+donor.mul(one-mu,donor.mul(rr,vals)-one)
        k,k1,k2=jets[[0,2,5]]
        cap,d,dd=saturation(k,self.lo,self.hi,self.width)
        result=(cap,d*k1,d*k2+dd*k1**2,k)
        self.speed_cache[key]=result
        return result

    def charts(self,z):
        st,qu=super().charts(z);a,b=self.window
        lower=min(self.lo-self.width/2,1.-max(0.,self.hi+self.width/2-1.)*1.875/np.log(b/a))
        return lower*st,qu

    def jet(self,coef,t,u,kind,order=2,cache=None):
        J=super().jet(coef,t,u,kind,order,cache)
        if kind!='level':return J
        a,b=self.window;k,ku,kuu,_=self.speed(u)
        s=t+J[0];ab=np.abs(s);logw=np.log(b/a)
        x=np.clip(np.log(np.maximum(a,ab)/a)/logw,0.,1.)
        pol,d,dd=smoothstep(x)
        chi=1-pol;on=(ab>a)&(ab<b);den=np.where(on,s,1.)
        first=np.where(on,-d/(den*logw),0.)
        second=np.where(on,(d/logw-dd/logw**2)/den**2,0.)
        m=chi*s;md=chi+s*first;mdd=2*first+s*second
        v=J[0]+m*(k-1.)
        if order==0:return v[None]
        st=1+J[1];su=J[2];F=1+md*(k-1.)
        out=[v,F*st-1,F*su+m*ku]
        if order==2:
            ss=mdd*(k-1.)
            out.extend((F*J[3]+ss*st**2,F*J[4]+ss*st*su+md*ku*st,
                       F*J[5]+ss*su**2+2*md*ku*su+m*kuu))
        return np.stack(out)


def erange(x):
    return [float(np.min(x)),float(np.max(x))]


def read(grid,z,g=None):
    if g is None:g=grid.evaluate(z,True)
    out=prev.metrics(grid,z,g);out.pop('fixed_open_collar_sixjet_error')
    S=grid.space;u=grid.U;t=grid.T
    swept=(np.abs(u%np.pi-np.pi/2)<S.opt['hard_half_angle'])&(t<=S.opt['t0']-1.e-12)
    polar=np.broadcast_to(t>=S.right,g['s'].shape)
    for k,mask in [('swept',swept),('polar',polar)]:
        mask=np.broadcast_to(mask,g['s'].shape)
        out[k+'_sixjet_difference']=float(abs(g['Y'][:,mask]-grid.W[:,mask]).max()) if mask.any() else None
    base=np.broadcast_to(abs(t)<1.e-14,g['s'].shape)
    if base.any():
        mask=base
        E,F,G=g['metric']
        out['equator_relative']=float(g['relative'][mask].max())
        out['equator_metric_max_errors']=[float(abs(E[mask]-1).max()),float(abs(F[mask]).max()),float(abs(G[mask]-1).max())]
        out['equator_label_position_error']=float(abs(g['Y'][0,mask]-grid.W[0,mask]).max())
    k,_,_,raw=S.speed(u)
    out['source_speed_range']=erange(raw);out['saturated_speed_range']=erange(k)
    out['maximum_speed_saturation']=float(np.max(abs(k-raw)))
    return out


def fit_ref(grid,z):
    S=grid.space;g=grid.evaluate(z,True);mat=S.basis(g['s'],0).reshape(-1,S.n)
    for j,off in enumerate((-2*S.n,-S.n)):
        y=(g['perp'] if j==0 else g['metric'][2])/g['ref'][j]
        step=np.linalg.lstsq(mat,np.log(y).ravel(),rcond=1.e-12)[0]
        z[off:off+S.n if j==0 else None]+=step
    return z


def actual_grid(S,t,u):
    J=np.empty((6,len(t),len(u),3))
    for j,uj in enumerate(u):
        J[:,:,j,:],_=prev.original_column(S.mat,S.state,S.waist,t,uj,S.opt)
    return prev.Grid(S,t,u,J)


def at_axes(S,z,orders,axis_interval):
    # Original, independently reevaluated labels. The material charts are
    # diffeomorphisms along each mirror, so these lengths depend on shape only.
    score=[];all_grad=[]
    ends=np.unique(np.r_[0.,S.left,S.right,S.T,S.opt['t0'],S.opt['t1'],.01,
            S.mat.tl,S.mat.tr,.066,S.left+S.knots*(S.right-S.left),
            (1-S.state['r_nodes'])*S.T,S.mat.shoulder.s.x,S.mat.disk.s.x,
            np.linspace(0.,S.T,65)])
    ends=ends[(ends>=0)&(ends<=S.T)]
    ends=ends[np.r_[True,np.diff(ends)>1.e-12]]
    if S.T-ends[-1]<1e-12:ends[-1]=S.T
    mid=.5*(ends[:-1]+ends[1:]);hal=.5*np.diff(ends)
    for order in orders:
        xs,ws=roots_legendre(order)
        t=(mid[:,None]+hal[:,None]*xs).ravel();w=(hal[:,None]*ws).ravel()
        u=np.array([0.,np.pi/2]);grid=actual_grid(S,t,u)
        # Only physical position and its original t,u jets enter. Never
        # evaluate a polar coordinate at the polar point to integrate the arc.
        f=S.split(z)[0];ef=S.jet(f,grid.T,grid.U,'height')
        Y=prev.radial_xyz(grid.W,ef);X,Xt,Xu,Xtt=Y[:4]
        norm=np.linalg.norm(Xt,axis=-1);no=np.cross(Xu,Xt);no/=np.linalg.norm(no,axis=-1)[...,None]
        kap=dot(Xtt,no)/norm**2;support=dot(X,no)
        raw=(S.basis(t,0)[:,None,:,None]*S.angular(u,'height',0)[None,:,None,:]).reshape(len(t),2,-1)
        table={}
        row_grad=None
        for label,select in [('whole',np.ones(len(t),dtype=bool)),
                             ('fixed-boundaries',(t>S.left)&(t<S.right))]:
            wt=w*select;length=wt@norm;ell0,ell1=length
            # -int f (X.N) k_m d ell plus the boundary term if f is nonzero
            # at an endpoint. All shape controls vanish at these endpoints.
            coeff=-np.einsum('i,ij,ijp->jp',wt,norm*kap*support,raw)
            gradient=coeff[0]/ell0-coeff[1]/ell1
            table[label]=dict(lengths=length.tolist(),common_necessary=abs(ell0**2-ell1**2)/(ell0**2+ell1**2),
                       log_ratio=float(np.log(ell0/ell1)),log_ratio_shape_jacobian=gradient.tolist())
            if label==axis_interval:row_grad=gradient
        score.append(dict(order=order,panels=len(mid),values=table));all_grad.append(row_grad)
    return score,all_grad[-1]


def geometry(g):
    return float(prev.georows(g).max())


def solve(grid,hot,extra,z,cfg,out,shared,save):
    S=grid.space
    train=prev.subgrid(grid,np.arange(0,len(grid.t),cfg['t_stride']),np.arange(0,len(grid.u),cfg['u_stride']))
    panel=prev.subgrid(hot,np.arange(0,len(hot.t),2),np.arange(0,len(hot.u),3))
    # The old blind field becomes a guard after this run consumes it. The
    # final unseen full material circles are generated only after freezing.
    guards=[grid,hot]+extra
    trust=np.repeat(cfg['trust_per_block'],S.sizes)
    for it in range(cfg['iterations']):
        full=[q.evaluate(z,True) for q in guards]
        now=max(float(q['relative'].max()) for q in full)
        nowgeo=max(geometry(q) for q in full)
        # Include the global curvature and support hotspots from the two
        # different, newly bracketed latitude layouts in every derivative.
        cut=[];kind=[];G=[]
        for gg,gm in zip(guards,full,strict=True):
            axes=old.pick_rows(prev.georows(gm),cfg['geometry_active']);ids=np.unique(axes)
            i,j=np.unravel_index(ids,gm['k'].shape);r,c=np.unravel_index(np.argmax(gm['radius']),gm['k'].shape)
            # A paired scatter may have non-tensor t on old new-s rows. Use
            # one rectangular, explicitly repeated site set for evaluation.
            ti=np.broadcast_to(gg.T,gm['k'].shape);uv=np.broadcast_to(gg.U,gm['k'].shape)
            ii=np.r_[i,r];jj=np.r_[j,c]
            pts=prev.Grid(S,ti[ii,jj][None,:],uv[ii,jj],gg.W[:,ii,jj,:][:,None])
            cut.append(pts);kind.append(np.searchsorted(ids,axes))
            pick=np.argpartition(gm['relative'].ravel(),-cfg['metric_active'])[-cfg['metric_active']:]
            ii,jj=np.unravel_index(pick,gm['k'].shape)
            G.append(prev.Grid(S,ti[ii,jj][None,:],uv[ii,jj],gg.W[:,ii,jj,:][:,None]))
        def val(x):
            rr=np.r_[train.evaluate(x).ravel(),panel.evaluate(x).ravel(),*(q.evaluate(x).ravel() for q in G)]
            ge=[]
            for c,ix in zip(cut,kind,strict=True):
                a=c.evaluate(x,True);rrad=a['radius'][0,-1];rows=prev.georows(a,rrad)[:,0,:-1]
                ge.append(np.take_along_axis(rows,ix,axis=1).ravel())
            return np.r_[rr,np.concatenate(ge)],len(rr)
        f,n=val(z);fd=cfg['difference_step'];jac=[]
        for j in range(S.dim):
            v=np.zeros(S.dim);v[j]=fd
            jac.append((val(z+v)[0]-val(z-v)[0])/(2*fd))
        J=np.stack(jac,axis=1)
        ix=np.unique(np.r_[np.arange(0,n,cfg['lp_stride']),
               np.argpartition(abs(f[:n]),-cfg['lp_top'])[-cfg['lp_top']:]])
        xv=f[ix];Ax=J[ix];nn=len(ix);ng=len(f)-n
        mu=cfg['curvature_room']
        target=max(-mu,nowgeo-.003)
        U=np.vstack((np.column_stack((Ax,-np.ones(nn))),np.column_stack((-Ax,-np.ones(nn))),
                     np.column_stack((J[n:],np.zeros(ng)))))
        bb=np.r_[-xv,xv,target-f[n:]]
        lp=linprog(np.r_[np.zeros(S.dim),1.],A_ub=U,b_ub=bb,bounds=[(-h,h) for h in trust]+[(0,None)],method='highs')
        ls=np.linalg.solve(J[:n].T@J[:n]+cfg['ridge']*np.diag(1/trust**2),-J[:n].T@f[:n])
        ls/=max(1.,float(np.max(abs(ls)/trust)))
        proposals=[('rms',ls)]
        if lp.success:proposals.append(('sup',lp.x[:-1]))
        axial=cfg['axis_grad'];logr=cfg['axis_log']
        if it==0 and np.linalg.norm(axial)>0:
            a=np.asarray(axial);direction=np.zeros(S.dim)
            direction[:S.shape_n]=-logr*a/(a@a)
            direction/=max(1.,float(np.max(abs(direction)/trust)))
            proposals.append(('axis-length',direction))
        def merit(metric,geo):
            return metric+cfg['geometry_weight']*max(0.,geo+mu)
        cur=merit(now,nowgeo);best=None
        row=dict(iteration=it,baseline=[now,nowgeo],lp_success=bool(lp.success),trials=[])
        shared.append(row);save()
        for label,d in proposals:
            for fraction in cfg['fractions']:
                a=z+fraction*d
                if min(S.charts(a))<.10:continue
                states=[q.evaluate(a,True) for q in guards]
                score=max(float(q['relative'].max()) for q in states)
                geom=max(geometry(q) for q in states);v=merit(score,geom)
                row['trials'].append([label,fraction,score,geom,v])
                if v<cur-1.e-7 and geom<=max(0.,nowgeo)+1.e-9 and (best is None or v<best[0]):
                    best=(v,a,label,fraction)
        if best is None:save();break
        _,z,label,frac=best;row['accepted']=[label,frac]
        row['file']=old.record(out/('accepted-'+str(it)+'.npz'),controls=z,window=S.window);save()
    return z

def fresh(S,z,cfg,out):
    n,m=cfg['held'];u=(np.arange(m)+.271)*2*np.pi/m
    # This independent grid opens the tiny old waist collar, brackets the
    # observed curvature locations and includes a new deep polar circle.
    s=np.unique(np.r_[np.linspace(0.,.032,16),(.369+np.arange(n))*S.T/n,
          np.linspace(.685,.83,19),S.mat.tl+2.e-5,S.mat.tr-2.e-5,S.mat.tr+2.e-5,S.T*(1-1.31e-4)])
    tt=np.broadcast_to(s[:,None],(len(s),len(u))).copy();hh=S.split(z)[1];U=u[None,:]
    low=np.zeros_like(tt);high=np.full_like(tt,S.T)
    for _ in range(55):
        a=S.jet(hh,tt,U,'level',1);res=tt+a[0]-s[:,None];use=abs(res)>7.e-14
        if not use.any():break
        low=np.where(use&(res<0),tt,low);high=np.where(use&(res>0),tt,high)
        x=tt-res/(1+a[1]);tt=np.where(use,np.where((low<x)&(x<high),x,(low+high)/2),tt)
    er=float(abs(tt+S.jet(hh,tt,U,'level',0)[0]-s[:,None]).max())
    if er>2e-12:raise ValueError('New level inversion failed')
    W=np.empty((6,len(s),len(u),3))
    for j,v in enumerate(u):
        W[:,:,j,:],_=prev.original_column(S.mat,S.state,S.waist,tt[:,j],v,S.opt)
    grid=prev.Grid(S,tt,u,W);g=grid.evaluate(z,True);row=read(grid,z,g)
    row['phase']=old.bounds(g);row['inverse_error']=er;row['size']=[len(s),len(u)]
    row['polar_reference']=cfg['metric_pole_scale_squared']
    row['field']=old.record(out/'new-independent-complete-material-field.npz',
             controls=z,window=S.window,original_t=tt,original_u=u,level=s,physical_jets=g['Y'],
             original_position_jets=W,material_longitude=g['clock'],metric=g['metric'],
             frozen_reference=g['ref'],curvature=g['k'],support=g['support'],Lie_norm=g['lie'])
    return row


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','old-config','fifteen-config','donor-config','old-return',
              'old-frozen','old-field','coarse','fine','failed','shoulder','disk','state','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    now=time.perf_counter_ns()
    rep=dict(status='entered',old_Green_PDEs=0,old_forced_systems=0,old_shape_fits=0,
             old_donor_ODEs=0,stages=[])
    def save():
        rep['science_ns']=time.perf_counter_ns()-now
        f=out/'summary.tmp';f.write_text(json.dumps(rep,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for nm,sha in cfg['inputs'].items():
            if old.digest(getattr(args,nm))!=sha:raise ValueError('Input identity '+nm)
        oc=json.loads(args.old_config.read_bytes())
        pos=json.loads(args.old_return.read_bytes())['stages']['shape-and-levels']
        if pos['frozen_controls']['sha256']!=cfg['inputs']['old_frozen'] or pos['physical_hold']['field']['sha256']!=cfg['inputs']['old_field']:
            raise ValueError('Different seventeenth physical field')
        opt=json.loads(args.fifteen_config.read_bytes())['candidates'][3]
        dc=json.loads(args.donor_config.read_bytes())
        with np.load(args.state,allow_pickle=False) as a:
            state={k:a[k] for k in ('r_nodes','green_regular_nodes','phase_periodic_nodes','controls')}
        D=donor.base.Donors(args,dc);mat=donor.g.Complete(D,state['controls'],dc);waist=donor.OriginalWaist(96)
        with np.load(args.old_frozen,allow_pickle=False) as a:
            z=a['controls'];clock0=a['inherited_clock'];T=float(a['full_meridian'])
            if abs(T-mat.total)>1.e-13 or float(a['pole_reference_factor'])!=cfg['metric_pole_scale_squared']:
                raise ValueError('Original meridian or polar factor differs')
        with np.load(args.coarse,allow_pickle=False) as a:clock=a['controls']
        with np.load(args.failed,allow_pickle=False) as a:failed=a['controls']
        S=WaistSpace(T,cfg,clock,failed,mat,state,waist,opt)
        if not np.array_equal(clock0,S.clock0):raise ValueError('Original clock mismatch')
        geom0=prev.Space(T,oc,clock,failed)
        grids=[]
        for nm in ('coarse','fine'):
            with np.load(getattr(args,nm),allow_pickle=False) as a:
                grids.append(prev.Grid(S,a['original_t'],a['original_u'],a['position_jets_in_original_labels']))
        with np.load(args.old_field,allow_pickle=False) as a:
            if not np.array_equal(z,a['controls']):raise ValueError('Physical field/controls mismatch')
            t,u,W=a['original_t'],a['original_u'],a['original_position_jets']
            check=prev.Grid(geom0,t,u,W).evaluate(z,True)
            err=float(abs(check['Y']-a['physical_jets']).max())
            if err>5e-11:raise ValueError('Old finite map mismatch')
            oldgrid=prev.Grid(S,t,u,W)
            rep['original_field_check']=dict(sixjet_error=err,relative=float(check['relative'].max()),
                  curvature_budget=float(.2*check['radius'].max()*check['k'].max()-1.))
        save()
        # All old sites are fully retained and used as training guards.
        cg,fg=grids;n,m=cfg['new_work']
        t=np.unique(np.r_[np.arange(n)*T/n,np.linspace(0,.04,13),np.linspace(.68,.82,20),S.T*(1-.00021)])
        u=(np.arange(m)+.132)*2*np.pi/m;hot=actual_grid(S,t,u);guards=[cg,fg,oldgrid,hot]
        rep['new_guard_size']=[len(t),len(u)]
        best=None;rep['windows']=[]
        for a,b in cfg['windows']:
            S.window=(a,b)
            refit=fit_ref(cg,z.copy())
            for label,zz in [('inherited',z),('refit',refit)]:
                seen=[read(g,zz) for g in guards];score=max(x['fixed_metric_relative'] for x in seen)
                row=dict(window=[a,b],reference=label,maximum_work_relative=score,
                         worst_geometry=max(x['diameter_curvature_budget'] for x in seen),
                         old_hold=seen[2],new_guard=seen[-1])
                rep['windows'].append(row);save()
                if best is None or score<best[0]:best=(score,(a,b),zz.copy())
        _,S.window,z=best
        rep['chosen_window']=S.window
        rep['preliminary_frozen']=old.record(out/'calibrated-start.npz',window=S.window,controls=z)
        axis,jac=at_axes(S,z,cfg['axis_orders'],cfg['axis_interval'])
        rep['baseline_axis_test']=axis
        cfg['axis_grad']=jac;cfg['axis_log']=axis[-1]['values'][cfg['axis_interval']]['log_ratio']
        save()
        z=solve(cg,hot,[fg,oldgrid],z,cfg,out,rep['stages'],save)
        rep['frozen']=old.record(out/'calibrated-and-fitted-sphere.npz',
                  controls=z,inherited_clock=S.clock0,radial_knots=S.knots,frequencies=S.k,window=S.window,
                  saturation=[S.lo,S.hi,S.width],meridian=S.T,pole_reference_factor=S.pole)
        rep['final_working_guards']=[read(g,z) for g in guards];save()
        rep['final_axis_test']=at_axes(S,z,cfg['axis_orders'],cfg['axis_interval'])[0];save()
        rep['independent']=fresh(S,z,cfg,out)
        rep['scope']='Single fixed reference and actual second derivatives on the new material labels. Both axis quadratures and geometry extrema are finite reads. No continuous curvature, tube or common metric is asserted.'
        rep['status']='complete';save()
        print('CALIBRATED_WAIST_AND_AXES_RETURN',json.dumps(rep),flush=True)
    except Exception as e:
        rep.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
