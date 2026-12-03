"""Add one common, fixed analytic F5 displacement to an existing free phase basis."""
from copy import copy
from types import SimpleNamespace
import shutil

import numpy as np
from scipy.linalg import cho_factor,cho_solve

from amplitude_radial_equilibrium_4f20805d import digest
from free_shell_4f20805d import FreeShell,Field
from q151_geometry import INNER
from q151_ritz import L,R,components


def require(ok,message):
    if not ok:
        raise ValueError(message)


def direct_source(old,chart,q,u,side,degree=5.):
    return np.asarray(old._geom.jets(chart,q,u,side=side,alpha=np.deg2rad(degree)))*(old.scale*150/old._geom.height)


def difference(old,chart,q,u,side):
    """Condition F5 by subtracting the *raw* F3.75/F7.5 orbit interpolation."""
    n=old.grid.nt*old.grid.ss
    scale=old.scale*150/old._geom.height
    nodes=np.arange(n)*2*np.pi/n
    values=np.asarray(old._geom.jets(chart,q,nodes,side=side))*scale
    spec=np.fft.fft(components(values,nodes),axis=2)/n
    freq=np.fft.fftfreq(n,1/n)
    t=np.asarray(u)
    out=direct_source(old,chart,q,u,side)
    for angle,weight in ((3.75,2./3),(7.5,1./3)):
        phase=t-np.deg2rad(angle)
        if len(t)==n and np.max(abs(t-(t[0]+nodes)))<1e-13:
            fourier=np.fft.ifft(spec*np.exp(1j*freq*phase[0])[None,None,:,None],axis=2).real*n
        else:
            fourier=np.einsum('drkc,ku->druc',spec,np.exp(1j*freq[:,None]*phase),optimize=True).real
        out-=weight*components(fourier,t,True)
    return out


class WithFixedF5(FreeShell):
    def whitener(self,gauge=None):
        require(gauge is not None and self.whitening is not None,'Verified bordered natural reference required')
        self.last_whitened_min=self.whitening_min
        return self.whitening

    def sample(self,chart,q,u,side):
        cache=getattr(self,'coarse_sample_cache',None)
        key=(chart,side,digest(q),digest(u)) if cache is not None else None
        if cache is not None and key in cache['safe']:
            path=cache['path']/('-'.join(map(str,key))+'.npz')
            if path.exists():
                with np.load(path,allow_pickle=False) as z:
                    basis=copy(self.basis)
                    basis.H=[z['H'+str(i)] for i in range(3)]
                    basis.B=[z['B'+str(i)] for i in range(3)]
                    basis.extra=list(z['extra'])
                    view=Field()
                    view.grid=SimpleNamespace(y0=z['y0'])
                    view.basis,view.size=basis,self.size
                    return view
        else:
            path=None
        view=self.parent.sample(chart,q,u,side)
        view.basis.extra.append(difference(self.parent,chart,q,u,side)/self.fixed_F5_norm)
        view.size=self.size
        if path is not None:
            arrays={'H'+str(i):v for i,v in enumerate(view.basis.H)}
            arrays.update({'B'+str(i):v for i,v in enumerate(view.basis.B)})
            arrays.update(y0=view.grid.y0,extra=np.stack(view.basis.extra))
            amount=sum(v.nbytes for v in arrays.values())+65536
            if cache['bytes']+amount<cache['budget'] and shutil.disk_usage(cache['path']).free>amount+2*1024**3:
                tmp=path.with_suffix('.tmp')
                with tmp.open('wb') as f:
                    np.savez(f,**arrays)
                tmp.replace(path)
                cache['bytes']+=path.stat().st_size
        return view


