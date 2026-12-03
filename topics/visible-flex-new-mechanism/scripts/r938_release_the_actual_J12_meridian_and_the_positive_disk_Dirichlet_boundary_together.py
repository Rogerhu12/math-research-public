"""Release the actual common meridian and full polar Dirichlet data on the returned J12 bridge."""
import argparse
import copy
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr

from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import (
    Disk, clean, digest, dump, spectrum)
from r938_restore_the_returned_J12_cap_and_impose_every_hard_physical_rim_trace import (
    coeff, disk_corrections, support_read)
from r938_continue_the_actual_J12_cap_on_a_quartic_cauchy_collar_and_a_complete_angular_bridge import waves
from r938_restore_all_J12_Hermite_spans_and_guard_the_physical_bridge import (
    Compact, area_read, merit, normalize_radial, photo, restore, small, spread)


class FreeMeridian:
    """C4 compact perturbations of log p on open cells exterior to the saved quartic collar."""
    def __init__(self, old, windows, values):
        self.old, self.windows, self.values = old, windows, values

    def __call__(self, t):
        t = np.asarray(t)
        f = [np.zeros_like(t, dtype=np.result_type(t,float)) for _ in range(3)]
        for (a,b),weight in zip(self.windows,self.values):
            width=b-a
            y=(t-a)/width
            y=np.where((y.real>0)&(y.real<1),y,0.)
            h=y*(1-y)
            hp=1-2*y
            scale=weight*1024*width**2/40
            f[0]+=scale*h**5
            f[1]+=scale*5*h**4*hp/width
            f[2]+=scale*(20*h**3*hp**2-10*h**4)/width**2
        p,v,acc=self.old(t)
        ex=np.exp(f[0])
        return p*ex,(v+p*f[1])*ex,(acc+2*v*f[1]+p*(f[2]+f[1]**2))*ex


def trace_hessian(r,u,orders):
    """Real harmonic Dirichlet values Re(z^k)/[k(k-1)], with their physical spherical shape."""
    rr,th=np.meshgrid(r,u,indexing='ij')
    z=rr*np.exp(1j*th); c=np.cos(th);s=np.sin(th);w=np.sqrt(1+rr**2)
    basis=[[],[],[]]
    for k in orders:
        h=z**(k-2)
        xx,xy,yy=h.real,-h.imag,-h.real
        for dest,val in zip(basis,(w*(s*s*xx-2*s*c*xy+c*c*yy),
                  -w*w*(-s*c*xx+(c*c-s*s)*xy+s*c*yy),
                  w**3*(c*c*xx+2*c*s*xy+s*s*yy))):
            dest.append(val)
    return np.stack([np.stack(z,axis=-1) for z in basis])


class Polar:
    def __init__(self,parent,orders):
        self.parent=parent; self.orders=orders
        r=(1-np.cos(np.linspace(0,np.pi,39)))/2;u=(np.arange(92)+.19)*np.pi/92
        self.work=self.grid(r,u)
        self.rim=self.grid(np.array([1.]),np.arange(1024)*np.pi/1024)
        self.held=self.grid((1-np.cos(np.linspace(0,np.pi,57)))/2,
                            (np.arange(147)+.43)*np.pi/147)

    def grid(self,r,u):
        return (np.array(Disk(self.parent.old,r,u).fields(self.parent.h)),
                trace_hessian(r,u,self.orders),np.array(disk_corrections(r,u,self.parent.modes)))

    @staticmethod
    def fields(grid,y,c):
        base,ext,inside=grid
        return base+ext@y+inside@c

    def trace(self,y,c,n):
        fields=self.fields(self.rim,y,c)
        return np.stack([coeff(v[0],n) for v in fields])

    @staticmethod
    def report(fields):
        l,m,n=fields; res=l*n-m*m-1;lo,hi=spectrum(l,m,n)
        return dict(rms=np.sqrt(np.mean(res**2)),peak=np.max(abs(res)),minimum=lo.min(),maximum=hi.max())

    def linear(self,y,c):
        l,m,n=self.fields(self.work,y,c)
        def j(a):
            return (n[...,None]*a[0]-2*m[...,None]*a[1]+l[...,None]*a[2]).reshape(l.size,-1)
        ic=j(self.work[2]);tr=j(self.work[1])
        return np.linalg.lstsq(ic,-tr,rcond=2e-11)[0],np.linalg.norm(tr,axis=0)

    def correct(self,y,c,floor,iterations):
        c=c.copy();steps=0
        for _ in range(iterations):
            l,m,n=self.fields(self.work,y,c);e=l*n-m*m-1
            ic=self.work[2]
            j=(n[...,None]*ic[0]-2*m[...,None]*ic[1]+l[...,None]*ic[2]).reshape(e.size,-1)
            dz=np.linalg.lstsq(j,-e.ravel(),rcond=2e-11)[0]
            before=np.linalg.norm(e)
            if np.linalg.norm(dz)<1e-12:break
            for h in (1.,.5,.25,.125,.0625):
                z=c+h*dz;a,b,d=self.fields(self.work,y,z)
                if spectrum(a,b,d)[0].min()>floor and np.linalg.norm(a*d-b*b-1)<before*(1-1e-12):
                    c=z;steps+=1;break
            else:break
        return c,steps


