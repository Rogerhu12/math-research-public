"""A complete diameter-bounded physical sphere with spatially varying convex weights.

The fixed donors are twelve complete maps of the same material. Nonnegative
cubic B-splines in the meridian and cos(2u) keep the complete map inside their
common ball. The last four radial rows share one control to preserve a regular
Cartesian pole. All six derivatives come from differentiating one position.
"""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r938_continue_the_actual_e36c_sphere_in_regular_native_ball_coordinates as native
from r938_continue_the_actual_e36c_sphere_in_regular_native_ball_coordinates import (
    mother, hard, cap, gn, old, prev, A, DOT, NORM, pole_chart, read_pole, polar_native)

ORDER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
T=gn.TMAX

def arrjson(v):
    if isinstance(v,np.generic):return v.item()
    if isinstance(v,np.ndarray):return v.tolist()
    raise TypeError(type(v).__name__)

def knots(a,b,inside):
    return np.r_[[a]*4,inside,[b]*4]

def tables(x,k):
    b=BSpline(k,np.eye(len(k)-4),3,extrapolate=False)
    return [b(x,nu=i) for i in range(3)]

def smooth3(t,a,b):
    x=np.clip((t-a)/(b-a),0.,1.)
    return np.array([x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2/(b-a),
        60*x*(1-x)*(1-2*x)/(b-a)**2])

def xyz_directions(t,u,size):
    left=smooth3(t,A,A+.065)
    off=-smooth3(t,T-.32,T-.19);off[0]+=1.
    horizontal=np.array([left[0]*off[0],left[1]*off[0]+left[0]*off[1],
        left[2]*off[0]+2*left[1]*off[1]+left[0]*off[2]])
    for ax in range(3):
        j=np.zeros((6,len(t),len(u),3))
        for q,(v,w) in enumerate(ORDER):
            angular=(np.cos(u+w*np.pi/2) if ax==0 else np.sin(u+w*np.pi/2)
                if ax==1 else np.full(len(u),float(w==0)))
            j[q,:,:,ax]=size*(horizontal if ax<2 else left)[v,:,None]*angular
        pt=np.zeros((6,1,1,3))
        if ax==2:pt[0,0,0,2]=size
        yield j,pt


