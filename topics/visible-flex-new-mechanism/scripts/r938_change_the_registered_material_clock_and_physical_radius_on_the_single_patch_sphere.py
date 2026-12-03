"""Change the material clock and the physical radius on the archived single-patch sphere."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

ORDERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dot(x, y):
    return np.sum(x*y, axis=-1)


def record(path, **data):
    np.savez_compressed(path, **data)
    return dict(file=path.name, bytes=path.stat().st_size, sha256=digest(path))


class Positions:
    """All derivatives come directly from the single archived material position at these labels."""
    def __init__(self, file, expected, cfg):
        if digest(file) != expected:
            raise ValueError('Physical map archive identity')
        with np.load(file, allow_pickle=False) as a:
            self.t = a['t']
            self.u = a['u']
            self.W = a['physical_jets']
            self.oldk = a['curvature']
            self.olds = a['support']
        if self.W.shape != (6, len(self.t), len(self.u), 3):
            raise ValueError('Jet shape')
        if np.any(np.diff(self.t) <= 0) or np.any(np.diff(self.u) <= 0):
            raise ValueError('Label order')
        self.T = float(self.t[-1]/(1.-1.e-4))
        self.left, self.right = cfg['patch_end'], self.T*cfg['polar_start_fraction']
        self.n, self.m = cfg['radial_count'], cfg['angular_count']
        # The three omitted endpoint functions at both ends make all six jets
        # agree with the parent across the open fixed collars.
        size = self.n+6
        self.knots = np.r_[np.zeros(4), np.linspace(0, 1, size-2)[1:-1], np.ones(4)]
        self.bs = BSpline(self.knots, np.eye(size), 3, extrapolate=False)
        self.k = 2*np.arange(1, self.m+1)
        self.ns = self.n*(self.m+1)
        self.dim = self.ns + self.n*self.m

    def tables(self, ri, ui):
        t, u = self.t[ri], self.u[ui]
        x = (t-self.left)/(self.right-self.left)
        inside = (x >= 0) & (x <= 1)
        radial = [self.bs(np.clip(x, 0., 1.), nu=i)[:, 3:-3]
                  *inside[:, None]/(self.right-self.left)**i for i in range(3)]
        f = [np.column_stack((np.ones(len(u)) if j == 0 else np.zeros(len(u)),
             self.k**j*np.cos(u[:,None]*self.k+j*np.pi/2))) for j in range(3)]
        q = [self.k**(j-1.)*np.sin(u[:,None]*self.k+j*np.pi/2) for j in range(3)]
        return radial, f, q

    def components(self, z, tab):
        fc = z[:self.ns].reshape(self.n, self.m+1)
        qc = z[self.ns:].reshape(self.n, self.m)
        r, f, q = tab
        return (np.stack([r[i] @ fc @ f[j].T for i,j in ORDERS]),
                np.stack([r[i] @ qc @ q[j].T for i,j in ORDERS]))

    def minimum_clock(self, z):
        qc = z[self.ns:].reshape(self.n,self.m)
        # q_u = 1 plus a convex B-spline combination. Bound every
        # control trigonometric polynomial between 4096 angular nodes.
        x = np.arange(4096)*np.pi/4096
        vals = 1+qc@np.cos(self.k[:, None]*x)
        loss = (abs(qc)@self.k)*np.pi/(2*4096)
        return min(1.,float(np.min(np.min(vals,axis=1)-loss)))


def geometry(W):
    X,T,U,TT,TU,UU = W
    E,F,G = dot(T,T),dot(T,U),dot(U,U)
    vec = np.cross(U,T)
    area = np.linalg.norm(vec,axis=-1)
    if np.any(area<=1e-14) or np.any(G<=0):
        raise ValueError('Singular metric at a regular site')
    N = vec/area[...,None]
    l,m,n = dot(TT,N),dot(TU,N),dot(UU,N)
    tr = (G*l+E*n-2*F*m)/area**2
    K = (l*n-m*m)/area**2
    k = .5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr**2-K))
    return np.stack((E,F,G)),k,dot(X,N),np.sqrt(dot(X,X)),area**2/G


class Grid:
    def __init__(self, model, ri, ui):
        self.model = model
        self.ri,self.ui = ri,ui
        self.t,self.u = model.t[ri],model.u[ui]
        self.tab = model.tables(ri,ui)
        self.W = model.W[:,ri][:,:,ui]
        self.shape = self.W.shape[1:3]

    def eval(self, z, full=False):
        f,q = self.model.components(z,self.tab)
        X,T,U,TT,TU,UU = self.W
        f0,ft,fu,ftt,ftu,fuu = (v[...,None] for v in f)
        h=np.exp(f0)
        Y=h*X
        Yt=h*(T+ft*X);Yu=h*(U+fu*X)
        E,F,G=dot(Yt,Yt),dot(Yt,Yu),dot(Yu,Yu)
        perp=dot(np.cross(Yu,Yt),np.cross(Yu,Yt))/G
        Q=1+q[2]; a=-q[1]/Q
        if np.any(Q<=0) or np.any(perp<=0):
            raise ValueError('Clock or relative metric lost rank')
        # alpha = u+q. At fixed alpha the original material velocity is a.
        Ge=G/Q**2
        Fe=(F+a*G)/Q
        Ee=perp+Fe*Fe/Ge
        LD,LG=np.log(perp),np.log(Ge)
        features=np.stack((.5*(LD-LD.mean(1,keepdims=True)),
                           .5*(LG-LG.mean(1,keepdims=True)), Fe/np.sqrt(Ge*perp)))
        if not full:
            return features
        Ytt=h*(TT+2*ft*T+(ftt+ft*ft)*X)
        Ytu=h*(TU+fu*T+ft*U+(ftu+ft*fu)*X)
        Yuu=h*(UU+2*fu*U+(fuu+fu*fu)*X)
        Ys=np.stack((Y,Yt,Yu,Ytt,Ytu,Yuu))
        original,k,sup,radius,_=geometry(Ys)
        a_t=-(q[3]+2*a*q[4]+a*a*q[5])/Q
        a_alpha=-(q[4]+a*q[5])/Q**2
        u_aa=-q[5]/Q**3
        def ex(x):return x[...,None]
        new=np.stack((Y,Yt+ex(a)*Yu,Yu/ex(Q),
               Ytt+2*ex(a)*Ytu+ex(a*a)*Yuu+ex(a_t)*Yu,
               (Ytu+ex(a)*Yuu)/ex(Q)+ex(a_alpha)*Yu,
               Yuu/ex(Q*Q)+ex(u_aa)*Yu))
        return dict(features=features,Y=new,old_coordinate_jets=Ys,metric=np.stack((Ee,Fe,Ge)),
                    k=k,support=sup,radius=radius,perp=perp,clock=q[0]+self.u,
                    clock_jets=q,log_radius_jets=f,old_metric=original)


def bounds(g):
    # All pairs of half-periodic labels fit some interval of phase pi/2.
    # The sampled pairs keep their actual nonuniform material separations.
    E,F,G=g['metric'];d=E*G-F*F
    if np.any(d<=0):raise ValueError('Nonpositive metric')
    worst=0.;where=None;common=0.;half=np.pi/2
    n=E.shape[1]
    for j in range(1,n):
        er,fr,gr=np.roll(g['metric'],-j,axis=2)
        ar=np.roll(g['clock'],-j,axis=1)
        h=(ar-g['clock'])%np.pi
        # Half-turn symmetry means duplicate endpoints can be present.
        hit=h<=half+2.e-13
        tr=(G*er+E*gr-2*F*fr)/d
        dd=(er*gr-fr*fr)/d
        hi=.5*(tr+np.sqrt(np.maximum(0.,tr*tr-4*dd)))
        lo=dd/hi
        err=np.where(hit,np.maximum(hi-1,1-lo),-np.inf)
        i=np.unravel_index(np.argmax(err),err.shape)
        if err[i]>worst:
            worst=float(err[i]);where=[int(i[0]),int(i[1]),int((i[1]+j)%n),float(h[i])]
        ro=np.maximum(hi,1/lo)
        # A common matrix bound at the same starting material point has
        # endpoint ratio at most (1+epsilon)/(1-epsilon).
        common=max(common,float(np.max((ro-1)/(ro+1))))
    D=g['perp'];ii=np.unravel_index(np.argmax(D.max(1)/D.min(1)),(D.shape[0],))
    dr=D[ii[0]].max()/D[ii[0]].min()
    return dict(sample_common_lower=common,initial_metric_relative=worst,worst=where,
                any_longitude_clock_lower=float((dr-1)/(dr+1)),
                any_clock_worst_row=int(ii[0]),all_unordered_pair_count=int(n*(n-1)*E.shape[0]//2))


def geo_rows(g):
    # Use a sufficient working value 2 max|Y| for D. The extrema
    # are evaluated at the physical points, so these are finite comparisons.
    return np.stack((.2*g['radius'].max()*g['k']-1.,
          (.2*g['radius'].max()-g['support'])/.30,
          (g['radius']-1.49)/.3))


def stats(model,z,grid,g,include_phase):
    rows=geo_rows(g)
    fixed=(grid.t<=model.left)|(grid.t>=model.right)
    fields=geometry(g['Y'])
    out=dict(features_abs_max=np.max(abs(g['features']),axis=(1,2)).tolist(),
             feature_rms=float(np.sqrt(np.mean(g['features']**2))),
             worst_geometry_hinge=float(max(0.,rows.max())),domain_maxima=rows.max(axis=(1,2)).tolist(),
             curvature=float(g['k'].max()),support=float(g['support'].min()),radius=float(g['radius'].max()),
             radius_min=float(g['radius'].min()), min_clock_density_bound=model.minimum_clock(z),
             changed_position_max=float(np.linalg.norm(g['Y'][0]-grid.W[0],axis=-1).max()),
             chain_metric_error=float(np.max(abs(fields[0]-g['metric']))),
             chain_curvature_error=float(np.max(abs(fields[1]-g['k']))),
             fixed_open_collars_max_sixjet_error=float(abs(g['Y'][:,fixed]-grid.W[:,fixed]).max()))
    if include_phase:out.update(bounds(g))
    return out


def pick_rows(field,count):
    inds=[]
    for a in field:
        v=a.ravel();m=min(count,len(v));inds.append(np.argpartition(v,-m)[-m:])
    return np.array(inds)


def selected(vals,inds):
    return np.stack([v.ravel()[i] for v,i in zip(vals,inds,strict=True)]).ravel()


def optimize(grid, allgrid, z, active, cfg, out, stage):
    # Use one spatially distributed metric residual and add the current
    # worst curvature/radius/support rows from every archived coarse point.
    history=[];dim=len(active)
    tests=cfg['step_sizes']
    for it in range(cfg['iterations']):
        geom=allgrid.eval(z,True); old=stats(grid.model,z,allgrid,geom,True)
        metric=grid.eval(z); gr=geo_rows(geom)
        gi=pick_rows(gr,cfg['geometry_active'])
        rg=selected(gr,gi)
        rm=metric.ravel();h=cfg['jac_step']
        # Centered columns act on the same physical radius and material clock.
        # The few full-grid rows need not be differentiated as separately
        # interpolated normals. Evaluate the real six jets at their labels.
        unique=np.unique(gi.ravel());I,J=np.unravel_index(unique,allgrid.shape)
        # Include the current farthest radius when differentiating 2 max|Y|.
        iD,jD=np.unravel_index(np.argmax(geom['radius']),allgrid.shape)
        rows=np.unique(np.r_[I,iD]);cols=np.unique(np.r_[J,jD])
        tiny=Grid(grid.model,allgrid.ri[rows],allgrid.ui[cols])
        ii=np.searchsorted(rows,I);jj=np.searchsorted(cols,J)
        maxidx=(np.searchsorted(rows,iD),np.searchsorted(cols,jD))
        grmap=np.searchsorted(unique,gi)
        def value(x):
            new=tiny.eval(x,True);rmax=new['radius'][maxidx]
            row=np.stack((.2*rmax*new['k'][ii,jj]-1.,
                      (.2*rmax-new['support'][ii,jj])/.30,
                      (new['radius'][ii,jj]-1.49)/.3))
            return np.concatenate((grid.eval(x).ravel(),
                                   np.take_along_axis(row,grmap,axis=1).ravel()))
        ma=[]
        for idx in active:
            dp=np.zeros_like(z);dp[idx]=h
            ma.append((value(z+dp)-value(z-dp))/(2*h))
        A=np.stack(ma,axis=1);Am=A[:len(rm)];Ag=A[len(rm):]
        if it==0:
            vec=np.cos(np.arange(dim)+.415);vec/=np.linalg.norm(vec)
            test=np.zeros_like(z);test[active]=vec*3*h
            err=np.max(abs((value(z+test)-value(z-test))/(6*h)-A@vec))
        else:err=None
        # Convex working subproblem. Each scalar symmetric defect has a
        # common sup variable. The current physical geometry may improve
        # independently and linear changes are rechecked on the full grid.
        ni=len(rm);ng=len(rg)
        slack_allow=max(-.002,float(gr.max()))+.00005
        U=np.row_stack((np.column_stack((Am,-np.ones(ni))),
                        np.column_stack((-Am,-np.ones(ni))),
                        np.column_stack((Ag,np.zeros(ng)))))
        V=np.r_[-rm,rm,slack_allow-rg]
        trust=np.where(active<grid.model.ns,cfg['height_trust'],cfg['clock_trust'])
        sol=linprog(np.r_[np.zeros(dim),1.],A_ub=U,b_ub=V,
             bounds=[(-w,w) for w in trust]+[(0.,None)],method='highs')
        info=dict(step=it,active_control_count=dim,linear_success=bool(sol.success),
                  directional_jacobian_error=err,before=old,proposals=[])
        history.append(info)
        if not sol.success:break
        dx=np.zeros_like(z);dx[active]=sol.x[:-1]
        # A damped least-squares direction addresses broad errors when only
        # one worst sampled station is active in the sup problem.
        H=Am.T@Am+cfg['ridge']*np.eye(dim);right=-Am.T@rm
        gn=np.linalg.solve(H,right);gn/=max(1.,float(np.max(abs(gn)/trust)))
        dg=np.zeros_like(z);dg[active]=gn
        best=None
        for who,direction in (('sup',dx),('rms',dg)):
            for step in tests:
                y=z+step*direction
                if grid.model.minimum_clock(y)<.08:continue
                new=allgrid.eval(y,True)
                phase=bounds(new);score=phase['sample_common_lower']
                radi=geo_rows(new);geomax=float(np.max(radi))
                # Small observed changes of the actual D/r product are allowed
                # only while the full finite sufficient radius budget holds.
                ok=geomax<=max(0.,float(gr.max()))+1e-10
                info['proposals'].append([who,step,score,geomax,phase['any_longitude_clock_lower']])
                if ok and score<old['sample_common_lower']-1e-7 and (best is None or score<best[0]):
                    best=(score,y,who,step)
        if best is None:break
        _,z,who,step=best
        info.update(selected=[who,step],control_norm=float(np.linalg.norm(z)))
        record(out/(stage+'-step-'+str(it)+'.npz'),controls=z)
    return z,history


def arclength_seed(model, grid):
    # Each radial control is a Fejer average of a positive ring speed.
    # Reflection about the axes projects it to its even part. Fitting on
    # the work grid defines one explicit clock, frozen for the held grid.
    size=model.n+6
    gr=np.array([np.mean(model.knots[i+1:i+4]) for i in range(size)])[3:-3]
    labels=model.left+(model.right-model.left)*gr
    nearest=np.argmin(abs(grid.t[:,None]-labels[None,:]),axis=0)
    speed=np.linalg.norm(grid.W[2,nearest],axis=-1)
    waves=np.cos(model.k[:,None]*grid.u)
    fejer=1-np.arange(1,model.m+1)/(model.m+1)
    coef=.96*(2*(speed@waves.T)/speed.sum(axis=1,keepdims=True))*fejer
    ans=np.zeros(model.dim);ans[model.ns:]=coef.ravel()
    return ans


def joined_file(out,name,model,grid,controls,data):
    return record(out/name,controls=controls,original_t=grid.t,original_u=grid.u,
           new_angle=data['clock'],physical_jets_at_original_sites=data['Y'],
           position_jets_in_original_labels=data['old_coordinate_jets'],
           radius_log_multiplier_jets=data['log_radius_jets'],clock_periodic_jets=data['clock_jets'],
           first=data['metric'],curvature=data['k'],support=data['support'],perpendicular_speed_squared=data['perp'],
           knots0=model.knots,frequencies=model.k,active_interval=[model.left,model.right],
           basis_size=[model.n,model.m],source_parent_id=3)


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','parent-return','coarse','fine','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes())
    root=args.out;root.mkdir(exist_ok=True,parents=True);tick=time.perf_counter_ns()
    rep=dict(status='entered',old_Green_solves=0,old_forced_solves=0,old_surface_fits=0,
             new_H_solves=0,original_physical_map_interpolations=0,stages={})
    def save():
        rep['science_ns']=time.perf_counter_ns()-tick
        p=root/'summary.tmp';p.write_text(json.dumps(rep,allow_nan=False)+'\n');p.replace(root/'summary.json')
    save()
    try:
        if digest(args.parent_return)!=cfg['parent_sha256']:raise ValueError('Unexpected parent return')
        par=json.loads(args.parent_return.read_bytes());models=[];grids=[]
        for tag,group in (('coarse','candidates'),('fine','independent')):
            row=next(z for z in par[group] if z['id']==3)
            if row['field']['sha256']!=cfg[tag+'_sha256']:raise ValueError('Parent physical position differs')
            m=Positions(getattr(args,tag),cfg[tag+'_sha256'],cfg);models.append(m)
            g=Grid(m,np.arange(len(m.t)),np.arange(len(m.u)));grids.append(g)
        cm,fm=models;cg,fg=grids
        if abs(cm.T-fm.T)>1e-13 or abs(cm.left-fm.left)>1e-13 or abs(cm.right-fm.right)>1e-13:
            raise ValueError('Work/hold clocks do not describe the same domain')
        z=np.zeros(cm.dim)
        # Keep each archived sharp radial join on the full acceptance grid.
        # The derivative working grid also includes the worst inherited curvature.
        peak=np.unravel_index(np.argmax(cm.oldk),cm.oldk.shape)
        train=Grid(cm,np.unique(np.r_[np.arange(0,len(cm.t),cfg['radial_stride']),peak[0],len(cm.t)-1]),
                     np.unique(np.r_[np.arange(0,len(cm.u),cfg['angle_stride']),peak[1]]))
        rep['input_scope']=dict(preserved_patch_upper=cm.left,identity_from=cm.right,
            common_domain_end=cm.T,coarse_sites=list(cg.shape),held_sites=list(fg.shape),
            basis_dimensions=[cm.n,cm.m,cm.dim],pole=par['new_mirror_projected_pole'],
            waist_four_axes=par['source_geometry'],parent_map_id=3,
            clock_positivity='radial nonnegative cubic partition plus angular derivative Lipschitz remainder on 4096 periods nodes; floating bound',
            phase_scope='all archived physical pairs per leaf, real phase in [0,pi/2] modulo the half-turn of their first forms')
        rep['baseline']={}
        for key,m,g in zip(('coarse','fine'),models,grids,strict=True):
            d=g.eval(z,True);rd=stats(m,z,g,d,True)
            rd['parent_curvature_error']=float(abs(d['k']-m.oldk).max())
            rd['parent_support_error']=float(abs(d['support']-m.olds).max())
            rep['baseline'][key]=rd
        save()
        seed=arclength_seed(cm,cg);options=[]
        for alpha in (0.,.25,.5,.75,1.):
            v=alpha*seed
            bound=cm.minimum_clock(v)
            if bound>.08:
                read=stats(cm,v,cg,cg.eval(v,True),True)
                options.append((read['sample_common_lower'],alpha,read))
        if not options:raise ValueError('Constant clock was lost')
        best=min(options,key=lambda x:x[0]);z=best[1]*seed
        rep['arclength_seed']=[dict(factor=alpha,read=read) for _,alpha,read in options]
        rep['arclength_selected']=best[1]
        record(root/'clock-seed.npz',seed=seed,selected=z,knots=cm.knots,frequencies=cm.k);save()
        for name,idx in (('clock',np.arange(cm.ns,cm.dim)),('shape-and-clock',np.arange(cm.dim))):
            z,hist=optimize(train,cg,z,idx,cfg,root,name)
            entry=dict(history=hist);rep['stages'][name]=entry
            for key,m,g in zip(('coarse','fine'),models,grids,strict=True):
                d=g.eval(z,True);entry[key]=stats(m,z,g,d,True)
                entry[key]['file']=joined_file(root,name+'-'+key+'.npz',m,g,z,d)
                save()
        rep['scope']='A single explicit radial multiplier and an increasing material clock act on the same parent position. No angular position interpolation is used. Identity on the open swept cylinder and near the Cartesian pole. Geometry, metric and all phase extrema are at the recorded physical sites; positive reach and a common metric have independent continuous closure requirements.'
        rep['status']='completed';save()
        print('CLOSED_RADIUS_CLOCK_RETURN',json.dumps(rep),flush=True)
    except Exception as e:
        rep.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
