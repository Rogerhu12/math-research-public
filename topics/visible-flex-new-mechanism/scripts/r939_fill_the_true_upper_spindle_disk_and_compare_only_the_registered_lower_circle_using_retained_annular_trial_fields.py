"""Fill a spherical material cap and test the remaining boundary using retained annular potentials and feasible fluxes."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag
from scipy.optimize import minimize_scalar
from scipy.special import zeta
from r939_compare_every_continuous_pair_of_rim_phases_by_weighted_ordered_fourier_eigenvalues_and_explicit_polygon_collar_errors import smooth_error

TAU=2*np.pi

def disk(trace):
    count=len(trace)
    freq=np.arange(1,count)
    t=freq/count
    weights=TAU*(count*np.sin(np.pi*t)/np.pi)**4*(zeta(3,t)+zeta(3,1-t))/count**3
    modes=np.fft.fft(trace,axis=0)[1:]/count
    return (modes.conj().T@(weights[:,None]*modes)).real

def lower_strip(P,order):
    nodes,weights=np.polynomial.legendre.leggauss(order);na=len(P);h=TAU/na
    f=(1+nodes)/2;u=(np.arange(na)[:,None]+f)*h
    nxt=np.roll(P,-1,axis=0)
    return (np.stack((np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)),axis=-1),
            np.stack((-np.sin(u),np.cos(u),-2*np.sin(2*u),2*np.cos(2*u)),axis=-1),
            P[:,None,:]*(1-f[None,:,None])+nxt[:,None,:]*f[None,:,None],
            np.broadcast_to(((nxt-P)/h)[:,None,:],(na,order,P.shape[1])),
            weights*h/2)

def zero_period(c):
    m=len(c);j=int(np.argmax(abs(c)))
    if c[j]==0:return np.eye(m)
    # The pivot construction has exactly zero period when its dyadic inputs are interpreted as rationals.
    # A common power-of-two rescaling keeps the floating evaluation well-conditioned.
    scale=np.ldexp(1.,int(np.frexp(abs(c[j]))[1]))
    keep=[i for i in range(m) if i!=j];Z=np.eye(m)[:,keep]*(c[j]/scale)
    Z[j,:]=-c[keep]/scale
    return Z

def make_core(raw,fields):
    tri,grad,wt=raw['triangle'],raw['gradient'],raw['weights'];na=len(raw['hard_trace'])//2
    P,S,c=[fields[k] for k in ('primal','stream','flux')]
    Paug=np.column_stack((P,np.ones(len(P))))
    force=np.einsum('tki,tkm->tim',grad,S[tri]);force[:,1,:]+=c
    force=np.repeat(force,len(wt)//len(tri),axis=0)
    G=fields['G'];A=np.sqrt(np.linalg.det(G))[:,None,None]*np.linalg.inv(G)
    cost=np.einsum('n,nim,nij,njk->mk',wt,force,A,force,optimize=True)
    h=TAU/na;pair=np.zeros_like(cost)
    for V,W,sg in [(P[:na],S[:na],-1),(P[-na:],S[-na:],1)]:
        j=sg*((np.roll(W,-1,axis=0)-W)/h+c)
        pair+=((V+np.roll(V,-1,axis=0))/2).T@j*h
    residual=float(np.max(abs(pair+pair.T-cost-fields['lower'])))
    if residual>5.e-7*max(1.,abs(fields['lower']).max()):raise ArithmeticError(('Raw core flux sign or metric mismatch',residual))
    Z=zero_period(c);boundary_flux=-((np.roll(S[:na],-1,axis=0)-S[:na])/h+c)@Z
    U=block_diag(fields['upper'],np.zeros((1,1)))+disk(Paug[-na:])
    C=Z.T@cost@Z+disk(S[-na:]@Z)
    return dict(U=U,C=C,bottom=Paug[:na],flux=boundary_flux,Z=Z,
                period_error=float(np.linalg.norm(c@Z)),core_dual_identity_error=residual)

def bounded_forms(core,width,order):
    t,dt,y,dy,wt=lower_strip(core['bottom'],order)
    dot=lambda a,b:np.einsum('nqj,nqk,q->jk',a,b,wt,optimize=True)
    U=core['U'];h=TAU/len(y);C=core['C'];flux=core['flux']
    inner=U+dot(y,y)/width+width*dot(dy,dy)/3
    cross=-dot(t,y)/width+width*dot(dt,dy)/6
    coeff=np.linalg.solve(inner,-cross.T);v=y@coeff;d=dy@coeff
    up=coeff.T@U@coeff+dot(t-v,t-v)/width+width/3*(dot(d,d)+dot(dt,dt)+(dot(d,dt)+dot(dt,d))/2)
    flux_cost=C+width*h*flux.T@flux
    pair=np.einsum('nqj,ni,q->ji',t,flux,wt,optimize=True)
    fe,Q=np.linalg.eigh((flux_cost+flux_cost.T)/2);indices=fe>max(abs(fe).max()*1.e-12,0)
    if not indices.any():raise ArithmeticError('No feasible nonzero filled-disk flow remains')
    flow=Q[:,indices]@((Q[:,indices].T@pair.T)/fe[indices,None])
    low=pair@flow+flow.T@pair.T-flow.T@flux_cost@flow
    return (up+up.T)/2,(low+low.T)/2,coeff,flow,fe

def orders(sets,width,k):
    def row(a,b):
        d=np.array([a,b]);ix=np.flatnonzero(np.repeat(d,2)>0);w=np.repeat(d,2)[ix]
        delta=smooth_error(width,k,np.array([0.,a,b,0.,0.]))
        def eig(M):
            v=np.linalg.eigvalsh(w[:,None]*M[np.ix_(ix,ix)]*w)
            return np.sqrt(np.maximum(v,0.))
        U0,L0,U1,L1=map(eig,sets)
        ratios=np.stack(((L1/(U0+delta))**2,(np.maximum(L0-delta,0.)/U1)**2))
        i,j=np.unravel_index(np.argmax(ratios),ratios.shape)
        return dict(weights=[float(a),float(b)],required=float(ratios[i,j]),side=int(i),order=int(j),
                    eigenvalue_ratios=ratios.tolist(),boundary_error=float(delta))
    both=minimize_scalar(lambda s:-row(1.,np.exp(s))['required'],bounds=(-4.,4.),method='bounded')
    return [row(1,0),row(0,1),row(1,1),row(1,np.exp(both.x))]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);start=time.perf_counter();book=[]
    k=np.sqrt((1+1.e-6)/(1-1.e-6))
    def emit(kind,**kw):
        record=dict(kind=kind,seconds=time.perf_counter()-start,**kw);book.append(record)
        (out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_ONE_RIM',kind,json.dumps(record)[:8000],flush=True)
    n=32; alternating=(-1.)**np.arange(n); sample=np.column_stack((np.ones(n),alternating));
    expected=56*(n//2)*zeta(3.,1.)/np.pi**3;check=disk(sample)
    if abs(check[1,1]-expected)>2.e-12 or np.max(abs(check[0]))>1.e-13:raise ArithmeticError(('P1 disk kernel normalization',check,expected))
    emit('disk_kernel',test='alternating boundary samples',value=float(check[1,1]),exact_formula=float(expected))
    for level in cfg['filled_disk']['levels']:
        with np.load(folder/f'bounded-reference-{level}-mesh-0.npz') as z:
            raw={key:z[key] for key in ('triangle','gradient','weights','hard_trace')}
            init=make_core(raw,z)
        for prefix in cfg['filled_disk']['terminal_prefixes']:
            with np.load(folder/f'{prefix}-terminal-energy-{level}.npz') as z:end=make_core(raw,z)
            for w in cfg['filled_disk']['widths']:
                for order in cfg['filled_disk']['orders']:
                    u,l,c,f,e=bounded_forms(init,w,order);U,L,C,F,E=bounded_forms(end,w,order)
                    rec=orders((u,l,U,L),w,k)
                    np.savez_compressed(out/f'filled-{level}-{prefix}-{w}-{order}.npz',U0=u,L0=l,U1=U,L1=L,
                        primal0=c,primal1=C,flux0=f,flux1=F,period_zero0=init['Z'],period_zero1=end['Z'],
                        flux_cost_eigenvalues0=e,flux_cost_eigenvalues1=E)
                    emit('comparison',level=level,terminal=prefix,width=w,gauss=order,allowed_factor=k*k,
                         max_zero_period_residual=max(init['period_error'],end['period_error']),
                         core_identity_error=max(init['core_dual_identity_error'],end['core_dual_identity_error']),
                         minimum_nonconstant_energy=[[float(np.min(np.linalg.eigvalsh(q))) for q in (u,l)],[float(np.min(np.linalg.eigvalsh(q))) for q in (U,L)]],
                         weights=rec,best=max(rec,key=lambda v:v['required']))
    emit('complete',new_physical_evaluations=0,new_pde_solves=0,upper_circle_correspondence_required=False)
if __name__=='__main__':main()