class Family:
    def __init__(self,d,pt,plans,L,cfg):
        self.d=d;self.base=d['j'];self.pole=pt
        t=np.asarray(d['t']);u=np.asarray(d['u'])
        self.t=t;self.u=u
        self.rt=tables(t,knots(A,T,cfg['radial_breaks']))
        y=np.sin(u)**2
        au=tables(np.clip(y,0,1),knots(0.,1.,cfg['angle_breaks']))
        yp=np.sin(2*u)[:,None];ypp=2*np.cos(2*u)[:,None]
        self.au=[au[0],au[1]*yp,au[2]*yp**2+au[1]*ypp]
        self.nr=self.rt[0].shape[1];self.na=self.au[0].shape[1]
        self.patches=(self.nr-4)*self.na+1
        self.nd=12
        self.n=self.nd*self.patches
        self.fields=np.empty((self.nd,*self.base.shape))
        self.poles=np.empty((self.nd,*pt.shape))
        basis=cap.Basis(t,u,31,False)
        def sources():
            for c in plans:
                yield cfg['paid_multiplier']*basis.calc(c),cfg['paid_multiplier']*polar_native(basis,c)
            yield from xyz_directions(t,u,cfg['spatial_amplitude'])
        for k,(v,pv) in enumerate(sources()):
            for m,sign in enumerate((1.,-1.)):
                h=2*k+m
                self.fields[h]=native.advance(self.base,sign*v,L,cfg['donor_eta'])-self.base
                self.poles[h]=native.advance(pt,sign*pv,L,cfg['donor_eta'])-pt
        self._cache={}
    def patch_at(self,i,k):
        key=(i,k)
        if key not in self._cache:
            vals=[]
            for v,w in ORDER:
                r=self.rt[v][i];a=self.au[w][k]
                vals.append(np.r_[np.outer(r[:-4],a).ravel(),r[-4:].sum()*float(w==0)])
            if len(self._cache)>5000:self._cache.clear()
            self._cache[key]=np.array(vals)
        return self._cache[key]
    def six(self,c):
        t=self.rt;u=self.au
        cc=c.reshape(self.patches,self.nd)
        reg=cc[:-1].reshape(self.nr-4,self.na,self.nd)
        w=[]
        for v,a in ORDER:
            wa=np.einsum('ij,jkm->ikm',t[v][:,:-4],reg,optimize=True)
            val=np.einsum('ikm,lk->ilm',wa,u[a],optimize=True)
            if a==0:val+=t[v][:,-4:].sum(axis=1)[:,None,None]*cc[-1]
            w.append(val)
        j=self.base.copy()
        for o,terms in enumerate(native.PRODUCT):
            for h,v,k in terms:
                j[o]+=k*np.einsum('tud,dtuc->tuc',w[h],self.fields[:,v],optimize=True)
        polar=self.pole+np.einsum('d,dqtuc->qtuc',cc[-1],self.poles,optimize=True)
        return j,polar
    def row(self,i,k,cov):
        # cov[o] contracts the o-th physical derivative. Sum the exact
        # product-rule transpose before extending the active material sites.
        b=self.patch_at(i,k);d=self.fields[:,:,i,k,:];out=np.zeros((self.patches,self.nd))
        for o,terms in enumerate(native.PRODUCT):
            if np.any(cov[o]):
                for h,v,fac in terms:out+=fac*b[h,:,None]*(d[:,v]@cov[o])[None,:]
        return out.ravel()
    def cov_metric(self,P,i,k,v):
        w=v[0]*P['T'][i,k]+v[1]*P['e'][i,k];p=self.d['p'][i]
        c=np.zeros((6,3));c[1]=2*v[0]*w;c[2]=2*v[1]*w/p
        return c
    def cov_shape(self,P,i,k,v,eigen):
        j=P['j'];p=self.d['p'][i];e=P['e'][i,k];t=P['T'][i,k];n=P['N'][i,k]
        a=v[0];b=v[1]/p
        qq=a*a*j[3,i,k]+2*a*b*j[4,i,k]+b*b*j[5,i,k]
        q=(qq-n*np.dot(n,qq))/P['area'][i,k]
        c=-eigen*self.cov_metric(P,i,k,v)
        c[1]+=np.cross(q,e);c[2]+=np.cross(t,q)/p
        c[3]=a*a*n;c[4]=2*a*b*n;c[5]=b*b*n
        return c
    def cov_flow(self,P,i,k,r):
        x=P['X'][i,k];n=P['N'][i,k];a=np.array([1.,1.,.23])
        q=a*(x-2*r*n);q=(q-n*(q@n))/P['area'][i,k]
        c=np.zeros((6,3));c[0]=a*n;c[1]=np.cross(q,P['e'][i,k])
        c[2]=np.cross(P['T'][i,k],q)/self.d['p'][i]
        return c

def sector_indices(v,count=9,sectors=3):
    # Return the worst site in each radial/angular rectangle.
    quarters=v.shape[1]//4+1
    for ii in np.array_split(np.arange(v.shape[0]),count):
        for kk in np.array_split(np.arange(quarters),sectors):
            a,b=np.unravel_index(np.argmax(v[np.ix_(ii,kk)]),(len(ii),len(kk)))
            yield int(ii[a]),int(kk[b])

def phase_scores(g):
    E,F,G=np.moveaxis(g,-1,0);rows=len(E);nu=E.shape[1]
    high=np.empty((rows,nu));idx=np.empty((rows,nu),int)
    for i,(e,f,h) in enumerate(zip(E,F,G,strict=True)):
        a=f/h;q=e-f*a
        # g(u)^{-1/2} g(v) g(u)^{-1/2} in a triangular orthogonalization.
        hxx=(e[None,:]-2*a[:,None]*f[None,:]+a[:,None]**2*h[None,:])/q[:,None]
        hxy=(f[None,:]-a[:,None]*h[None,:])/np.sqrt((q*h)[:,None])
        hyy=h[None,:]/h[:,None]
        ratio=(hxx+hyy+np.hypot(hxx-hyy,2*hxy))/2
        idx[i]=np.argmax(ratio,axis=1);high[i]=ratio[np.arange(nu),idx[i]]-1
    return high,idx

def ray(g0,g1):
    h=np.linalg.inv(np.linalg.cholesky(g0))
    eig,v=np.linalg.eigh(h@g1@h.T)
    return float(eig[-1]),h.T@v[:,-1]