def build(old):
    new=copy(old)
    new.__class__=WithFixedF5
    new.parent=old
    g=old.grid
    delta=np.empty_like(g.y0)
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ids=np.flatnonzero((g.side==side)&((g.dq<0)==(chart=='shoulder')))
            for start in range(0,len(ids),16):
                ix=ids[start:start+16]
                delta[:,ix]=difference(old,chart,g.q[ix],g.u,side)
    norm=float(np.sqrt(np.einsum('iruc,iruc,ru->',delta,delta,old.weights/old.area,optimize=True)))
    require(np.isfinite(norm) and norm>1e-11,'F5 difference unresolved on original native nodes')
    new.fixed_F5_norm=norm
    new.basis=copy(old.basis)
    new.basis.extra=[*old.basis.extra,delta/norm]
    new.enrichment=[*old.enrichment,'fixed_material_F5']
    new.size=old.size+1
    new.s=copy(old.s)
    new.s.basis,new.s.size=new.basis,new.size+2
    new.s.xrest=np.zeros(new.s.size)
    new.s._last=new._reference=None
    new.gauge=new.pose_rows(new.registration_weights,g.yr[0])
    er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros(g.nt)))
    rows=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(g.y0[0])
        f[new.rings]=er*(2*trig(2*g.u)/(g.nt*len(new.rings)))[:,None]
        rows.append(new.position_adjoint(f))
    new.observables=np.asarray(rows)
    require(max(np.max(abs(new.gauge[:,:-1]-old.gauge)),np.max(abs(new.observables[:,:-1]-old.observables)))<=1e-9,
            'Old control or gauge rows changed')
    return new


def probe_sets(old):
    for chart,extent in (('shoulder',L),('cap',R)):
        for side in (1,-1):
            ids=np.flatnonzero((old.grid.side==side)&((old.grid.dq<0)==(chart=='shoulder')))
            q=old.grid.q[ids[np.linspace(0,len(ids)-1,13,dtype=int)]]
            for shift in (0.,np.pi/256):
                yield chart,side,q,np.arange(256)*2*np.pi/256+shift,('aligned' if shift==0 else 'half_step')
            yield chart,side,extent*np.array([.0013,.03173,.1421,.711,.9103]),np.array([.00171,.1631,1.8011,4.317]),'off_grid'
            if chart=='cap':
                d=INNER/3
                r=INNER/16
                qr=np.r_[.31*r,.73*r,d+np.array([-.84,-.42,0.,.37,.77])*r]
                ur=np.unique(np.mod(np.arange(4)[:,None]*np.pi/2+np.array([-.16,-.095,-.041,0.,.053,.109,.167]),2*np.pi))
                yield chart,side,qr,ur,'fixed_polar_markers'


def audit(new,x):
    old=new.parent
    original=np.r_[x,0.]
    true=np.r_[old.phase_seed(5.),new.fixed_F5_norm]
    results=[]
    def compare(a,b):
        return (np.max(abs(a-b),axis=(1,2,3))/np.maximum(1.,np.max(abs(b),axis=(1,2,3)))).tolist()
    for chart,side,q,u,tag in probe_sets(old):
        before=old.sample(chart,q,u,side)
        after=new.sample(chart,q,u,side)
        actual=direct_source(old,chart,q,u,side)
        result=dict(chart=chart,side=side,sample=tag,true_F5_by_jet=compare(after.jets(true),actual),
            old_parent_by_jet=compare(after.jets(original),before.jets(x)),
            old_interpolated_seed_by_jet=compare(before.jets(old.phase_seed(5.)),actual))
        results.append(result)
    off,A=new.projected_equator(np.deg2rad(5))
    C,S=off+A@true
    require(max(max(t['true_F5_by_jet']+t['old_parent_by_jet']) for t in results)<1e-7 and
            max(abs(S),max(abs(new.gauge@true)),max(abs(new.gauge@original)))<1e-8 and C>0,
            'Fixed F5 lost actual material six-jets, original parent or feasible phase section')
    return original,true,dict(native_original_x_sha256=digest(x),embedded_x_sha256=digest(original),
        numeric_true_F5_seed_sha256=digest(true),new_coordinate_norm=new.fixed_F5_norm,
        true_C_mm=float(C),true_S_mm=float(S),true_gauge_inf=float(max(abs(new.gauge@true))),
        native_material_ring_q=new.grid.q[new.rings].tolist(),chart_checks=results)