class EndLift:
    """B_T=p²m_T, B'_T=ik p n_T; the common mean variable is n, including both endpoints."""
    def __init__(self,base,a,d,jump,dp,k):
        self.base,self.a,self.d=base,a,d
        self.b=dp**2*jump[1]
        self.bdot=1j*k*dp*jump[2]
        self.b[0]=jump[2,0];self.bdot[0]=0.

    def __call__(self,s,order=0):
        x=np.clip((np.asarray(s)-self.a)/(self.d-self.a),0,1)
        # The value/slope Hermite cardinal polynomials have a zero 2-jet at the left.
        # At the far end their jets are (1,0,0) and (0,1,0), respectively.
        if order==0:
            u=x**3*(10-15*x+6*x*x)
            v=(self.d-self.a)*x**3*(-4+7*x-3*x*x)
        elif order==1:
            u=30*x*x*(1-x)**2/(self.d-self.a)
            v=x*x*(-12+28*x-15*x*x)
        else: raise ValueError('only B and its first derivative are used')
        return self.base(s,order)+u[...,None]*self.b+v[...,None]*self.bdot


class Family:
    def __init__(self,d,disk,cfg):
        self.d=d;self.polar=Polar(disk,cfg['dirichlet_orders'])
        f=d.free_knots
        nearest=lambda v:f[np.argmin(abs(f-(d.collar+v*(d.d-d.collar))))]
        self.windows=np.array([(nearest(a),nearest(b)) for a,b in cfg['meridian_windows']])
        if np.any(self.windows[:,1]<=self.windows[:,0]):raise ValueError('collapsed meridian window')
        self.lift_start=nearest(cfg['terminal_lift_start'])
        self.na=len(self.windows);self.nb=len(cfg['dirichlet_orders'])
        self.basec=disk.c.copy()
        self.zero_trace=self.polar.trace(np.zeros(self.nb),self.basec,d.j+1)
        mismatch=np.max(abs(self.zero_trace-d.right))
        if mismatch>1e-10: raise ArithmeticError('incompatible saved polar registration: '+str(mismatch))

    def data(self,y,c):
        d=copy.copy(self.d)
        d.metric=FreeMeridian(self.d.metric,self.windows,y[:self.na])
        # Incrementing the actual finite trace preserves the exact archived baseline,
        # including its published roundoff truncation at frequencies above the disk degree.
        delta=self.polar.trace(y[self.na:],c,d.j+1)-self.zero_trace
        d.right=self.d.right+delta
        p=d.metric(d.d)[0]
        d.base=EndLift(self.d.base,self.lift_start,d.d,delta,p,d.k)
        return d

    def disk(self,y,c):
        polar=self.polar
        class Instance:
            def evaluate(self,r,u):
                return polar.fields(polar.grid(r,u),y[-len(polar.orders):],c)
        return Instance()


def frequencies(view,x):
    co=view.shape(x);e2=[];m0=[];rmax=0.;peak=None
    for i in range(0,len(view.t),32):
        sl=slice(i,i+32)
        a,b,d=[waves(q[sl],view.count,view.shift) for q in co]
        e=a*d-b*b+view.acc[sl,None]/view.p[sl,None]
        z=np.fft.rfft(e,axis=1)/view.count
        e2.append(np.abs(z)**2)
        m0.append(z[:,0].real)
        worst=np.max(abs(e),axis=1)
        j=np.argmax(worst)
        if worst[j]>rmax:
            peak = np.abs(z[j,:min(17,z.shape[1])]).copy()
            rmax=worst[j]
    allq=np.concatenate(e2);weights=normalize_radial(view.t)
    v=weights@allq;v[1:]*=2
    if view.count%2==0:v[-1]*=.5
    return dict(half_frequency_energy_j0_j1to4_j5to12_j13plus=
            [float(v[0]),float(v[1:5].sum()),float(v[5:13].sum()),float(v[13:].sum())],
            max_abs_angular_mean=np.max(abs(np.concatenate(m0))),peak_circle_abs_DFT_j0_to_16=peak)