def readings(f,c,r,pre,gates=False):
    j,pt=f.six(c);P=prev.jmetric(f.d,j);q=read_pole(pt)
    opt=cap.optimum(P['g']);phase,partners=phase_scores(P['g'])
    flow=DOT(P['N'],(P['X']-r*P['N'])*np.array([1.,1.,.23]))
    polar_sq=q['stretch']**2
    polar_common=(polar_sq.max()-polar_sq.min())/(polar_sq.max()+polar_sq.min())
    k=max(float(P['k'].max()),float(abs(q['pk']).max()),pre['sampled_k'])
    res=dict(common=max(float(opt['error'].max()),float(polar_common),pre['measured_metric']),
        mean_common=float(P['op'].max()),phase=max(float(phase.max()),float(polar_sq.max()/polar_sq.min()-1),
            pre['prefix_phase_upper']),k=k,focal=r*k,flow=min(float(flow.min()),pre['fmin'],.23*(float(q['pole'][2])-r)),
        D_sample_lower=max(float(2*NORM(j[0]).max()),2*float(NORM(q['pole'])),pre['D_lower']),
        min_area=float(P['area'].min()),worst_common=[float(f.t[np.argmax(opt['error'])])],
        worst_curvature=[float(f.t[np.unravel_index(P['k'].argmax(),P['k'].shape)[0]]),
                         float(f.u[np.unravel_index(P['k'].argmax(),P['k'].shape)[1]])],
        polar=q)
    if not np.isfinite([res[k] for k in ('common','phase','k','flow','D_sample_lower')]).all():
        raise ArithmeticError('Nonfinite physical geometry')
    return res,(P,opt,phase,partners,flow)

def inequalities(f,D,norm,r):
    P,opt,ph,partner,flow=D
    g=old.matrix_entries(P['g'])
    vec=(np.exp(np.stack((-opt['aspect'],opt['aspect']),axis=-1)/2))
    lam,eig=np.linalg.eigh(g*vec[:,None,:,None]*vec[:,None,None,:])
    eig=eig*vec[:,None,:,None]
    hi=lam[...,1];lo=lam[...,0];imax=np.argmax(hi,axis=1);imin=np.argmin(lo,axis=1)
    rows=np.arange(len(hi))
    lo0=lo[rows,imin,None];hi0=hi[rows,imax,None]
    for side,err in enumerate(((hi-lo0)/(hi+lo0),(hi0-lo)/(hi0+lo))):
        for i,k in sector_indices(err):
            a,b=(k,int(imin[i])) if side==0 else (int(imax[i]),k)
            u,v=eig[i,a,:,1],eig[i,b,:,0]
            plus=f.row(i,a,f.cov_metric(P,i,a,u))/hi[i,a]
            minus=f.row(i,b,f.cov_metric(P,i,b,v))/lo[i,b]
            val=float(err[i,k])
            # Aspect fixed at its actual optimum for this tangent model;
            # new steps independently minimize again, including all angles.
            yield 0,val/norm[0],(1-val**2)/(2*norm[0])*(plus-minus),[i,a,b]
    for i,k in sector_indices(ph):
        h=int(partner[i,k]);ratio,v=ray(g[i,k],g[i,h])
        j1=f.row(i,h,f.cov_metric(P,i,h,v));j0=f.row(i,k,f.cov_metric(P,i,k,v))
        yield 1,(ratio-1)/norm[1],(j1-ratio*j0)/norm[1],[i,k,h]
    for i,k in sector_indices(P['k']):
        a=np.argmax(abs(P['eig'][i,k]));ev=float(P['eig'][i,k,a]);v=P['vec'][i,k,:,a]
        yield 2,(r*abs(ev)-1)/norm[2],r*np.sign(ev)*f.row(i,k,f.cov_shape(P,i,k,v,ev))/norm[2],[i,k,int(a)]
    for i,k in sector_indices(-flow,6,2):
        yield 3,.020-float(flow[i,k]),-f.row(i,k,f.cov_flow(P,i,k,r)),[i,k]

def epigraph_models(fs,Ds,norm,r):
    return [entry for f,D in zip(fs,Ds,strict=True) for entry in inequalities(f,D,norm,r)]

def simplex_project(c):
    # Remove numerical feasibility tolerances from the returned LP. Dyadic
    # control rows used as a real mathematical simplex must have sum <= 1.
    from fractions import Fraction
    c=np.maximum(c,0.)
    for row in c:
        s=sum(map(Fraction.from_float,map(float,row)),Fraction())
        if s>1:
            row*=float(np.nextafter(float(1/s),0.))
        while sum(map(Fraction.from_float,map(float,row)),Fraction())>1:
            i=int(np.argmax(row));row[i]=np.nextafter(row[i],0.)
    return c

