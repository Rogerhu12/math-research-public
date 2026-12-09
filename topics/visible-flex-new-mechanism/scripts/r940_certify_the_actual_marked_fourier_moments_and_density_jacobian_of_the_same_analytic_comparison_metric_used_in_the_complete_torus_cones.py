"""Connect the actual chosen intrinsic metric to the true physical harmonic measure at every recorded phase."""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json
import math
import numpy as np
from scipy.optimize import minimize
from entire_intrinsic_density import (FourierTorus,add,neg,mul,divide,enclose,up,exp_bound,sum_interval)


def integral_enclosures(k,u,frequencies,order=28):
    """All coefficients are normalized by the very same integral of exp(u)."""
    k=np.asarray(k,dtype=int);frequencies=np.asarray(frequencies,dtype=int)
    cc,ss=np.split(u,2)
    # H and A may be arbitrary here because the harmonic area measure is normalized.
    model=FourierTorus(k,cc,ss,(1.,0.),1.)
    M=model.coeff_bound
    if M>=order+2:raise ValueError('insufficient exponential series degree')
    power=enclose(1.)
    for j in range(1,order+2):
        power=divide(mul(power,enclose(M)),enclose(float(j)))
    tail=divide(power,add(enclose(1.),neg(divide(enclose(M),enclose(float(order+2))))))[1]
    N=1+order*int(np.max(np.abs(k)))+int(np.max(np.abs(frequencies)))
    ix,iy=np.indices((N,N),dtype=np.int64)
    vals=model.values(ix,iy,N)[0];weights=exp_bound(vals);si,co=model.trig(N)
    err=up(2*tail);nt=enclose(float(N*N))
    def mean(v):
        return add(divide(sum_interval(v),nt),(-err,err))
    Z=mean(weights);table={}
    for a,b in frequencies:
        phase=(a*ix+b*iy)%N
        r=mean(mul(weights,(co[0][phase],co[1][phase])))
        h=mean(mul(weights,(si[0][phase],si[1][phase])))
        table[int(a),int(b)]=(divide(r,Z),divide(h,Z))
    table[0,0]=(enclose(1.),enclose(0.))
    return table,Z,dict(N=N,order=order,coefficient_sum_bound=M,tail_error=err)


def midpoint(v):
    return .5*(v[0][0]+v[0][1])+(.5j)*(v[1][0]+v[1][1])


def subtract_product(a,x,b):
    return tuple(add(v,neg(mul(x,w))) for v,w in zip(a,b))


def true_target(k,u,L):
    keys={(0,0),*map(tuple,k),*map(tuple,L)}
    for l in L:
        for q in k:
            keys.update((tuple(l+q),tuple(l-q)))
    table,Z,rep=integral_enclosures(k,u,sorted(keys))
    C=[];Dr=[];Di=[];intervals=[];ris=[];iis=[]
    for l in L:
        base=table[tuple(l)];C.append(midpoint(base));intervals.append(base)
        dr=[];di=[]
        for q in k:
            plus=table[tuple(l+q)];minus=table[tuple(l-q)]
            real_basis=tuple(mul(enclose(.5),add(v,w)) for v,w in zip(plus,minus))
            # (C_l+q − C_l−q)/(2i).
            imaginary_basis=(mul(enclose(.5),add(plus[1],neg(minus[1]))),
                             mul(enclose(.5),add(minus[0],neg(plus[0]))))
            dr.append(subtract_product(real_basis,table[tuple(q)][0],base))
            di.append(subtract_product(imaginary_basis,table[tuple(q)][1],base))
        Dr.append([midpoint(x) for x in dr]);Di.append([midpoint(x) for x in di]);ris.append(dr);iis.append(di)
    J=np.concatenate((Dr,Di),axis=1)
    diag=dict(Z=Z,**rep,frequency_count=len(keys),
              max_coefficient_component_width=float(np.max(np.diff(np.asarray(intervals),axis=-1))),
              max_density_derivative_component_width=float(max(np.max(np.diff(v,axis=-1)) for v in (ris,iis))))
    return np.asarray(C),J,np.array(intervals),np.concatenate([ris,iis],axis=1),diag


def list_relations(k):
    # Use both signs of a listed mode, with conjugation for the negative.
    lookup={tuple(sign*v):(i,sign) for i,v in enumerate(k) for sign in (-1,1)}
    rel=set()
    for i,v in enumerate(k):
        for j in range(i,len(k)):
            for sign in (-1,1):
                found=lookup.get(tuple(v+sign*k[j]))
                if found is not None:rel.add((i,j,sign,*found))
    return sorted(rel)


