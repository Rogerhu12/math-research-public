"""Enclose the Euclidean vector-valued anchored compatibility error of each stored spindle graph."""
import json
import sys
from pathlib import Path

import clarabel
import numpy as np
from flint import arb,ctx
from scipy import sparse


def dyadic(x):
    p,q=float(x).as_integer_ratio()
    return arb(p)/q


def conservative_float(a,upper):
    return float(np.nextafter(float(a.upper() if upper else a.lower()),np.inf if upper else -np.inf))


def balanced_flow(left,right,fixed,length,w,bits):
    # Identify all hard vertices. A signed flux may enter one hard point and leave another.
    nodes=np.zeros(len(fixed),dtype=int);nodes[~fixed]=np.arange(1,np.sum(~fixed)+1)
    l=nodes[left];r=nodes[right];n=1+int(np.sum(~fixed));adj=[[] for _ in range(n)]
    for k,(i,j) in enumerate(zip(l,r)):
        if i!=j:
            adj[i].append((j,k));adj[j].append((i,k))
    parent=np.full(n,-1,dtype=int);edge=np.full(n,-1,dtype=int);parent[0]=0;order=[0]
    for i in order:
        for j,k in adj[i]:
            if parent[j]<0:
                parent[j]=i;edge[j]=k;order.append(j)
    if len(order)!=n:raise ArithmeticError('a free vertex is separated from the two anchors')
    proposed=np.rint(w/length[:,None]*(2**bits))
    if np.max(abs(proposed))*len(l)>2.**61:raise ArithmeticError('integer flow overflow bound')
    flow=proposed.astype(np.int64);flow[edge[1:]]=0
    b=np.zeros((n,3),dtype=np.int64);np.add.at(b,r,flow);np.add.at(b,l,-flow)
    for i in reversed(order[1:]):
        k=edge[i];flow[k]=(-b[i] if r[k]==i else b[i]);b[parent[i]]+=b[i]
    check=np.zeros_like(b);np.add.at(check,r,flow);np.add.at(check,l,-flow)
    if np.any(check):raise ArithmeticError('integer dual flux is not conservative')
    return flow


def verify(v,X,raw,flow,bits):
    ctx.prec=144
    den=arb(2**bits);mass=arb(0);cost=arb(0);worst=0.
    for k,(l,r) in enumerate(zip(v['left'],v['right'])):
        length=dyadic(v['length'][k]);a=[dyadic(x) for x in raw[k]]
        coeff=[length*int(b)/den for b in flow[k]]
        mass+=sum((x*x for x in coeff),arb(0)).sqrt()
        cost+=sum((x*y for x,y in zip(coeff,a)),arb(0))
        er=[(dyadic(x)-dyadic(y))/length-b for x,y,b in zip(X[r],X[l],a)]
        worst=max(worst,conservative_float(sum((x*x for x in er),arb(0)).sqrt(),True))
    if not mass>0:raise ArithmeticError('zero vector circulation')
    return conservative_float(cost/mass,False),worst,conservative_float(mass,True)


def solve(path,out,cfg):
    with np.load(path) as v:
        f={name:v[name] for name in ('ids','t','left','right','length','fixed','eta','normalized')}
    raw=f['normalized'];m=len(raw);n=len(f['fixed']);row=np.arange(m)
    inc=sparse.csr_matrix((np.r_[-1/f['length'],1/f['length']],
           (np.tile(row,2),np.r_[f['left'],f['right']])),shape=(m,n))
    free=~f['fixed'];E=inc[:,free];nvar=3*int(free.sum())+1
    # The four entries of each cone are (radius, a_e minus the free position difference).
    dx=sparse.kron(E,sparse.eye(3),format='coo');ed,xyz=divmod(dx.row,3)
    A=sparse.csc_matrix((np.r_[dx.data,-np.ones(m)],
       (np.r_[4*ed+1+xyz,4*row],np.r_[dx.col,np.full(m,nvar-1)])),shape=(4*m,nvar))
    rhs=np.column_stack((np.zeros(m),raw)).ravel();c=np.zeros(nvar);c[-1]=1
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
    settings.tol_gap_abs=2e-9;settings.tol_gap_rel=2e-9;settings.tol_feas=2e-9
    solver=clarabel.DefaultSolver(sparse.csc_matrix((nvar,nvar)),c,A,rhs,
                    [clarabel.SecondOrderConeT(4) for _ in range(m)],settings)
    sol=solver.solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):raise ArithmeticError(str(sol.status))
    X=np.zeros((n,3));X[free]=np.asarray(sol.x[:-1]).reshape(-1,3)
    v=-np.asarray(sol.z).reshape(-1,4)[:,1:]
    flow=balanced_flow(f['left'],f['right'],f['fixed'],f['length'],v,cfg['flux_bits'])
    lo,hi,mass=verify(f,X,raw,flow,cfg['flux_bits'])
    tag=path.stem.replace('actual-dual-coframe','coupled-vector-period')
    np.savez_compressed(out/(tag+'.npz'),vertices=X,integral_flux=flow,flux_fraction_bits=cfg['flux_bits'],
          lower=lo,upper=hi,dual_mass_upper=mass,ids=f['ids'],edges=np.column_stack((f['left'],f['right'])),
          fixed=f['fixed'],length=f['length'],normalized=raw)
    if hi-lo>cfg['maximum_certification_gap'] or hi<lo:raise ArithmeticError('vector primal minus exact-flow lower is too wide')
    return dict(file=tag,t=float(f['t']),solver=str(sol.status),iterations=int(sol.iterations),edges=m,
        nodes=n,free=int(free.sum()),lower=lo,upper=hi,width=hi-lo,old_component_max=float(f['eta'].max()),
        old_component_quadrature=float(np.linalg.norm(f['eta'])),dual_mass_upper=mass)


def main(cfg,out):
    report=dict(parent=47539107317,graphs=[])
    def write():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    write()
    for i in range(5):
        files=list(Path('dualcoframe').glob(f'actual-dual-coframe-{i}-*.npz'))
        files.sort(key=lambda x:int(x.stem.split('-')[-1]))
        if len(files)!=4:raise ArithmeticError('missing a source material time')
        for f in files:
            rec=solve(f,out,cfg);rec['layout']=i;report['graphs'].append(rec);write()
            print('COUPLED_ANCHORED_VECTOR_CERT',json.dumps(rec),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