def proposal(models,c0,delta,l1):
    patches,nd=c0.shape;n=c0.size;c=c0.ravel()
    rows=[];rhs=[];kind=[]
    for typ,base,jac,site in models:
        prefix=sparse.csr_matrix(jac.reshape(1,-1))
        tail=np.zeros(4)
        if typ<3:tail[typ]=-1
        rows.append(sparse.hstack((prefix,sparse.csr_matrix((1,n)),sparse.csr_matrix(tail[None,:]))))
        rhs.append(float(jac@c-base));kind.append(typ)
    S=sparse.kron(sparse.eye(patches),np.ones((1,nd)),format='csr');eye=sparse.eye(n,format='csr')
    A1=sparse.hstack((S,sparse.csr_matrix((patches,n+4))))
    absplus=sparse.hstack((eye,-eye,sparse.csr_matrix((n,4))))
    absminus=sparse.hstack((-eye,-eye,sparse.csr_matrix((n,4))))
    e=sparse.hstack((sparse.csr_matrix((3,2*n)),sparse.eye(3),-np.ones((3,1))))
    matrix=sparse.vstack([*rows,A1,absplus,absminus,e],format='csr')
    bounds=np.column_stack((np.r_[np.maximum(0.,c-delta),np.zeros(n+4)],
                  np.r_[np.minimum(1.,c+delta),np.full(n,delta+1e-9),np.full(4,np.inf)]))
    obj=np.r_[np.zeros(n),np.full(n,l1/patches),np.full(3,.25/3),1.]
    rr=linprog(obj,A_ub=matrix,b_ub=np.r_[rhs,np.ones(patches),c,-c,np.zeros(3)],
        bounds=bounds,method='highs',options=dict(time_limit=180.))
    report=dict(success=bool(rr.success),status=int(rr.status),message=rr.message,
                variables=n,physical_rows=len(models),rows_per_type=np.bincount(kind,minlength=4).tolist())
    if rr.x is None:return c0.copy(),report
    raw=rr.x[:n].reshape(c0.shape);new=simplex_project(raw)
    report.update(objective=float(rr.fun),linear_maxima=rr.x[-4:].tolist(),
                  raw_feasibility_correction=float(abs(new-raw).max()),coeff_step=float(abs(new-c0).max()),
                  absolute_mass=float(np.sum(abs(new-c0))/patches))
    return new,report

def win(z):return np.array([z['common'],z['phase'],max(0.,z['focal']-1.)])
def loss(z,norm):
    q=np.max([win(v) for v in z],axis=0)/norm
    return float(q.max()+.25*q.mean())

def fine_stations(d):
    t=d['t'];key=[.3133,.32085,.332,.461,.5095,.557,.62567,.687,.96222,.97824,1.44,1.65,1.78]
    allidx=list(np.linspace(0,len(t)-1,26,dtype=int))
    for x in key:
        i=int(abs(t-x).argmin());allidx.extend(range(max(0,i-1),min(len(t),i+2)))
    return hard.clipped(d,np.unique(allidx))

def independent(base,ctrl,rad,oldr,old4,bank,eta,t,c,plans,L,opt):
    def get(tt):
        n=opt[0];u=2*np.pi*np.arange(n)/n
        j=native.replay(base,ctrl,rad,oldr,old4,bank,eta,tt,n,L)
        f=Family(dict(t=tt,u=u,j=j),np.zeros((6,1,1,3)),plans,L,opt[2])
        return f.six(c)[0]
    h=opt[1];nu=opt[0];du=2*np.pi/nu
    j=get(t);samples=[get(t+a*h)[0] for a in (-2,-1,1,2)]
    def d1(b,step):return (b[0]-8*b[1]+8*b[2]-b[3])/(12*step)
    def d2(b,z,step):return (-b[0]+16*b[1]-30*z+16*b[2]-b[3])/(12*step**2)
    def angles(x):return [np.roll(x,-i,axis=1) for i in (-2,-1,1,2)]
    dx=d1(samples,h);x=j[0]
    actual=[dx,d1(angles(x),du),d2(samples,x,h),d1(angles(dx),du),d2(angles(x),x,du)]
    return dict(n=nu,h=h,t=t.tolist(),max_five=[float(NORM(a-b).max()) for a,b in zip(actual,j[1:],strict=True)])