def coupled_directions(fam,x,y,c,t,angles,cfg):
    now=Compact(fam.data(y,c),t,angles,.23)
    scale=now.max_column_scales()
    base,r,raw=now.linear(x,scale,cfg)
    f=np.stack(now.fields(x))
    e=f[0]*f[2]-f[1]**2+now.acc[:,None]/now.p[:,None]
    rad=.65*normalize_radial(t)+.35/len(t)
    fac=np.sqrt(rad[:,None]/angles)*np.sqrt(1+np.minimum(4.,abs(e)))
    wf=np.sqrt(rad[:,None]/angles)*cfg['tensor_trust']
    tang,tr_scale=fam.polar.linear(y[fam.na:],c)
    npar=len(y);center=np.linalg.norm(r)
    cols=np.empty((len(r),npar))
    def combined(z,cc):
        obj=Compact(fam.data(z,cc),t,angles,.23)
        H=np.stack(obj.fields(x))
        data=raw(H)
        data[0]+=(obj.acc/obj.p-now.acc/now.p)[:,None]*fac
        return np.r_[data.ravel(),((H-f)*wf).ravel()]
    for j in range(npar):
        dy=np.zeros(npar);dy[j]=1
        dc=tang@dy[fam.na:]
        h=cfg['derivative_step']
        cols[:,j]=(combined(y+h*dy,c+h*dc)-combined(y-h*dy,c-h*dc))/(2*h)
    # Estimate conditioning of the new physical controls independently from the 14,282 local ones.
    norm=np.maximum(np.linalg.norm(cols,axis=0),cfg['min_column_norm'])
    step_scale=1/norm
    jp=cols*step_scale
    del cols
    g=jp.T@r
    gram=jp.T@jp
    log=dict(frozen_work_norm=center,physical_column_norm=norm,
            physical_gradient=g,standardized_gram_eigen=np.linalg.eigvalsh(gram),
            disk_base_tangent_column_norm=tr_scale)
    dx0=np.zeros_like(x)
    pure=-np.linalg.solve(gram+cfg['outer_damping']**2*np.eye(npar),g)*step_scale
    op=LinearOperator((len(r)+npar,x.size+npar),
        matvec=lambda q:np.r_[base@q[:x.size]+jp@q[x.size:],cfg['outer_damping']*q[x.size:]],
        rmatvec=lambda v:np.r_[base.rmatvec(v[:-npar]),jp.T@v[:-npar]+cfg['outer_damping']*v[-npar:]],dtype=float)
    ls=lsmr(op,-np.r_[r,np.zeros(npar)],damp=cfg['damping'],maxiter=cfg['lsmr_iterations'],atol=1e-7,btol=1e-7)
    dx=ls[0][:x.size].reshape(x.shape)*scale
    joint=ls[0][x.size:]*step_scale
    rng=np.random.default_rng(7189)
    v=rng.normal(size=npar);v/=np.linalg.norm(v)
    gdir=step_scale*v;dc=tang@gdir[fam.na:]
    h=cfg['derivative_step']/4
    diff=(combined(y+h*gdir,c+h*dc)-combined(y-h*gdir,c-h*dc))/(2*h)
    log['mixed_direction_relative_error']=np.linalg.norm(diff-jp@v)/max(1e-10,np.linalg.norm(diff))
    # ReLU principal-value rows can kink at threshold; errors are reported as finite derivatives.
    if not np.isfinite(log['mixed_direction_relative_error']) or log['mixed_direction_relative_error']>.025:
        raise ArithmeticError('inconsistent combined physical direction: '+str(log['mixed_direction_relative_error']))
    log.update(lsmr_flag=int(ls[1]),lsmr_iterations=int(ls[2]),physical_only_step=pure,coupled_step=joint)
    return [('physical-only',dx0,pure),('joint',dx,joint)],tang,log


def seam_check(view,d,x):
    f=view.shape(x)
    return [[float(np.max(abs(waves(z[pos],view.count,view.shift)-waves(v,view.count,view.shift))))
             for z,v in zip(f,side)] for pos,side in [(0,d.left),(-1,d.right)]]


