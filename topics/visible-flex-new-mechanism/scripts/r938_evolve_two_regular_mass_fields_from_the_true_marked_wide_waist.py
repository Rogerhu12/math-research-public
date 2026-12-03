"""Generate a whole-circle comparator on the real original negative meridian.

Coordinates are exact normalized turning mass in the continuum problem. RK4
and numerical Fourier projection only design a finite C/Y function. Retain
its quintic time jets, measure every angular residual mode through 3K, and
compare to the exact Cauchy development with explicit initial projection errors.
"""
import argparse
import json
import math
import time
import traceback
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import next_fast_len
from scipy.linalg import expm

import r938_measure_a_turning_mass_comparison_on_the_frozen_physical_wide_waist as old


class Waist:
    def __init__(self, order):
        self.k=1/.31
        self.b=.21
        self.eps=.15
        self.edge=(1-self.b)*np.pi/(2*(self.k-self.b))
        self.z,self.w=leggauss(order)
        self.mass=self.w@np.exp(-1/(1-self.z*self.z))

    def geometry(self,u):
        u=np.asarray(u)
        z=(u-self.edge)/self.eps
        kap=np.where(z<=-1,self.k,self.b)
        theta=self.b*u+(self.k-self.b)*np.minimum(u,self.edge)
        inside=np.abs(z)<1
        if np.any(inside):
            half=(1+z[inside])/2
            zz=-1+half[:,None]*(1+self.z)
            ww=np.exp(-1/(1-zz*zz))*self.w[None,:]
            cdf=half*ww.sum(axis=1)/self.mass
            excess=half*np.sum(ww*(u[inside,None]-self.edge-self.eps*zz),axis=1)/self.mass
            kap[inside]=self.k-(self.k-self.b)*cdf
            theta[inside]=self.k*u[inside]-(self.k-self.b)*excess
        return kap,theta

    def density(self,x):
        target=np.abs((np.asarray(x)+np.pi/2)%np.pi-np.pi/2)
        lo=np.zeros_like(target);hi=np.full_like(target,np.pi/2)
        u=np.minimum(np.maximum(target/self.k,(target-(self.k-self.b)*self.edge)/self.b),hi)
        for _ in range(55):
            k,theta=self.geometry(u)
            err=theta-target
            live=np.abs(err)>4e-15
            if not np.any(live):break
            lo=np.where(live&(err<0),u,lo)
            hi=np.where(live&(err>0),u,hi)
            prop=u-err/k
            u=np.where(live,np.where((prop>lo)&(prop<hi),prop,(lo+hi)/2),u)
        k,theta=self.geometry(u)
        if np.max(np.abs(theta-target))>2e-13:raise ArithmeticError('Physical initial turning angle failed inversion')
        return 1/k