def run(a,cfg,out,doc,save):
    pre,src,early=prev.read_inputs(a,cfg)
    paid=cfg['paid'];ready=cfg['returned']
    prior=json.loads(old.checked(a.returned,ready['summary']).read_bytes())
    if (prior['status']!='complete' or prior['accepted']!=0 or prior['source']!=cfg['native']['state']
        or prior['state']!=ready['state'] or [v['file'] for v in prior['held']]!=ready['maps']
        or prior['steps'][0]['checkpoints']['physical-plans']!=ready['plans']):
        raise ValueError('Different 21-trial Schur source')
    with np.load(old.checked(a.paid,ready['plans']),allow_pickle=False) as h:
        plans=h['native_coefficients'].copy()
        if (str(h['parent'])!=ready['state']['sha256'] or list(h['names'])!=['damped-LS','peak-14','peak-48']
            or plans.shape!=(3,1824)):raise ValueError('Different three physical directions')
    with np.load(old.checked(a.returned,ready['state']),allow_pickle=False) as h:
        steps=h['increments'].copy();etas=h['etas'].copy();oldfour=h['old_four'].copy()
        oldr=float(h['original_radius']);r=float(h['radius']);L=float(h['L']);knots0=h['radial_knots'].copy()
        if (steps.shape!=(9,1824) or oldfour.shape!=(4,1824) or str(h['parent'])!=cfg['native']['state']['sha256']
            or r!=.306 or L!=float(np.nextafter(5*r,0.))):raise ValueError('Changed 4+9 sphere')
    with np.load(old.checked(a.hard,cfg['hard']['state']),allow_pickle=False) as h:
        radial=h['coefficients'].copy()
        if float(h['radius'])!=oldr:raise ValueError('Changed mother shell')
    with np.load(old.checked(a.cuts,cfg['cuts']['state']),allow_pickle=False) as h:controls=h['coefficients'].copy()
    pview=old.physical(pre,pre['j'],protected=True)
    flow=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
    pre['fmin']=float(native.test_flow(pview['X'],pview['N'],r,flow).min())
    pre['sigma_min']=float(DOT(pview['X'],pview['N']).min())
    # The path family on the unchanged shoulder obeys the already proved
    # comparison with its common reference and the implied ordered bound.
    eps=7.712e-7;pre['prefix_phase_upper']=2*eps/(1-eps)
    pre['D_lower']=2*float(NORM(pre['j'][0]).max())
    parent=cap.Canonical(src[-1],pre,early['held'][-1]['pole_cartesian_stretches'],early['held'][-1]['pole_shape'])
    data=[hard.read_map(a.returned,m) for m in ready['maps']]
    work=[hard.clipped(data[0],hard.prime_indices(data[0])),hard.clipped(data[1],hard.prime_indices(data[1])),
        fine_stations(data[2])]
    o=cfg['blend']
    fs=[Family(d,pole_chart(d),plans,L,o) for d in work]
    if not np.array_equal(cap.Basis(fs[0].t,fs[0].u,31,False).knots,knots0):
        raise ValueError('Changed physical donor basis')
    f=fs[0];c=np.zeros((f.patches,f.nd))
    fresh=native.cap_room(oldr,r,[*etas,o['donor_eta']])
    baseline_room=native.cap_room(oldr,r,etas)
    if baseline_room!=prior['global_room']:raise ValueError('Different continuous base radius')
    doc.update(source=ready['state'],paid_plans=ready['plans'],certified_donor_room=fresh,
        initial_certified_room=baseline_room,controls=int(c.size),working=[[len(w['t']),len(w['u'])] for w in work],
        six_donor_families=['issued_LS','issued_peak14','issued_peak48','cos(u) x','sin(u) y','vertical z'],
        two_signs_per_family=True,lower_and_upper_reflection=True,angular_weight_coordinate='sin(u)^2',
        polar_constant_rows=4,old_fits=0,new_normal_kernels=0,old_cauchy_evolutions=0)
    def state():
        coeff=simplex_project(c)
        if not np.array_equal(c,coeff):raise ValueError('Invalid exact dyadic nodal simplex')
        doc['state']=old.save_npz(out/'whole-convex-position-controls.npz',coefficients=c,
            source=ready['state']['sha256'],physical_plans=ready['plans']['sha256'],
            radius=r,L=L,radial_breaks=np.asarray(o['radial_breaks']),angle_breaks=np.asarray(o['angle_breaks']),
            multiplier=o['paid_multiplier'],spatial_amplitude=o['spatial_amplitude'],donor_eta=o['donor_eta'])
        save()
    state()
    def measure(v):
        return list(zip(*[readings(f,v,r,pre) for f in fs],strict=True))
    z,ds=measure(c);norm=np.maximum(np.max([win(zz) for zz in z],axis=0),[.01,.02,.02])
    doc['normalizers']=norm;doc['initial_work']=z;save()
    additional=[];failed=0
    for it in range(o['max_updates']):
        base_score=loss(z,norm)
        active=epigraph_models(fs,ds,norm,r)+additional
        p,lp=proposal(active,c,o['weight_trust']*(.68**failed),o['l1'])
        row=dict(index=it,lp=lp,before=base_score,source=doc['state'],trials=[])
        doc['steps'].append(row);save()
        if not lp['success']:break
        direction=p-c
        row['proposed']=old.save_npz(out/f'convex-proposal-{it}.npz',proposed=p,parent=doc['state']['sha256'])
        save();best=None;seek=None
        for t in o['fractions']:
            v=simplex_project(c+t*direction)
            try:
                zz,dd=measure(v);sc=loss(zz,norm);lowflow=min(j['flow'] for j in zz)
                record=dict(f=t,score=sc,working=zz,minimum_weight=float(v.min()),maximum_sum=float(v.sum(axis=1).max()))
                if seek is None or (t>=.20 and sc<seek[0]):seek=(sc,v,dd)
                if (lowflow>0 and sc<base_score-1e-8 and (best is None or sc<best[0])):
                    best=(sc,v,zz,dd,t)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                record=dict(f=t,error=repr(exc))
            row['trials'].append(record);save()
        if best is None:
            failed+=1;row['accepted']=0.;save()
            if seek is None or failed>=o['max_rejected']:break
            _,ref,dd=seek
            # Actual new sites, including those that changed angular or radial
            # peak. Recenter each local model on its own finite map.
            added=epigraph_models(fs,dd,norm,r)
            additional.extend((k,val+float(jac@(c-ref).ravel()),jac,tag) for k,val,jac,tag in added)
            continue
        sc,c,z,ds,t=best;row.update(accepted=t,after=sc);failed=0;additional=[]
        doc['accepted']+=1;state()
    del fs
    for k,d in enumerate(data):
        view=Family(d,pole_chart(d),plans,L,o)
        val,diagn=readings(view,c,r,pre);j,pt=view.six(c)
        deep,_=native.evaluate(d,pre,j,pt,r,flow,True)
        pol=read_pole(pt);opt=diagn[1]
        val.update(old_mean_metric_diagnostic=deep,source=ready['maps'][k],
            continuous_diameter_upper=(fresh if doc['accepted'] else baseline_room)['D_upper'],
            native_motion=gn.motion(d,j),
            file=old.save_npz(out/f'convex-full-wide-position-{k}.npz',t=d['t'],u=d['u'],p=d['p'][None],
            pole=pol['pole'],pole_shape=pol['pk'],pole_cartesian_stretches=pol['stretch'],
            clock_squared=opt['a'],radius_squared=opt['b']*d['p']**2,
            X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5]))
        doc['held'].append(val);save();del view,diagn,j
    # Position derivatives are sampled inside actual radial spans and at old C2
    # joins; the observed orders at joins are reported as numerical reads.
    tt=np.array([A+.004,.32,.386,.509508,.58,.62567104,.685,.9622193312,1.18,1.4732,T-.05])
    for angular,h in o['independent']:
        doc['position_checks'].append(independent(parent,controls,radial,oldr,oldfour,steps,etas,tt,c,plans,L,
            (angular,h,o)));save()
    doc.update(status='complete',final_room=fresh if doc['accepted'] else baseline_room);save()

def main():
    pa=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','paid','returned','out'):pa.add_argument('--'+key,type=Path,required=True)
    a=pa.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',accepted=0,steps=[],held=[],position_checks=[],
        continuous_metric_or_reach_certified=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic
        p=out/'summary.json';tmp=p.with_suffix('.tmp')
        tmp.write_text(json.dumps(doc,default=arrjson,allow_nan=False)+'\n');tmp.replace(p)
    save()
    try:run(a,cfg,out,doc,save)
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