def run(o,cfg,report,push):
    sc=json.loads(o.span_config.read_bytes());sp=json.loads(o.span_summary.read_bytes())
    if digest(o.span_config)!=cfg['hashes']['span_config'] or digest(o.span_summary)!=cfg['hashes']['span_summary']:
        raise ValueError('unbound fourth-run summary')
    if sp['source_sha256']!=cfg['span_source_sha256'] or sp['config_sha256']!=digest(o.span_config):
        raise ValueError('wrong all-span parent source/config')
    if digest(o.span_state)!=sp['final_state']['sha256'] or digest(o.span_audit)!=sp['audit_fields']['sha256']:
        raise ValueError('wrong returned physical tensors')
    d,disk,_,_,inner_sig=restore(o,sc)
    with np.load(o.span_state,allow_pickle=False) as f:
        x=f['x'].copy();sig=str(f['signature'])
        if sig!=hashlib.sha256((inner_sig+digest(o.final)+digest(o.span_config)).encode()).hexdigest():
            raise ValueError('different parent physical model')
    fam=Family(d,disk,cfg);y=np.zeros(fam.na+fam.nb);c=fam.basec.copy()
    def save(name):
        p=o.out/(name+'.npz')
        np.savez_compressed(p,x=x,y=y,disk_clamped=c,windows=fam.windows,
                orders=cfg['dirichlet_orders'],lift_start=fam.lift_start,span_signature=sig,
                source_config=digest(o.config),parent_state=digest(o.span_state))
        return dict(file=p.name,bytes=p.stat().st_size,sha256=digest(p))
    with np.load(o.span_audit,allow_pickle=False) as f:
        if str(f['signature'])!=sig or not np.array_equal(f['shape_x'],x):
            raise ValueError('different every-span audit')
        ids=np.unique(np.r_[0,len(f['t'])-1,np.linspace(0,len(f['t'])-1,37,dtype=int)])
        probe=Compact(fam.data(y,c),f['t'][ids],len(f['u']),.375)
        err=[np.max(abs(a-f[k][ids])) for a,k in zip(probe.shape(x),('l','m','n'))]
        report['restored_official_tensor_max']=err
        if max(err)>4e-7:raise ArithmeticError('actual bridge did not restore')
    bk=d.breaks;fk=d.free_knots
    g3=(1+np.polynomial.legendre.leggauss(3)[0])/2
    guard_t=np.unique(np.r_[bk,spread(bk,g3)])
    fit_t=np.unique(np.r_[np.linspace(0,d.d,cfg['work_uniform']),fk,spread(fk,[.063,.25,.53,.77,.94])])
    report['windows']=fam.windows;report['orders']=cfg['dirichlet_orders'];report['lift_start']=fam.lift_start
    report['work_guard_sizes']=[len(fit_t),cfg['fit_angles'],len(guard_t),cfg['guard_angles']]
    report['steps']=[]
    def measured(q,s,xx,fields=False):
        dd=fam.data(q,s)
        gd=Compact(dd,guard_t,cfg['guard_angles'],.5)
        row,_=gd.read(xx)
        pr=fam.polar.report(fam.polar.fields(fam.polar.held,q[fam.na:],s))
        return row,pr,([seam_check(gd,dd,xx),frequencies(gd,xx)] if fields else [])
    current,polar,extra=measured(y,c,x,True)
    report['before']=dict(bridge=current,disk=polar,seams=extra[0],frequency=extra[1])
    push('restored',dict(bridge=small(current),disk=polar,frequency=extra[1]))
    current_merit=merit(current)
    for i in range(cfg['outer_steps']):
        dirs,tan,log=coupled_directions(fam,x,y,c,fit_t,cfg['fit_angles'],cfg)
        trials=[];best=None;bestmer=current_merit
        for label,dx,dy in dirs:
            bound=max(1.,np.max(abs(dy[:fam.na]))/cfg['max_p_step'],
                      np.max(abs(dy[fam.na:]))/cfg['max_boundary_step'])
            dx=dx/bound;dy=dy/bound
            for scale in cfg['trial_scales']:
                xx=x+scale*dx;q=y+scale*dy
                if np.max(abs(q[:fam.na]))>cfg['p_total_limit'] or np.max(abs(q[fam.na:]))>cfg['trace_total_limit']:
                    trials.append(dict(kind=label,h=scale,skip='physical parameter trust'));continue
                ds=scale*(tan@dy[fam.na:])
                if np.linalg.norm(dy[fam.na:])*scale>1e-14:
                    s,cor=fam.polar.correct(q[fam.na:],c+ds,cfg['disk_floor'],cfg['disk_correctors'])
                else:s,cor=c.copy(),0
                rr,pr,_=measured(q,s,xx);value=merit(rr)
                item=dict(kind=label,h=scale,raw_step_divisor=bound,p_change=q[:fam.na]-y[:fam.na],
                   boundary_change=q[fam.na:]-y[fam.na:],new_disk_correctors=cor,disk=pr,
                   bridge=small(rr),merit=value)
                trials.append(item)
                legal=(pr['minimum']>=cfg['disk_floor'] and pr['peak']<=cfg['disk_ma_gate']
                    and rr['peak']<=1.07*current['peak'] and rr['kappa']<=1.08*current['kappa'])
                if legal and value<bestmer-1e-7:
                    bestmer=value;best=(xx,q,s,rr,pr,label,scale)
        rec=dict(index=i,linear=log,trials=trials,accepted=best is not None)
        if best is not None:
            x,y,c,current,polar,label,scale=best
            rec.update(selected=[label,scale],state=save('physical-branch-'+str(i)),merit=bestmer)
            current_merit=bestmer
        report['steps'].append(rec)
        push('step',dict(index=i,selected=rec.get('selected'),bridge=small(current),disk=polar,y=y))
        if best is None:break
    report['final_state']=save('released-physical-final')
    dd=fam.data(y,c)
    ga=(1+np.polynomial.legendre.leggauss(cfg['audit_points'])[0])/2
    at=np.unique(np.r_[bk,spread(bk,ga)])
    av=Compact(dd,at,cfg['audit_angles'],.375)
    final,fields=av.read(x,True)
    report['unseen_audit']=final;report['frequency_after']=frequencies(av,x)
    report['seams']=seam_check(av,dd,x)
    report['area']=area_read(at,av.u,av.p,av.v,av.acc,fields)
    report['profile']=dict(pmin=av.p.min(),pmax=av.p.max(),vmin=av.v.min(),vmax=av.v.max(),
        log_p_controls=y[:fam.na],dirichlet_trace_controls=y[fam.na:])
    r=(1-np.cos(np.linspace(0,np.pi,79)))/2;uu=np.pi*(np.arange(211)+.375)/211
    pa=fam.polar.fields(fam.polar.grid(r,uu),y[fam.na:],c)
    report['independent_disk']=fam.polar.report(pa)
    path=o.out/'released-physical-audit.npz';co=av.shape(x)
    np.savez_compressed(path,t=at,u=av.u,l=co[0],m=co[1],n=co[2],p=av.p,v=av.v,acc=av.acc,
                      disk_r=r,disk_u=uu,disk_shape=pa,left=dd.left,right=dd.right,y=y,x=x)
    report['audit_fields']=dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))
    push('audit',dict(bridge=small(final),disk=report['independent_disk'],area=report['area']))
    del av,co,fields,pa
    report['development'],kd=photo(dd,fam.disk(y,c),x,o.out,cfg)
    path=o.out/'registered-development.npz'
    report['world_state']=dict(file=path.name,bytes=path.stat().st_size,sha256=digest(path))
    report['physical_support']=support_read(path,max(kd,final['kappa']))
    report['status']='completed released physical meridian and polar Dirichlet branches'
    report['scope']='Finite coupled Gauss/MA, seam and independent path development. No certified closed immersion, reach, or common material family.'


def main():
    parser=argparse.ArgumentParser()
    for key in ['config','old-config','hard-config','parent-config','parent-summary','inlet','hard-final',
                'final','held','collar','span-config','span-summary','span-state','span-audit','out']:
        parser.add_argument('--'+key,type=Path,required=True)
    o=parser.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(o.config.read_bytes())
    start=time.perf_counter_ns()
    rep=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),
             original_cauchy_solves_repeated=0,previous_physical_fits_repeated=0,old_positive_disk_solves_repeated=0)
    def record(stage,row):
        rep['science_ns']=time.perf_counter_ns()-start
        dump(o.out/'summary.json',rep)
        print('GLOBAL_RELEASE_STAGE',stage,json.dumps(clean(row),allow_nan=False,separators=(',',':')),flush=True)
    try:
        run(o,cfg,rep,record);record('complete',rep['physical_support'])
        print('GLOBAL_RELEASE_RETURN',json.dumps(clean(rep),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as exc:
        rep.update(status='failed with preceding checkpoints preserved',error=repr(exc));record('error',repr(exc));raise


if __name__=='__main__':
    main()