class Mass:
    def __init__(self,k,profile):
        self.k=k
        self.n=next_fast_len(8*(k+1))
        self.profile=profile
        self.wave=2*np.arange(k+1)
        self.fullwave=2*np.arange(self.n//2+1)
        self.pinv=np.zeros(self.n//2+1,complex)
        self.pinv[1:2*k+1]=1/(1j*self.fullwave[1:2*k+1])
        self.cache={}

    def metric(self,t):
        key=float(t)
        if key not in self.cache:
            self.cache[key]=(*self.profile.at(key),old.third(self.profile,key))
        return self.cache[key]

    def values(self,coef):
        return np.fft.irfft(coef,n=self.n,axis=-1,norm='forward')

    def coefficients(self,values):
        return np.fft.rfft(values,axis=-1,norm='forward')

    def project(self,values):
        z=self.coefficients(values)[:,:self.k+1].copy()
        z[0]=z[0].real;z[1]=1j*z[1].imag;z[1,0]=0.
        return z

    def primitive(self,z):
        return self.values(self.pinv*self.coefficients(z))

    def spatial(self,state,t,slope=None):
        # Z and h are untruncated through 2K. The right side of the
        # *continuum* operator has bandwidth 3K on this finite state.
        C,Y=self.values(state)
        Cx,Yx=self.values(1j*self.wave*state)
        J=state[0,0].real
        p,v,pp,ppp=self.metric(t)
        B=v*pp;H=v/p**3
        Z=B*C*C-H*Y*Y;h=-self.primitive(Z)
        alpha=J/p**2;beta=J*p*pp
        R=np.stack((Z*C-h*Cx-alpha*Yx,Z*Y-h*Yx-beta*Cx))
        if slope is None:return R,h
        Ct,Yt=self.values(slope);Ctx,Ytx=self.values(1j*self.wave*slope)
        Jt=slope[0,0].real
        Zt=(pp*pp+v*ppp)*C*C+2*B*C*Ct-(pp/p**3-3*v*v/p**4)*Y*Y-2*H*Y*Yt
        ht=-self.primitive(Zt)
        at=Jt/p**2-2*J*v/p**3;bt=Jt*p*pp+J*(v*pp+p*ppp)
        Rt=np.stack((Zt*C+Z*Ct-ht*Cx-h*Ctx-at*Yx-alpha*Ytx,
                     Zt*Y+Z*Yt-ht*Yx-h*Ytx-bt*Cx-beta*Ctx))
        return Rt,h

    def rhs(self,t,state):
        raw,h=self.spatial(state,t)
        p,_,pp,_=self.metric(t)
        speed=float(np.max(abs(h))+abs(state[0,0].real)*math.sqrt(max(0.,pp/p)))
        if not np.all(np.isfinite(raw)) or speed>500:raise ArithmeticError('Nonfinite or large normalized mass transport speed')
        return self.project(raw),speed

    def step(self,t,state,target,dtmax,cfl):
        count=0;rejected=0;maxspeed=0.
        while t<target:
            k1,s1=self.rhs(t,state)
            dt=min(target-t,dtmax,cfl/(self.wave[-1]*max(s1,1e-12)))
            for _ in range(20):
                k2,s2=self.rhs(t+dt/2,state+dt*k1/2)
                k3,s3=self.rhs(t+dt/2,state+dt*k2/2)
                k4,s4=self.rhs(t+dt,state+dt*k3)
                high=max(s1,s2,s3,s4)
                if self.wave[-1]*dt*high<=cfl*(1+2e-12):break
                dt=min(dt*.8,.85*cfl/(self.wave[-1]*high));rejected+=1
            else:raise ArithmeticError('Stage speed did not pass the step bound')
            if dt<=0 or t+dt==t:raise ArithmeticError('Physical clock failed to advance')
            state=state+(dt/6)*(k1+2*k2+2*k3+k4)
            t=target if dt>=target-t else t+dt
            count+=1;maxspeed=max(maxspeed,high)
        return state,count,rejected,maxspeed

    def timejet(self,t,state):
        d,_=self.rhs(t,state)
        dd=self.project(self.spatial(state,t,d)[0])
        return np.stack((state,d,dd))


def polynomial(left,right,dt):
    c=np.empty((6,*left.shape[1:]),complex)
    c[:3]=[left[0],dt*left[1],.5*dt**2*left[2]]
    v=right[0]-c[0]-c[1]-c[2]
    d=dt*right[1]-c[1]-2*c[2]
    b=dt**2*right[2]-2*c[2]
    c[3]=10*v-4*d+.5*b;c[4]=-15*v+7*d-b;c[5]=6*v-3*d+.5*b
    return c


def evaluate(c,z,dt):
    val=c[-1].copy();der=np.zeros_like(val)
    for coeff in c[-2::-1]:
        der=der*z+val
        val=val*z+coeff
    return val,der/dt


def measure(model,t,field,der):
    C,Y=model.values(field)
    Cx,Yx=model.values(1j*model.wave*field)
    p,v,pp,ppp=model.metric(t)
    J=float(field[0,0].real)
    raw,_=model.spatial(field,t)
    # Subtract Fourier *coefficients* before inverse transform; keep every
    # residual mode through 3K, including the entire discarded Galerkin tail.
    ecoef=-model.coefficients(raw)
    ecoef[:,:model.k+1]+=der
    if np.max(abs(ecoef[:,3*model.k+1:]),initial=0)>1e-8*(1+abs(raw).max()):
        raise ArithmeticError('Residual exceeded its cubic bandwidth')
    ecoef[:,3*model.k+1:]=0.
    EC,EY=model.values(ecoef)
    if t==0:
        if np.any(field[1]) or np.any(der[1]):raise ValueError('Incorrect initial odd time jets')
        inv=0.;D=0.;q=0.
    else:
        if pp<=0:raise ArithmeticError('Nonpositive interior p second derivative')
        q=math.sqrt(pp/p);inv=1/(p*p*q);D=1.5*v/p+.5*ppp/pp
    r=C+inv*Y;s=C-inv*Y
    rx=Cx+inv*Yx;sx=Cx-inv*Yx
    er=EC+inv*EY;es=EC-inv*EY
    rsm=r*s;ab=np.maximum(abs(r),abs(s))
    info=dict(t=float(t),B=v*pp,D=D,q_over_mass=q*J,abs_v=0.,mean_abs_g=0.,
        mean_E=float(np.mean(abs(er)+abs(es))),sup_E=float(max(abs(er).max(),abs(es).max())),
        EC_sup=float(abs(EC).max()),EY_sup=float(abs(EY).max()),drift=abs(float(ecoef[0,0].real))/J,
        mean_abs_r_plus_s=float(np.mean(abs(r)+abs(s))),reference_sum_min=2*float(C.min()),
        M=float(ab.max()),TV_mean=float(np.mean(abs(rx)+abs(sx))),grad_sup=float(np.maximum(abs(rx),abs(sx)).max()),
        rs_max=float(rsm.max()),rs_min=float(rsm.min()),rs_mean=float(rsm.mean()),smallest_square=float(np.minimum(r*r,s*s).min()),
        J=J,minimum_C=float(C.min()),maximum_C=float(C.max()),highest_eighth_field=float(abs(field[:,-max(1,model.k//8):]).sum()),
        angular_Er_l1_upper=float(np.max([abs(z[0])+2*np.sum(abs(z[1:])) for z in (ecoef[0]+inv*ecoef[1],ecoef[0]-inv*ecoef[1])])),
        max_m=float(abs(Y/(p*p*C)).max()) if C.min()>0 else 0.)
    if J<=0 or not np.all(np.isfinite(list(info.values()))):raise ArithmeticError('Mass reference lost a finite positive mean')
    return info


def compare(y,rows,dt):
    # Reuse the earlier signed row/column logarithmic norms. There is no
    # extra mean-w velocity in this coordinate; only log J has mean E_C/J.
    limit=.498*min(r['reference_sum_min'] for r in rows)
    if y[1]>=limit:return None,dict(cause='previous error consumes positivity',limit=limit)
    cap=min(limit,max(1e-8,1.25*y[1]));logcap=max(.002,1.2*y[2])
    for _ in range(50):
        mats=[]
        for r in rows:
            a=old.comparison_matrix(r,cap,logcap)
            a[2,3]=r['drift']
            mats.append(a)
        a=np.maximum.reduce(mats)
        for i in range(3):a[i,i]=max(a[i,i],0.)
        z=expm(dt*a)@np.r_[y,1.]
        if not np.isfinite(z).all():return None,dict(cause='exponential overflow')
        if z[1]<=cap and z[2]<=logcap:return z[:3],None
        if z[1]>limit and cap==limit:return None,dict(cause='positive density comparison margin spent',limit=limit,projected=z[:3].tolist())
        cap=min(limit,max(1.6*cap,1.1*z[1]));logcap=max(logcap,1.1*z[2])
        if logcap>2:return None,dict(cause='logmass bootstrap too wide')
    return None,dict(cause='bootstrap did not settle')


def original_parent(folder,cfg):
    p=cfg['parents'][0];meta=p['files'][0]
    if old.identity(folder/'summary.json')!=dict(name='summary.json',bytes=p['summary_bytes'],sha256=p['summary_sha256']):
        raise ValueError('Wrong physical-definition receipt')
    receipt=json.loads((folder/'summary.json').read_bytes())
    if receipt['levels'][1]['candidates']['physical_shape_moment']['definition']!=meta or old.identity(folder/meta['name'])!=meta:
        raise ValueError('Wrong fine registered reference')
    with np.load(folder/meta['name'],allow_pickle=False) as f:
        controls=f['controls'].copy();t=f['t'].copy();waist=f['waist_parameters'].copy()
    if len(t)!=75 or not np.array_equal(waist,[.31,.21,.15,.01]):raise ValueError('Changed diameter, angular waist or meridian')
    return controls,t,waist


def saved_prefix(out,model,opt,knots,jets,meta,controls,waist):
    p=out/f"regular-mass-{opt['harmonic_max']}-quintic.npz"
    np.savez_compressed(p,t=np.array(knots),mode=model.wave,field_time_jet=np.stack(jets),controls=controls,
        waist_parameters=waist,reference_sha256=np.array(meta['sha256']),
        convention=np.array('period pi; forward normalized complex rFFT; field_time_jet[time,derivative_0_to_2,C_or_Y,mode_index]'))
    return old.identity(p)


def read(opt,out,controls,native,waist,meta,rec,save):
    k=opt['harmonic_max']//2;profile=old.base.NegativeMaterial(controls,opt['waist_order'])
    model=Mass(k,profile)
    x=np.arange(model.n)*np.pi/model.n
    exact=Waist(opt['waist_order']).density(x)
    init=model.project(np.stack((exact,np.zeros_like(x))))
    mean_before=float(init[0,0].real);init[0,0]=1.
    # Use a shifted, denser independent physical inverse with fresh quadrature.
    n2=2*model.n;x2=(np.arange(n2)+.37)*np.pi/n2
    exact2=Waist(opt['waist_order']+20).density(x2)
    phase=np.exp(1j*model.wave*x2[0])
    got=np.fft.irfft(init[0]*phase,n=n2,norm='forward')
    err=abs(got-exact2)
    y=np.array([2*np.mean(err),err.max(),0.]);failure=None
    rec['initial']=dict(preconstraint_J=mean_before,actual_shifted_L1_Linf_d=y.tolist(),starting_sites=n2)
    knots=[0.];state=init;jets=[model.timejet(0.,state)]
    if np.any(jets[0][1:,1]):raise ValueError('The true waist requires zero odd first and second derivatives')
    first=measure(model,0.,state,jets[0][1])
    settings=opt['time_parts'];cuts=profile.T*profile.edges
    count=0;rejected=0;raw_rows=[];co_rows=[]
    for i in range(len(native)-1):
        a,b=native[i:i+2]
        split=np.unique(np.r_[np.linspace(a,b,settings+1),cuts[(cuts>a)&(cuts<b)]])
        local=[];maxspeed=0.
        for tl,tr in zip(split[:-1],split[1:],strict=True):
            state,num,rej,sp=model.step(float(tl),state,float(tr),opt['step_max'],opt['cfl'])
            count+=num;rejected+=rej;maxspeed=max(maxspeed,sp)
            right=model.timejet(float(tr),state);dt=tr-tl
            poly=polynomial(jets[-1],right,dt)
            midrows=[]
            for z in (.125,.25,.375,.5,.625,.75,.875):
                f,d=evaluate(poly,z,dt)
                midrows.append(measure(model,float(tl+dt*z),f,d))
            last=measure(model,float(tr),right[0],right[1])
            allrows=[first,*midrows,last];local.extend(allrows)
            raw_rows.extend(allrows if not raw_rows else allrows[1:])
            if failure is None:
                for l,r in zip(allrows[:-1],allrows[1:],strict=True):
                    new,bad=compare(y,[l,r],r['t']-l['t'])
                    if bad is not None:
                        failure=dict(t0=l['t'],t1=r['t'],detail=bad);break
                    y=new;co_rows.append([r['t'],*y.tolist(),r['minimum_C']])
            first=last;knots.append(float(tr));jets.append(right)
        rec['rings'].append(dict(index=i+1,t=float(b),maximum_Esup=max(r['sup_E'] for r in local),
            maximum_Emean=max(r['mean_E'] for r in local),minimum_C=min(r['minimum_C'] for r in local),
            maximum_gradient=max(r['grad_sup'] for r in local),maximum_true_initial_projected_tail=max(r['highest_eighth_field'] for r in local),
            maximum_angular_fourier_residual=max(r['angular_Er_l1_upper'] for r in local),maximum_transport_speed=maxspeed,
            comparison_active=failure is None,U_V_logmass=y.tolist(),steps_total=count,rejected_total=rejected))
        rec['first_failure']=failure
        if i+1 in (30,55,68,72,74):
            rec['frozen_definition']=saved_prefix(out,model,opt,knots,jets,meta,controls,waist)
        save()
    c=list(raw_rows[0])
    p=out/f"regular-mass-{opt['harmonic_max']}-comparison.npz"
    np.savez_compressed(p,columns=np.asarray(c),rows=np.array([[r[a] for a in c] for r in raw_rows]),
              comparison=np.asarray(co_rows).reshape(-1,5),comparison_columns=np.array(['t','U','V','logmass','reference_minimum_C']))
    rec['comparison_archive']=old.identity(p);save()
    return knots,np.stack(jets),model


def main():
    ap=argparse.ArgumentParser()
    for key in ('parents','config','out'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',readings=[],old_PDE=0,old_positions=0,
                       rigorous_inter_node_comparison=False,continuous_closing_or_thickness=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        ctrl,t,waist=original_parent(a.parents/'0',cfg);meta=cfg['parents'][0]['files'][0]
        previous=None
        for opt in cfg['readings']:
            row=dict(settings=opt,rings=[]);doc['readings'].append(row);save()
            knots,jets,model=read(opt,out,ctrl,t,waist,meta,row,save)
            if previous is not None:
                oldkn,oj,omod=previous
                common=[]
                for i in (0,55,68,72,74):
                    ix=int(np.argmin(abs(np.asarray(oldkn)-t[i])));jx=int(np.argmin(abs(np.asarray(knots)-t[i])))
                    if abs(oldkn[ix]-t[i])+abs(knots[jx]-t[i])>1e-12:raise ValueError('Unequal physical times')
                    n=2*model.n
                    co=np.fft.irfft(oj[ix,0],n=n,norm='forward')
                    fi=np.fft.irfft(jets[jx,0],n=n,norm='forward')
                    Jc=oj[ix,0,0,0].real;Jf=jets[jx,0,0,0].real
                    # Registered u=x+P(C/J−1) uses the *same* fixed angle grid.
                    def primitive(c,J,w):
                        z=np.zeros_like(c);z[1:]=c[1:]/(1j*w[1:]*J)
                        return np.fft.irfft(z,n=n,norm='forward')
                    du=primitive(oj[ix,0,0],Jc,omod.wave)-primitive(jets[jx,0,0],Jf,model.wave)
                    common.append(dict(index=i,t=float(t[i]),C_Y_sup=np.max(abs(co-fi),axis=1).tolist(),
                                 registered_u_sup=float(abs(du).max()),logmass_difference=float(abs(math.log(Jc/Jf)))))
                doc['same_material_refinement']=common;save()
            previous=(knots,jets,model)
            print('REGULAR_MASS_RESULT',opt,row['initial'],row['rings'][67],row['rings'][-1],row['first_failure'],row['frozen_definition'],flush=True)
        doc['status']='generated two finite mass references and held comparisons on the complete returned meridian';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
