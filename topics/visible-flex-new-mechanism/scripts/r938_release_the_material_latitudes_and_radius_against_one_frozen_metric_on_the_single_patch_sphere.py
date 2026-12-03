"""Release the material latitudes and a physical radius; freeze one explicit metric for all reads."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r938_change_the_registered_material_clock_and_physical_radius_on_the_single_patch_sphere as old
import r938_keep_only_a_transported_true_waist_patch_on_the_frozen_complete_Green_sphere as donor

ORD=old.ORDERS
dot=old.dot


def product(f,g):
    return np.stack((f[0]*g[0],f[1]*g[0]+f[0]*g[1],f[2]*g[0]+f[0]*g[2],
        f[3]*g[0]+2*f[1]*g[1]+f[0]*g[3],
        f[4]*g[0]+f[1]*g[2]+f[2]*g[1]+f[0]*g[4],
        f[5]*g[0]+2*f[2]*g[2]+f[0]*g[5]))


def radial_xyz(W,f):
    e=np.exp(f[0])
    fac=np.stack((e,e*f[1],e*f[2],e*(f[3]+f[1]**2),
                  e*(f[4]+f[1]*f[2]),e*(f[5]+f[2]**2)))
    return product(fac[...,None],W)


class Space:
    def __init__(self,T,cfg,clock,failed):
        self.T=T;self.left=cfg['left'];self.right=cfg['right_fraction']*T
        self.n=cfg['radial_count'];self.m=cfg['modes']
        size=self.n+6
        self.knots=np.r_[np.zeros(4),np.linspace(0.,1.,size-2)[1:-1],np.ones(4)]
        self.b=BSpline(self.knots,np.eye(size),3,extrapolate=False)
        self.k=2*np.arange(1,self.m+1)
        self.positive=np.arange(4096)*np.pi/4096
        # The inherited map is the accepted angular-only map. Its true image
        # remains the fifteenth physical sphere. Reuse the actual failed
        # radius direction as an optional trial, never as the geometry baseline.
        nf=self.n*(self.m+1);nc=self.n*self.m
        self.dim=nf+2*nc+2*self.n;self.shape_n=nf;self.clock0=np.asarray(clock[nf:]).reshape(self.n,self.m)
        self.failed=failed[:nf].copy()
        self.sizes=[nf,nc,nc,self.n,self.n]
        self.pole=cfg['metric_pole_scale_squared']

    def split(self,z):
        f,h,c,a,b=np.split(z,np.cumsum(self.sizes)[:-1])
        return (f.reshape(self.n,self.m+1),h.reshape(self.n,self.m),
                self.clock0+c.reshape(self.n,self.m),a,b)

    def basis(self,t,i):
        x=(np.asarray(t)-self.left)/(self.right-self.left)
        return self.b(np.clip(x,0,1),nu=i)[...,3:-3]*((x>=0)&(x<=1))[...,None]/(self.right-self.left)**i

    def angular(self,u,kind,j):
        cos=kind!='clock'
        k=np.r_[0,self.k] if kind=='height' else self.k
        scale=k.astype(float)**(j if cos else j-1)
        fun=np.cos if cos else np.sin
        return scale*fun(k*u[...,None]+j*np.pi/2)

    def jet(self,coef,t,u,kind,order=2,cache=None):
        rr,aa=(cache if cache is not None else ([self.basis(t,i) for i in range(order+1)],
                                          [self.angular(u,kind,j) for j in range(order+1)]))
        R=[v@coef for v in rr]
        return np.stack([np.sum(R[i]*aa[j],axis=-1) for i,j in ORD if i+j<=order])

    def bound_one(self,coef,frequencies):
        vals=1+coef@np.cos(frequencies[:,None]*self.positive)
        tail=abs(coef)@abs(frequencies)*np.pi/(2*len(self.positive))
        return min(1.,float(np.min(vals.min(1)-tail)))

    def charts(self,z):
        f,h,c,a,b=self.split(z)
        wh=np.zeros((self.n+6,self.m));wh[3:-3]=h
        j=np.arange(len(wh)-1)
        dh=3*(wh[1:]-wh[:-1])/((self.knots[j+4]-self.knots[j+1])*(self.right-self.left))[:,None]
        return self.bound_one(dh,self.k),self.bound_one(c,self.k)

    def reference(self,s,a,b):
        bs=self.basis(s,0)
        x=np.clip((s-self.left)/(self.right-self.left),0,1)
        w=x**3*(10-15*x+6*x*x)
        rad=(1-w)+w*(self.T-s)
        ar=np.exp(np.log(self.pole)*w+bs@a)
        gr=rad**2*np.exp(np.log(self.pole)*w+bs@b)
        return ar,gr


class Grid:
    def __init__(self,space,t,u,W):
        self.space=space; self.t=np.asarray(t);self.u=np.asarray(u);self.W=W
        self.T=self.t if self.t.ndim==2 else self.t[:,None]
        self.U=self.u if self.u.ndim==2 else self.u[None,:]
        self.rad=[space.basis(self.T,i) for i in range(3)]
        self.ang={kind:[space.angular(self.U,kind,j) for j in range(3)] for kind in ('height','level','clock')}

    def evaluate(self,z,full=False):
        S=self.space;f,h,c,a,b=S.split(z);order=2 if full else 1
        ef=S.jet(f,self.T,self.U,'height',order,(self.rad[:order+1],self.ang['height'][:order+1]))
        D=S.jet(h,self.T,self.U,'level',order,(self.rad[:order+1],self.ang['level'][:order+1]))
        s=D[0]+self.T;st=1+D[1];su=D[2]
        q=S.jet(c,s,self.U,'clock',order,([S.basis(s,i) for i in range(order+1)],self.ang['clock'][:order+1]))
        theta=self.U+q[0];j=1+q[2]
        if np.min(st)<=0 or np.min(j)<=0:raise ValueError('Nonpositive global material chart')
        # In (s,u), t_s=1/st and t_u=-su/st. At fixed final
        # longitude, u_s=-q_s/(1+q_u); at fixed s, u_theta=1/(1+q_u).
        A=1/st;B=-su/st;C=-q[1]/j;Dinv=1/j
        it_s=A+B*C; iu_s=C; it_th=B*Dinv; iu_th=Dinv
        scale=np.exp(ef[0])[...,None]
        X,T,U=self.W[:3];Y=scale*X
        Yt=scale*(T+ef[1,...,None]*X);Yu=scale*(U+ef[2,...,None]*X)
        Ts=it_s[...,None]*Yt+iu_s[...,None]*Yu
        Us=it_th[...,None]*Yt+iu_th[...,None]*Yu
        E,F,G=dot(Ts,Ts),dot(Ts,Us),dot(Us,Us)
        Aref,Cref=S.reference(s,a,b)
        cross=np.cross(Us,Ts);perp=dot(cross,cross)/G
        metric=np.stack((E,F,G));ref=np.stack((Aref,Cref))
        if np.any(perp<=0) or np.any(Cref<=0):raise ValueError('Scalar/reference rank')
        fe=np.stack((np.log(perp/Aref),np.log(G/Cref),F/np.sqrt(Cref*perp)))
        if not full:return fe
        # Express both forward coordinate Hessians in the original basis.
        Dh=np.stack((D[3],D[4],D[5]))
        Qh=np.stack((q[3]*st**2+q[1]*D[3],
                     q[3]*st*su+q[4]*st+q[1]*D[4],
                     q[3]*su**2+2*q[4]*su+q[5]+q[1]*D[5]))
        Yold=radial_xyz(self.W,ef)
        # The ordinary second derivative of the same composed position equals
        # (Y_ij-Y_s s_ij-Y_theta theta_ij) contracted twice with the inverse.
        H=Yold[3:]-Ts[None]*Dh[...,None]-Us[None]*Qh[...,None]
        def sec(x,y,v,w):
            return H[0]*(x*v)[...,None]+H[1]*(x*w+y*v)[...,None]+H[2]*(y*w)[...,None]
        Wnew=np.stack((Y,Ts,Us,sec(it_s,iu_s,it_s,iu_s),sec(it_s,iu_s,it_th,iu_th),
                          sec(it_th,iu_th,it_th,iu_th)))
        _,kap,sup,radius,_=old.geometry(Yold)
        _,kp2,sp2,_,_=old.geometry(Wnew)
        A0=E/Aref-1;B0=F/np.sqrt(Aref*Cref);C0=G/Cref-1
        rel=.5*abs(A0+C0)+np.hypot(.5*(A0-C0),B0)
        # Lie derivative of the actual induced metric under unit theta translation.
        # V=(it_th,iu_th) in the old coordinates. Differentiate using the two
        # forward coordinate Hessians: dV=-J^{-1}(dJ)V.
        def deriv_v(i):
            ds=Dh[i]*it_th+Dh[i+1]*iu_th
            dq=Qh[i]*it_th+Qh[i+1]*iu_th
            return -it_s*ds-it_th*dq,-iu_s*ds-iu_th*dq
        dv0=deriv_v(0);dv1=deriv_v(1)
        Vt=(Yold[3]*it_th[...,None]+Yold[4]*iu_th[...,None]
              +Yold[1]*dv0[0][...,None]+Yold[2]*dv0[1][...,None])
        Vu=(Yold[4]*it_th[...,None]+Yold[5]*iu_th[...,None]
              +Yold[1]*dv1[0][...,None]+Yold[2]*dv1[1][...,None])
        L0=2*dot(Yold[1],Vt);L1=dot(Yold[1],Vu)+dot(Yold[2],Vt);L2=2*dot(Yold[2],Vu)
        e,ff,g=dot(Yold[1],Yold[1]),dot(Yold[1],Yold[2]),dot(Yold[2],Yold[2])
        over=ff/g;unit=dot(np.cross(Yold[2],Yold[1]),np.cross(Yold[2],Yold[1]))/g
        l0=(L0-2*over*L1+over**2*L2)/unit
        l1=(L1-over*L2)/np.sqrt(unit*g);l2=L2/g
        lie=.5*abs(l0+l2)+np.hypot(.5*(l0-l2),l1)
        return dict(features=fe,metric=metric,ref=ref,relative=rel,s=s,clock=theta,Y=Wnew,original_jets=Yold,
               k=kap,support=sup,radius=radius,perp=perp,height=ef,level=D,clock_offset=q,
               chart_min=[float(st.min()),float(j.min())],chain_curvature_error=float(abs(kap-kp2).max()),
               chain_support_error=float(abs(sup-sp2).max()),lie=lie)


def metrics(grid, z, g):
    rho=.2*g['radius'].max()
    i=np.unravel_index(np.argmax(g['relative']),g['relative'].shape)
    h=np.unravel_index(np.argmax(g['k']),g['k'].shape)
    immutable=np.broadcast_to((grid.T<=grid.space.left)|(grid.T>=grid.space.right),g['s'].shape)
    frozen_error=float(np.max(np.abs(g['Y'][:,immutable]-grid.W[:,immutable]))) if immutable.any() else None
    return dict(fixed_open_collar_sixjet_error=frozen_error,fixed_metric_relative=float(g['relative'].max()),fixed_metric_rms=float(np.sqrt(np.mean(g['relative']**2))),
      largest_relative_at_s_theta=[float(g['s'][i]),float(g['clock'][i])],
      lie_relative_max=float(g['lie'].max()),lie_relative_rms=float(np.sqrt(np.mean(g['lie']**2))),
      max_curvature=float(g['k'].max()),support_min=float(g['support'].min()),radius_max=float(g['radius'].max()),
      curvature_at_s_theta=[float(g['s'][h]),float(g['clock'][h])],
      diameter_curvature_budget=float(rho*g['k'].max()-1),
      support_budget=float(g['support'].min()-rho),position_shift=float(np.max(np.linalg.norm(g['Y'][0]-grid.W[0],axis=-1))),
      actual_new_latitude_shift=float(abs(g['level'][0]).max()),global_chart_derivative_lower=list(grid.space.charts(z)),
      chain_curvature_error=g['chain_curvature_error'],chain_support_error=g['chain_support_error'])


def georows(g,rad=None):
    rmax=g['radius'].max() if rad is None else rad
    return np.stack((.2*rmax*g['k']-1.,(.2*rmax-g['support'])/.30,(g['radius']-1.49)/.3))


def subgrid(g,ri,ui):
    return Grid(g.space,g.t[ri],g.u[ui],g.W[:,ri][:,:,ui])


def fit_reference(grid,z):
    S=grid.space;d=grid.evaluate(z,True)
    # Degree and gauge are fixed before and across all independent reads.
    rr=S.basis(grid.t,0);w=np.sqrt(np.maximum(1e-10,np.gradient(grid.t)))
    for j,off in enumerate((-2*S.n,-S.n)):
        yy=(d['perp'] if j==0 else d['metric'][2])/d['ref'][j]
        rhs=np.log(yy).mean(axis=1)
        coeff=np.linalg.lstsq(rr*w[:,None],rhs*w,rcond=1e-12)[0]
        z[off:off+S.n if j==0 else None]+=coeff
    return z


def solve(grid,guard,z,ids,cfg,out,stage,save,steps):
    S=grid.space; train=subgrid(grid,np.arange(0,len(grid.t),cfg['t_stride']),
                                np.arange(0,len(grid.u),cfg['u_stride']))
    for iteration in range(cfg['iterations']):
        base=guard.evaluate(z,True);bestread=metrics(guard,z,base)
        coarse=grid.evaluate(z,True)
        objective=max(bestread['fixed_metric_relative'],float(coarse['relative'].max()))
        rr=train.evaluate(z).ravel()
        gg=georows(base);idsgeo=old.pick_rows(gg,cfg['active_geometry'])
        uni=np.unique(idsgeo);ri,ui=np.unravel_index(uni,gg.shape[1:])
        pos=np.unravel_index(np.argmax(base['radius']),base['radius'].shape)
        r=np.unique(np.r_[ri,pos[0]]);u=np.unique(np.r_[ui,pos[1]])
        mini=subgrid(guard,r,u);ir=np.searchsorted(r,ri);iu=np.searchsorted(u,ui)
        im=np.searchsorted(r,pos[0]);jm=np.searchsorted(u,pos[1]);cols=np.searchsorted(uni,idsgeo)
        # Bring the worst full-grid relative metric sites into the working
        # objective without pretending they lie on the same new latitude.
        worst=np.argpartition(base['relative'].ravel(),-cfg['active_metric'])[-cfg['active_metric']:]
        wr,wu=np.unravel_index(worst,base['relative'].shape)
        rw,uw=np.unique(wr),np.unique(wu); hot=subgrid(guard,rw,uw)
        wi,wj=np.searchsorted(rw,wr),np.searchsorted(uw,wu)
        def value(y):
            q=train.evaluate(y).ravel()
            qh=hot.evaluate(y)[:,wi,wj].ravel()
            # The geometric rows depend on radius coefficients alone.
            # This auxiliary grid uses the current active global radius site.
            g=mini.evaluate(y,True);rad=g['radius'][im,jm]
            vals=np.stack((.2*rad*g['k'][ir,iu]-1,(.2*rad-g['support'][ir,iu])/.30,
                            (g['radius'][ir,iu]-1.49)/.3))
            return np.r_[q,qh,np.take_along_axis(vals,cols,axis=1).ravel()]
        basev=value(z);ng=idsgeo.size;nm=len(basev)-ng
        j=[];fd=cfg['difference_step']
        for h in ids:
            ed=np.zeros_like(z);ed[h]=fd
            j.append((value(z+ed)-value(z-ed))/(2*fd))
        J=np.stack(j,axis=1)
        x0=basev[:nm];Am,Ag=J[:nm],J[nm:]
        selector=np.unique(np.r_[np.arange(0,nm,cfg['lp_stride']),
                    np.argpartition(abs(x0),-cfg['lp_top'])[-cfg['lp_top']:]])
        Ax,xv=Am[selector],x0[selector];nn=len(xv)
        U=np.vstack((np.column_stack((Ax,-np.ones(nn))),np.column_stack((-Ax,-np.ones(nn))),
                     np.column_stack((Ag,np.zeros(ng)))))
        b=np.r_[-xv,xv,max(-.003,float(gg.max()))+.00003-basev[nm:]]
        trust=np.repeat(cfg['trust_per_block'],S.sizes)[ids]
        res=linprog(np.r_[np.zeros(len(ids)),1.],A_ub=U,b_ub=b,bounds=[(-rr,rr) for rr in trust]+[(0,None)],method='highs')
        G=Am.T@Am+cfg['ridge']*np.diag(1/trust**2);rhs=-Am.T@x0
        ls=np.linalg.solve(G,rhs);ls/=max(float(np.max(abs(ls)/trust)),1.)
        proposals=[('rms',ls)]
        if res.success:proposals.append(('sup',res.x[:-1]))
        if stage=='new-levels' and iteration==0:
            # Match the angular variation of the transverse length by moving
            # the actual leaves. Integrate the radial displacement through
            # endpoint-clamped splines and test both signs on both full guards.
            ds=np.sqrt(base['perp'])
            target=ds/ds.mean(axis=1,keepdims=True)-1
            spectral=2*target@np.cos(guard.u[:,None]*S.k)/len(guard.u)
            weight=np.sqrt(np.maximum(np.gradient(guard.t),1.e-12))
            basis=S.basis(guard.t,1)
            coeff=np.linalg.lstsq(basis*weight[:,None],spectral*weight[:,None],rcond=1.e-12)[0]
            v=np.zeros(S.dim);v[S.shape_n:S.shape_n+S.n*S.m]=coeff.ravel()
            v=v[ids];v/=max(1.,float(np.max(abs(v)/trust)))
            proposals.extend([('transverse-length',v),('reverse-transverse-length',-v)])
        if stage=='shape-and-levels' and iteration==0:
            # This is the archived, nonzero (geometry-failing) radius
            # direction. It is merely proposed, tested under today's chart.
            direction=np.zeros(S.dim);direction[:S.shape_n]=S.failed
            proposals.append(('previous-physical-direction',direction[ids]))
        best=None;hist=dict(iteration=iteration,before=bestread,working_lp_success=bool(res.success),trials=[])
        steps.append(hist)
        if iteration==0:
            delta=np.zeros_like(z);v=np.cos(np.arange(len(ids))+.114);v/=np.linalg.norm(v);delta[ids]=3*fd*v
            hist['jacobian_direction_error']=float(np.max(abs((value(z+delta)-value(z-delta))/(6*fd)-J@v)))
        for name,direction in proposals:
            for frac in cfg['step_sizes']:
                y=z.copy();y[ids]+=frac*direction
                lower=S.charts(y)
                if min(lower)<cfg['min_chart_speed']:
                    hist['trials'].append([name,frac,'chart',list(lower)]);continue
                dp=grid.evaluate(y,True);gf=guard.evaluate(y,True)
                hinge=max(float(georows(dp).max()),float(georows(gf).max()))
                score=max(float(dp['relative'].max()),float(gf['relative'].max()))
                hist['trials'].append([name,frac,score,hinge,float(abs(gf['level'][0]).max())])
                if hinge<=1.e-10 and score<objective-1.e-7 and (best is None or score<best[0]):
                    best=(score,y,name,frac)
        if best is None:save();break
        _,z,name,frac=best;hist['selected']=[name,frac]
        hist['state']=old.record(out/(stage+'-step-'+str(iteration)+'.npz'),controls=z,
                                  inherited_clock=S.clock0,knots=S.knots,frequencies=S.k)
        save()
    return z,steps


def original_column(mat,state,waist,t,u,opt):
    # Evaluate the original explicit ID 3 construction at this actual angle
    # and all requested radial positions. All providers are used unchanged;
    # there is no interpolation of a previously tabulated XYZ field.
    L=donor.Layout(mat,state,waist,t,np.array([u]))
    t=L.t;q=L.u;left=opt['t0'];right=opt['t1']
    J=donor.J;mul=donor.mul
    one=J(np.ones_like(t+q))
    mask=donor.angular_mask(q,opt['hard_half_angle'],opt['outer_half_angle'])
    eta_mid,coef,_=donor.bridge_eta(L.E,t,L.sj,left,right,opt['degree'])
    eta=L.E0+mul(mask,eta_mid-L.E0)
    if not opt['global_beta'] or coef<=0 or np.min(L.beta[2])<=0:
        raise ValueError('Different material patch chart')
    weight=one-donor.smooth((eta-J(np.full_like(eta[0],opt['eta0'])))/(opt['eta1']-opt['eta0']))
    angular,res=donor.inverse_comp(L.E,L.P,t,eta,L.E0,right,(weight[0]<1)&(t<right))
    theta=angular+mul(weight,L.beta-angular)
    radius=donor.root(2*(L.w+L.correction))
    return L.make(eta,theta,radius)[:,:,0,:],res


def fresh_actual(S,z,cfg,mat,state,waist,opt,out,name):
    n,m=cfg['new_held']
    u=(np.arange(m)+.413)*2*np.pi/m
    uniform=(np.arange(n)+.219)*S.T/n
    s=np.unique(np.r_[0.,.0037,.007,.009,.01017,uniform,
                       mat.tl+.00024,mat.tr-.00024,mat.tr+.00024,S.T*(1-1.7e-4)])
    if np.any(s>=S.T):raise ValueError('Fresh polar regular grid')
    sig=s[:,None];t=np.broadcast_to(sig,(len(s),len(u))).copy()
    h=S.split(z)[1];U=u[None,:];lo=np.zeros_like(t);hi=np.full_like(t,S.T)
    for _ in range(48):
        a=S.jet(h,t,U,'level',1);r=t+a[0]-sig
        take=abs(r)>8.e-14
        if not take.any():break
        lo=np.where(take&(r<0),t,lo); hi=np.where(take&(r>0),t,hi)
        v=t-r/(1+a[1]);t=np.where(take,np.where((v>lo)&(v<hi),v,.5*(lo+hi)),t)
    inverse_error=float(abs(t+S.jet(h,t,U,'level',0)[0]-sig).max())
    if inverse_error>3.e-12:raise ValueError('Failed actual new-level inversion')
    W=np.empty((6,len(s),len(u),3));inner_error=0.
    for j,v in enumerate(u):
        W[:,:,j,:],err=original_column(mat,state,waist,t[:,j],float(v),opt)
        inner_error=max(inner_error,err)
    grid=Grid(S,t,u,W);g=grid.evaluate(z,True);read=metrics(grid,z,g)
    read['all_phase_on_actual_new_levels']=old.bounds(g)
    read['new_level_inverse_error']=inverse_error
    read['parent_latitude_inverse_error']=inner_error
    read['new_level_count']=len(s);read['true_angular_columns']=len(u)
    file=old.record(out/(name+'-fresh-levels.npz'),s=s,original_t=t,original_u=u,
          actual_theta=g['clock'],physical_jets=g['Y'],material_metric=g['metric'],
          frozen_reference_diagonal=g['ref'],curvature=g['k'],support=g['support'],
          original_position_jets=W,controls=z,inherited_clock=S.clock0,knots=S.knots,freq=S.k,
          active=[S.left,S.right],full_meridian=S.T,pole_reference_factor=S.pole,
          Lie_operator=g['lie'])
    read['field']=file
    return read


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent-return','coarse','fine','failed','shoulder','disk','state','fifteen-config','donor-config','out'):
        ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    rep=dict(status='entered',old_Green_PDEs=0,old_donor_integrations=0,repeated_old_fits=0,
             stages={},new_full_position_reads=[],scope='Floating full-position metrics and candidate geometry; continuous closure and reach remain separate.')
    def save():
        rep['science_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(rep,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for nm,sha in cfg['inputs'].items():
            if old.digest(getattr(args,nm))!=sha:raise ValueError('Input identity '+nm)
        p=json.loads(args.parent_return.read_bytes())
        fcfg=json.loads(args.fifteen_config.read_bytes());dconfig=json.loads(args.donor_config.read_bytes())
        for nm,ky in [('coarse','coarse'),('fine','fine')]:
            if p['stages']['clock'][nm]['file']['sha256']!=cfg['inputs'][ky]:raise ValueError('Map/receipt identity')
        if p['stages']['shape-and-clock']['fine']['file']['sha256']!=cfg['inputs']['failed']:raise ValueError('Radius direction identity')
        with np.load(args.coarse,allow_pickle=False) as a:clock=a['controls'].copy()
        with np.load(args.failed,allow_pickle=False) as a:failed=a['controls'].copy()
        T=p['input_scope']['common_domain_end'];S=Space(T,cfg,clock,failed)
        grids=[]
        for nm in ('coarse','fine'):
            with np.load(getattr(args,nm),allow_pickle=False) as a:
                if not np.array_equal(clock,a['controls']) or not np.array_equal(a['knots0'],S.knots):
                    raise ValueError('Spline or frozen clock differs')
                grids.append(Grid(S,a['original_t'],a['original_u'],a['position_jets_in_original_labels']))
        cg,fg=grids
        if np.any(clock[:S.shape_n]) or S.left!=p['input_scope']['preserved_patch_upper'] or S.right!=p['input_scope']['identity_from']:
            raise ValueError('Physical baseline must be the archived unchanged image')
        with np.load(args.state,allow_pickle=False) as a:
            st={k:a[k] for k in ('r_nodes','green_regular_nodes','phase_periodic_nodes','controls')}
        D=donor.base.Donors(args,dconfig);mat=donor.g.Complete(D,st['controls'],dconfig)
        waist=donor.OriginalWaist(96);opt=fcfg['candidates'][3]
        rep['identity_check']=dict(meridian=mat.total,pole=p['input_scope']['pole'],
                      preserved_original_patch=[0,S.left],new_independent_of_previous_nodes=True)
        if abs(mat.total-S.T)>1e-13:raise ValueError('Original position meridian differs')
        reproduce=0.
        for i in [1,len(cg.u)//4,len(cg.u)//3]:
            w,_=original_column(mat,st,waist,cg.t,float(cg.u[i]),opt)
            reproduce=max(reproduce,float(np.max(abs(w-cg.W[:,:,i]))))
        rep['original_map_reconstruction_maximum_sixjet_error']=reproduce;save()
        if reproduce>5.e-7:raise ValueError('Original map reconstruction check')
        z=fit_reference(cg,np.zeros(S.dim))
        rep['baseline_fixed_metric']=metrics(fg,z,fg.evaluate(z,True))
        rep['fitted_initial_metric_controls']=z[-2*S.n:].tolist()
        save()
        for name,ids in (('new-levels',np.arange(S.shape_n,S.dim)),('shape-and-levels',np.arange(S.dim))):
            # The former independent grid is now an explicit full working guard.
            # A newly placed, independently reconstructed set of physical
            # s-levels below is not used to choose any direction or metric.
            hist=[];rep['stages'][name]=dict(history=hist);save()
            z,hist=solve(cg,fg,z,ids,cfg,out,name,save,hist)
            obj=dict(history=hist,archived_coarse=metrics(cg,z,cg.evaluate(z,True)),
                     archived_fine_guard=metrics(fg,z,fg.evaluate(z,True)))
            rep['stages'][name]=obj
            obj['frozen_controls']=old.record(out/(name+'-frozen.npz'),controls=z,
                   inherited_clock=S.clock0,knots=S.knots,freq=S.k,active=[S.left,S.right],
                   full_meridian=S.T,pole_reference_factor=S.pole)
            save()
            obj['physical_hold']=fresh_actual(S,z,cfg,mat,st,waist,opt,out,name)
            rep['new_full_position_reads'].append(name);save()
        rep['status']='complete';save()
        print('NEW_LATITUDE_FIXED_METRIC_RETURN',json.dumps(rep),flush=True)
    except Exception as e:
        rep.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