def natural_column(shell,oldsolver):
    # Wold spans all gauged displacements. This normalizes the genuinely new
    # direction independently of S; the physical phase can then use its same single S row.
    old=shell.parent
    W=oldsolver.W
    H=oldsolver.s.reference_stiffness()
    e=np.zeros(shell.size)
    e[-1]=1
    g=shell.hessian_action(np.zeros(shell.size))(e)
    v=np.r_[-np.linalg.pinv(old.gauge)@shell.gauge[:,-1],1.]
    border=np.empty((shell.size,shell.size))
    border[:-1,:-1]=H
    border[:-1,-1]=border[-1,:-1]=g[:-1]
    border[-1,-1]=g[-1]
    A=W.T@H@W
    b=W.T@(border@v)[:-1]
    coeff=cho_solve(cho_factor((A+A.T)/2,lower=True),b)
    v[:-1]-=W@coeff
    actual=shell.hessian_action(np.zeros(shell.size))(v)
    schur=float(v@actual)
    schur_assembled=float(v@(border@v))
    residual=float(np.linalg.norm(W.T@actual[:-1]))
    amin=float(np.linalg.eigvalsh(A)[0])
    error=abs(schur-schur_assembled)+(residual**2/amin if amin>0 else np.inf)
    tol=128*np.finfo(float).eps*max(1.,np.linalg.norm(v)*np.linalg.norm(actual))
    record=dict(native_relaxed_stiffness=schur,bordered_matrix_value=schur_assembled,
        bordered_direct_gap=abs(schur-schur_assembled),old_stationarity_inf=float(max(abs(W.T@actual[:-1]))),
        prior_metric_min_eigen=amin,old_projected_l2=residual,roundoff_scale=float(tol),gauge_inf=float(max(abs(shell.gauge@v))),
        actual_direction_sha256=digest(v),single_HVP_border=True,
        identified=bool(np.isfinite(schur) and schur>32*max(error,tol) and max(abs(shell.gauge@v))<1e-8))
    shell._reference=border
    if record['identified']:
        lift=np.zeros((shell.size,W.shape[1]+1))
        lift[:-1,:-1]=W
        lift[:,-1]=v/np.sqrt(schur)
        gram=lift.T@border@lift
        metric_error=float(max(np.max(abs(gram[:-1,:-1]-A)),np.max(abs(gram[:-1,-1])),abs(gram[-1,-1]-1.)))
        record['maximum_entry_whitening_error']=metric_error
        record['identified']=bool(metric_error<1e-5)
        shell.whitening=lift
        shell.whitening_min=min(oldsolver.whitened_natural_min,max(0.,1-metric_error*len(gram)))
    return v,record


def marker_coefficients(shell,x):
    old=shell.parent
    a=float(x[-1]/shell.fixed_F5_norm)
    p=x[:-1]-a*old.phase_seed(5.)
    C=np.zeros((len(old.enrichment),len(old.enrichment)))
    for i,k in enumerate(old.enrichment):
        c=old.enrichment_coeff[k]
        C[i,:len(c)]=c
    w=np.linalg.solve(C.T,p[old.basis.size:])
    return dict(x_sha256=digest(x),true_F5_weight=a,raw_orbit_weight_L1=float(sum(abs(v) for v,label in
        zip(w,old.enrichment) if label.startswith('phase_'))),raw_carrier_weights_sha256=digest(w),
        triangular_conversion_residual=float(max(abs(C.T@w-p[old.basis.size:]))),
        scope='Exposure of the saved field to the original FFT-rotated material marker. The true F5 minus natural direction has zero fixed-marker displacement.')
