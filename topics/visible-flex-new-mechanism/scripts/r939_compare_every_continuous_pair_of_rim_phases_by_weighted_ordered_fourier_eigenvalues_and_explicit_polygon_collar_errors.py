"""Test continuous rotations of both rims by phase-invariant Fourier weights and measure the available physical collar allowance."""
import hashlib,itertools,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize


def basis(na):
    u=2*np.pi*np.arange(na)/na;v=np.column_stack([np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)])
    z=np.zeros_like(v)
    return np.vstack((np.column_stack((np.ones(na),v,z)),np.column_stack((-np.ones(na),z,v))))

def coefficients(P):
    na=len(P)//2;Q=basis(na);du=np.column_stack((P,np.ones(2*na)));M=np.linalg.lstsq(du,Q,rcond=None)[0];de=np.max(abs(du@M-Q))
    # Either the native traces are trigonometric at this mesh, or they prolong a smaller uniform boundary polygon.
    if de<3e-12:return M[:-1],na,float(de)
    for N in range(4,na):
        if na%N or N<=4:continue
        ix=np.arange(0,na,na//N);j=np.r_[ix,na+ix];pairs=du[j];v=np.linalg.lstsq(pairs,basis(N),rcond=None)[0]
        node=(np.arange(na)*N)//na;f=np.arange(na)*N/na-node
        B0,B1=np.split(basis(N),2);vals=np.vstack([(1-f[:,None])*b[node]+f[:,None]*b[(node+1)%N] for b in (B0,B1)])
        err=np.max(abs(du@v-vals))
        if err<3e-12:return v[:-1],N,float(err)
    raise ValueError(('No matching retained boundary frequency ordering or effective polygon',de))

def collar(d,N,w,k):
    h=2*np.pi/N;disp=np.pi*(k-1)/(k+1);alias=[];variable=[];total=[]
    for a,b in (d[1:3],d[3:5]):
        modes=np.array([1.,2.]);g=np.array([a,b]);M1=np.linalg.norm(modes*g);M2=np.linalg.norm(modes*modes*g)
        pol=[]
        for m in (1,2):
            end=110;ls=np.abs(m+N*np.r_[np.arange(-end,0),np.arange(1,end+1)])
            weight=np.sum(1/((ls.astype(float)**3)*np.tanh(ls*w)))
            # Bound both tails by the integral of the decreasing function starting at end.
            weight+=1/(N*(end*N-m)**2*np.tanh((N-m)*w))
            pol.append(4*np.pi*(N*np.sin(np.pi*m/N)/np.pi)**4*weight)
        eps0=np.sqrt(2*np.pi)*M1*disp;eps1=np.sqrt(2*np.pi)*M1*(k-1)+h*M2*np.sqrt(2*N*disp)
        t=min(w,np.sqrt(3)*eps0/eps1) if eps1>0 else w
        var=np.sqrt(eps0**2/t+t*eps1**2/3) if t>0 else 0.
        aa=np.sqrt(np.max(np.array(pol)*g*g));alias.append(aa);variable.append(var);total.append(aa+var)
    return max(total),alias,variable

def native_rows(z,ids,indices,A):
    wt=np.zeros(5);wt[ids]=np.exp(z);dg=wt[[0,1,1,2,2,3,3,4,4]][indices]
    form=[d[np.ix_(indices,indices)]*dg[:,None]*dg for d in A]
    ev=[np.linalg.eigvalsh(d) for d in form]
    if min(e[0] for e in ev)<-1e-11:raise ArithmeticError('Negative trial form in canonical coefficient space')
    return wt,[np.sqrt(np.maximum(e,0.)) for e in ev]


def strip(P,T,original,arc):
    na=len(P)//2;h=2*np.pi/na;ng=8;node,weight=np.polynomial.legendre.leggauss(ng)
    f=(node+1)/2;weights=(weight*h/2)[None,:];idx=np.arange(na)[:,None]
    ang=(idx+f)*h;zero=np.zeros(ang.shape+(4,))
    trig=np.stack((np.cos(ang),np.sin(ang),np.cos(2*ang),np.sin(2*ang)),axis=-1)
    trig1=np.stack((-np.sin(ang),np.cos(ang),-2*np.sin(2*ang),2*np.cos(2*ang)),axis=-1)
    qr=np.concatenate((np.ones(ang.shape+(1,)),trig,zero),axis=-1);qt=np.concatenate((-np.ones(ang.shape+(1,)),zero,trig),axis=-1)
    dr=np.concatenate((np.zeros(ang.shape+(1,)),trig1,zero),axis=-1);dt=np.concatenate((np.zeros(ang.shape+(1,)),zero,trig1),axis=-1)
    true=np.concatenate((qr,qt));true1=np.concatenate((dr,dt))
    canon_verts=P@T
    # The old and canonical arrays may differ by one common additive constant per column.
    canon_verts+=basis(na).mean(axis=0)-canon_verts.mean(axis=0)
    nxt=np.concatenate([np.roll(g,-1,axis=0) for g in np.split(canon_verts,2)])
    poly=canon_verts[:,None,:]*(1-f[None,:,None])+nxt[:,None,:]*f[None,:,None]
    poly1=np.broadcast_to(((nxt-canon_verts)/h)[:,None,:],poly.shape)
    dot=lambda a,b:np.einsum('nqj,nqk,q->jk',a,b,weights[0],optimize=True)
    U=T.T@original['upper']@T;L=T.T@original['lower']@T
    B=dot(poly,poly)/arc+arc/3*dot(poly1,poly1)
    C=-dot(true,poly)/arc+arc/6*dot(true1,poly1)
    fit=np.linalg.solve(U+B,-C.T);val=poly@fit;der=poly1@fit
    newU=fit.T@U@fit+dot(true-val,true-val)/arc+arc/3*(dot(der,der)+dot(true1,true1)+(dot(der,true1)+dot(true1,der))/2)
    if not all(k in original for k in ('stream','flux')):return newU,None,dict(known_flux=False)
    stream=original['stream']@T;flux=original['flux']@T
    source=lambda a:(np.roll(a,-1,axis=0)-a)/h+flux
    normal=np.concatenate((-source(stream[:na]),source(stream[-na:])),axis=0)
    jf=np.broadcast_to(normal[:,None,:],poly.shape);bearing=dot(poly,jf)
    # Determine the sign convention from the old discrete harmonic stationarity and expose its actual residual.
    err_sign=[np.linalg.norm(s*bearing-L) for s in (1.,-1.)];sg=(1.,-1.)[int(np.argmin(err_sign))]
    jf=sg*jf;bearing=sg*bearing
    if np.max(abs(bearing-L))>2e-5*max(1.,np.max(abs(L))):raise ArithmeticError(('Unresolved sign, normalization or ordering of retained boundary-flux traces',float(np.max(abs(bearing-L)))))
    mass=T.T@original['core_flux_energy']@T
    lower_check=abs(bearing+bearing.T-mass-L).max()
    if lower_check>1.e-6*max(1.,abs(L).max()):raise ArithmeticError(('Direct core flux functional disagrees with its stored lower energy',float(lower_check)))
    cross=dot(true,jf);full=mass+arc*dot(jf,jf)
    if np.linalg.eigvalsh(full).min()<=0:raise ArithmeticError('Original feasible flow energy plus strip lost definiteness')
    newL=cross@np.linalg.solve(full,cross.T)
    return newU,newL,dict(known_flux=True,weak_pairing_error=float(abs(bearing-L).max()),flux_sign=sg,original_flux_minimum=float(np.linalg.eigvalsh(mass).min()),maximum_total_flux=float(abs(np.sum(normal,axis=0)*h).max()),trial_trace_upper_gain=float(np.linalg.norm(newU-U)),inner_coefficients=fit.tolist())

def smooth_error(w,k,d):
    delta=np.pi*(k-1)/(k+1);out=[]
    for block in (d[1:3],d[3:5]):
        m1=np.linalg.norm(block*np.array([1,2]));m2=np.linalg.norm(block*np.array([1,4]))
        if m1==0:out.append(0.);continue
        v=np.sqrt(2*np.pi)*m1*delta;g=np.sqrt(2*np.pi)*(m2*delta+m1*(k-1));width=min(w,np.sqrt(3)*v/g)
        out.append(np.sqrt(v*v/width+width*g*g/3))
    return max(out)

def virtual(P0,T0,P1,T1,init,end,cfg,level,emit,out):
    k=np.sqrt((1+1.e-6)/(1-1.e-6));K=k*k;groups=np.array([0,1,1,2,2,3,3,4,4])
    for w in cfg['virtual_widths']:
        U0,L0,z0=strip(P0,T0,init,w);U1,L1,z1=strip(P1,T1,end,w)
        if L1 is None:raise ValueError('Missing actual moving feasible stream normal traces')
        forms=[(L1,U0,True)]+([] if L0 is None else [(L0,U1,False)])
        def score(mask,y,detail=False):
            ids=np.flatnonzero([(mask>>j)&1 for j in range(5)]);ix=np.flatnonzero(np.isin(groups,ids));d=np.zeros(5);d[ids]=np.exp(np.r_[0.,y]);s=d[groups[ix]]
            error=smooth_error(w,k,d);best=(-float('inf'),0,0,0)
            for li,(A,B,moving) in enumerate(forms):
                a=np.sqrt(np.maximum(0.,np.linalg.eigvalsh(A[np.ix_(ix,ix)]*s[:,None]*s)))
                b=np.sqrt(np.maximum(0.,np.linalg.eigvalsh(B[np.ix_(ix,ix)]*s[:,None]*s)))
                vv=(a/(b+error))**2 if moving else np.maximum(a-error,0.)**2/b**2
                j=int(np.argmax(vv))
                if vv[j]>best[0]:best=(float(vv[j]),li,j,float(a[j]**2/b[j]**2))
            return dict(mask=mask,weights=d.tolist(),necessary_energy_factor=best[0],side=best[1],eigen_index=best[2],raw_ratio=best[3],circle_registration_error_bound=error) if detail else -best[0]
        rs=[]
        for mask in range(1,32):
            n=mask.bit_count()-1
            if n:
                rr=minimize(lambda a:score(mask,a),np.zeros(n),bounds=[(-3.5,3.5)]*n,method='Powell',options={'xtol':1e-4,'ftol':1e-6,'maxiter':12,'maxfev':160})
                y=rr.x
            else:y=np.zeros(0)
            rs.append(score(mask,y,True))
        order=sorted(rs,key=lambda r:-r['necessary_energy_factor'])
        rec=dict(width=w,level=level,known_stationary_flux=[z0['known_flux'],z1['known_flux']],initial_weak_pairing=z0.get('weak_pairing_error'),moving_weak_pairing=z1.get('weak_pairing_error'),allowed_factor=K,best=order[0],best_nonconstant=next(r for r in order if not r['mask']&1),constant=rs[0])
        np.savez_compressed(out/f'virtual-strip-{level}-{w}.npz',upper0=U0,lower0=L0 if L0 is not None else np.empty((0,0)),upper1=U1,lower1=L1,weights=[v['weights'] for v in rs],necessary=[v['necessary_energy_factor'] for v in rs])
        emit('virtual_strip',**rec)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());folder,out=map(Path,sys.argv[2:4]);book=[];start=time.perf_counter();eps=1.e-6;k=np.sqrt((1+eps)/(1-eps));K=k*k
    def emit(kind,**kw):
        rec=dict(kind=kind,**kw);book.append(rec);(out/'summary.json').write_text(json.dumps(dict(rows=book),allow_nan=False))
        print('REGISTERED_RIM_SPECTRAL_ORDER',kind,json.dumps(rec)[:5200],flush=True)
    for terminal_prefix in cfg['terminal_prefixes']:
        for level in ('coarse','fine'):
            with np.load(folder/f'bounded-reference-{level}-mesh-0.npz') as z:
                initial={k:z[k] for k in ('upper','lower','primal','stream','flux','G')}
                tri,grad,weights,old_boundary=(z[k] for k in ('triangle','gradient','weights','hard_trace'))
            with np.load(folder/f'{terminal_prefix}-terminal-energy-{level}.npz') as z:
                terminal={k:z[k] for k in ('upper','lower','primal','stream','flux','G')}
            na=len(old_boundary)//2;items=[]
            for core in (initial,terminal):
                P=np.r_[core['primal'][:na],core['primal'][-na:]]
                T,N,err=coefficients(P)
                per=len(weights)//len(tri)
                force=np.einsum('tki,tkm->tim',grad,core['stream'][tri]);force[:,1,:]+=core['flux']
                force=np.repeat(force,per,axis=0)
                A=np.linalg.inv(core['G'])*np.sqrt(np.linalg.det(core['G']))[:,None,None]
                core['core_flux_energy']=np.einsum('n,nim,nij,njk->mk',weights,force,A,force,optimize=True)
                items.append((P,T,N,err))
            (P0,T0,N0,e0),(P1,T1,N1,e1)=items
            if N0!=N1:raise ValueError(('The two certified polygon edge scales differ',N0,N1))
            N=N0;err=max(e0,e1);level=f'{terminal_prefix}-{level}'
            A=[T.T@v@T for T,v in ((T1,terminal['lower']),(T0,initial['upper']),(T0,initial['lower']),(T1,terminal['upper']))]
            emit('normalization',level=level,native_count=N0,initial_interpolation_residual=e0,terminal_interpolation_residual=e1,initial_saved_trace_mismatch=float(abs(P0-old_boundary).max()),different_registration_coefficients=float(abs(T0-T1).max()))
            virtual(P0,T0,P1,T1,initial,terminal,cfg,level,emit,out)
            groups=np.array([0,1,1,2,2,3,3,4,4]);results=[];we=[];rates=[];limits=[];rng=np.random.default_rng(5411)
            for mask in range(1,32):
                ids=np.flatnonzero([(mask>>j)&1 for j in range(5)]);ix=np.flatnonzero(np.isin(groups,ids));w=cfg['collar_width']
                def values(z):
                    d,v=native_rows(z,ids,ix,A);q,_,_=collar(d,N,w,k)
                    ratios=np.stack((v[0]**2/v[1]**2,v[2]**2/v[3]**2))
                    raw=np.stack((v[0]/np.sqrt(K)-v[1],v[2]-np.sqrt(K)*v[3]))
                    ij=np.unravel_index(raw.argmax(),raw.shape);score=float(raw[ij])
                    # The constant trace is independent of registration; q=0 excludes directly when its signed margin is positive.
                    scaled=score/q if q>0 else score
                    return d,ratios,q,ij,score,scaled
                def objective(y):
                    return -values(np.r_[0.,y])[-1]
                starts=[np.zeros(len(ids)-1)]
                if len(ids)>1:
                    starts.extend(rng.normal(0,.6,size=(2,len(ids)-1)))
                    best=None
                    for init in starts:
                        r=minimize(objective,init,bounds=[(-3.5,3.5)]*(len(ids)-1),method='Powell',options={'xtol':1e-5,'ftol':1e-7,'maxiter':20,'maxfev':350})
                        if best is None or r.fun<best.fun:best=r
                    z=np.r_[0.,best.x]
                else:z=np.zeros(1)
                d,v,q,ij,margin,scaled=values(z);limit=max(0.,scaled)**2 if q else None
                report=dict(mask=mask,weights=d.tolist(),side=int(ij[0]),eigen_index=int(ij[1]),ratio=float(v[ij]),largest_ordered_ratio=float(v.max()),energy_margin=margin,unit_conductivity_error=q,collar_allowance=limit,constant_only=q==0)
                results.append(report);we.append(d);rates.append(v.max());limits.append(-1. if limit is None else limit)
            np.savez_compressed(out/f'all-phase-spectral-order-{level}.npz',initial_canonical=T0,terminal_canonical=T1,forms=np.stack(A),weights=we,largest_ratios=rates,conductivity_allowances=limits,coefficients_orders=np.array([0,1,1,2,2,1,1,2,2]),effective_N=N)
            top=sorted((r for r in results if not r['constant_only']),key=lambda r:-r['collar_allowance'])[:3]
            (out/f'all-phase-subspaces-{level}.json').write_text(json.dumps(results,indent=2,allow_nan=False))
            emit('layout',level=level,effective_polygon=N,canonical_trace_residual=err,trial_collar_width=cfg['collar_width'],constant=results[0],largest=top,without_constant=sorted((v for v in results if not (v['mask']&1)),key=lambda v:-v['collar_allowance'])[:2],n_subspaces=len(results))
    emit('complete',seconds=time.perf_counter()-start,new_pde=0,new_surface_points=0)
if __name__=='__main__':main()