def closure_bounds(A,B,sc,k):
    amp=np.abs(abs(A)-abs(B))/sc
    lower=float(amp.max());witness=('amplitude',int(np.argmax(amp)))
    conjugate=lambda v,sg:v if sg==1 else v.conjugate()
    for i,j,sg,h,s3 in list_relations(k):
        ids=[i,j,h]
        # m_i m_{sg*j} conjugate(m_{s3*h}) cancels arbitrary phases.
        X=[A[i],conjugate(A[j],sg),conjugate(A[h],-s3)]
        Y=[B[i],conjugate(B[j],sg),conjugate(B[h],-s3)]
        num=abs(np.prod(X)-np.prod(Y));den=np.inf
        for p in permutations(range(3)):
            c=0.;before=1.
            for t,s in enumerate(p):
                c+=before*sc[ids[s]]*math.prod(abs(Y[q]) for q in p[t+1:])
                before*=abs(X[s])
            den=min(den,c)
        if den>1e-25 and num/den>lower:
            lower=num/den;witness=('closure',i,j,sg,h,s3)
    return lower,witness


def align(A,B,k,scale,starts):
    """Supply realizable translation upper witnesses. Amplitudes and closure products give independent lower tests."""
    def value(x):
        y=A*np.exp(2j*np.pi*(k@x));w=(y-B)/scale
        return float(abs(w).max())
    def loss(x):
        y=A*np.exp(2j*np.pi*(k@x));w=(y-B)/scale
        f=abs(w);v=np.maximum(f.max(),1e-14)
        e=(f/v)**12
        val=v*(np.mean(e)**(1/12))
        grad=(np.real((w.conj()*2j*np.pi*y/scale)[:,None]*k)
              *((f/v)**10)[:,None]).mean(axis=0)/(v*(np.mean(e)**(11/12)))
        return val,grad
    n=20;q=np.indices((n,n)).reshape(2,-1).T/n
    residual=(A[None,:]*np.exp(2j*np.pi*q@k.T)-B)/scale
    best=np.argsort(abs(residual).max(axis=1))[:5]
    candidates=[np.array(z) for z in list(starts)+list(q[best])]
    for z in candidates.copy():
        res=minimize(loss,z,jac=True,method='BFGS',options=dict(maxiter=25,gtol=1e-10))
        candidates.append(res.x)
    z=min(candidates,key=value);return value(z),np.asarray(z)%1.


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    target=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    m=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    c=target['density_coefficients'];k=target['density_frequencies'];L=m['k'];t=m['times'];s=m['scale']
    C,J,iv,di,diag=true_target(k,c,L)
    physical=m['Z']*s*np.exp(-2j*np.pi*(m['shift']@L.T))
    witness=[];betas=[];lower=[];upper=[]
    for i,z in enumerate(physical):
        lo,wit=closure_bounds(z,C,s,L)
        hi,b=align(z,C,L,s,[m['shift'][i],betas[-1] if i else np.zeros(2)])
        if lo>hi+1e-9:raise ArithmeticError(('incompatible phase alignment witnesses',i,lo,hi))
        lower.append(lo);upper.append(hi);witness.append(wit);betas.append(b)
    z=np.indices((161,161)).reshape(2,-1).T/161
    phi=np.column_stack([np.cos(2*np.pi*z@k.T),np.sin(2*np.pi*z@k.T)])
    chars=np.exp(2j*np.pi*z@L.T)
    v=np.cos(np.arange(len(c))*.31);v/=np.linalg.norm(v)
    def evaluate(cc):
        q=np.exp(phi@cc);return (q@chars)/q.sum()
    h=2e-5
    error=float(abs((evaluate(c+h*v)-evaluate(c-h*v))/(2*h)-J@v).max())
    if error>2e-8:raise ArithmeticError(('actual target moment covariance derivative',error))
    np.savez_compressed(out/'actual-selected-torus-density-and-all-measured-phase-moment-responses.npz',
        times=t,k=L,physical=physical,target=C,target_derivative=J,interval=iv,derivative_interval=di,
        lower=lower,upper=upper,translation=betas,scale=s)
    summary=dict(continuum_target=diag,physical_times=len(t),modes=len(L),density_controls=len(c),FD=error,
        largest_measured_alignment_lower=float(max(lower)),largest_constructed_upper=float(max(upper)),
        worst_lower_phase=float(t[np.argmax(lower)]),worst_upper_phase=float(t[np.argmax(upper)]),
        strongest_obstruction=witness[np.argmax(lower)])
    (out/'physical-harmonic-images-compared-to-the-same-smooth-metric-as-the-complete-tensor.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('actual target harmonic area and its full physical stress',summary,flush=True)

if __name__=='__main__':main()
