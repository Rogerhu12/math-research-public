"""Refine only the four outer cells of each measured P6 cut adjoint."""
import argparse
import json
import os
from fractions import Fraction
from pathlib import Path

import numpy as np
from material_terminal_moments import MomentMeridian
from material_two_turn_meridian_center import inputs
from material_terminal_physical_cut_adjoints import (
    EXP,FIRST,M,N,NTHETA,digest,mode_mass,observations,operator,positive_solve,
    shape_coefficients)

UP=1.0000000002
COUNT=(16,8,4,2)


def chart(l,r,a,b):
    # Exact Legendre coefficients T[m,k] of P_m(A+B*x) in P_k(x).
    l,r,a,b=map(Fraction,(l,r,a,b))
    shift=(a+b-l-r)/(r-l)
    scale=(b-a)/(r-l)
    t=[[Fraction(0) for k in range(6)] for m in range(6)]
    t[0][0]=1
    for m in range(1,6):
        for k in range(m):
            v=Fraction(2*m-1,m)*t[m-1][k]
            t[m][k]+=shift*v
            t[m][k+1]+=scale*v*Fraction(k+1,2*k+1)
            if k:t[m][k-1]+=scale*v*Fraction(k,2*k+1)
        if m>=2:
            for k in range(m-1):t[m][k]-=Fraction(m-1,m)*t[m-2][k]
    return t


def apply(matrix,v,vr):
    mat=np.array(matrix,dtype=float)
    center=np.einsum('ab,bjc->ajc',mat,v,optimize=True)
    radius=np.einsum('ab,bjc->ajc',abs(mat),vr+abs(v)*4e-15,optimize=True)*UP
    return center,radius+1e-280


def derivative(x,a,b):
    # Each endpoint is a stored binary64 physical time.
    h=b-a
    c=np.concatenate(((x[1]-x[0])[None,:,:],2*x[2:]),axis=0)/h
    cr=5e-15*abs(c)
    cr[0]+=5e-15*(abs(x[0])+abs(x[1]))/h
    return c,cr+1e-280


def price_element(l,r,entries,output):
    # The source residual has distinct retained and continuous costs.
    # Recover the actual original-cell derivative projection, including its
    # endpoint values, and bound its complementary derivative mode by mode.
    shape=(6,N,N-FIRST)
    coef=np.zeros(shape);err=np.zeros(shape);parts=[]
    read=lambda name:np.load(output/name,mmap_mode='r',allow_pickle=False)
    full=np.zeros((3,N));maxima=np.zeros(N)
    for a,b,name in entries:
        x=read(name)
        full+=np.array(mode_mass(x,b-a))
        c,cr=shape_coefficients(x)
        maxima=np.maximum(maxima,np.ldexp(np.sum(abs(c)+cr,axis=(0,2))*UP,EXP))
        t=chart(l,r,a,b)
        frac=(Fraction(b)-Fraction(a))/(Fraction(r)-Fraction(l))
        projection=[[frac*Fraction(2*m+1,2*k+1)*t[m][k] for k in range(6)]
                    for m in range(6)]
        v,vr=derivative(x,a,b)
        share,sr=apply(projection,v,vr)
        coef+=share
        err+=sr+1e-14*abs(share)
        parts.append(t)
    zero=np.zeros(N)
    for (a,b,name),t in zip(entries,parts):
        v,vr=derivative(read(name),a,b)
        projected,pr=apply(list(zip(*t)),coef,err)
        delta=(abs(v-projected)+vr+pr+4e-15*(abs(v)+abs(projected)))*UP
        envelope=np.sum(delta,axis=2)*UP
        zero+=(b-a)*M*np.sum(envelope**2/(2*np.arange(6)[:,None]+1),axis=0)*UP
    x=np.zeros((7,N,N-FIRST))
    x[0]=read(entries[0][2])[0]
    x[1]=read(entries[-1][2])[1]
    x[2:]=(r-l)/2*coef[1:]
    # Endpoint DOFs are exact. Each bubble radius is fed as a separate
    # positive P6 field; triangle inequality in each L2 slot is sufficient.
    xr=np.zeros_like(x)
    xr[2:]=(r-l)/2*err[1:]+8e-15*abs(x[2:])
    pm=np.sqrt(np.array(mode_mass(x,r-l)))
    # For a coefficient box, omit any cancellation among Legendre DOFs.
    ep=np.zeros_like(pm)
    for k in range(2,7):
        standalone=np.zeros_like(x)
        standalone[k]=xr[k]
        ep+=np.sqrt(np.array(mode_mass(standalone,r-l)))
    return (full*UP,(pm+ep)**2*UP,np.ldexp(zero*UP,2*EXP),maxima)


def main(root,data,out):
    base=json.loads((data/'summary.json').read_text())
    orig=np.load(data/'signed-collar-test-prices.npz')
    if digest(data/'signed-collar-test-prices.npz')!=base['pricesSha']:raise ValueError('changed original test')
    nodes,bank=inputs(root)
    if not np.array_equal(nodes,orig['nodes']):raise ValueError('wrong physical partition')
    south=base['side']=='south'
    cells=list(map(int,orig['cells']));out.mkdir(parents=True,exist_ok=True)
    work=Path(os.environ.get('RUNNER_TEMP','/tmp'))/('cut-refine-'+base['side'])
    work.mkdir(parents=True,exist_ok=True)
    rule=MomentMeridian(354,6)
    cap=(.225620999 if south else .143429934)*NTHETA*M
    g=np.diag(cap);force=observations()
    entries={i:[] for i in cells};sweep=[]
    for i,k in zip(cells,COUNT):
        l,r=map(float,nodes[i:i+2]);grid=np.linspace(l,r,k+1);grid[0],grid[-1]=l,r
        for j in (range(k) if south else range(k-1,-1,-1)):
            a,b=map(float,grid[j:j+2]);name=f'fine-{i}-{j}.npy'
            key=f'{i}-{j}';mat,_=operator(bank,rule,a,b)
            back=positive_solve(mat[2*N:,2*N:],mat[2*N:,:2*N])
            sch=mat[:2*N,:2*N]-mat[:2*N,2*N:]@back
            ll,lr,rr=sch[:N,:N],sch[:N,N:],sch[N:,N:]
            if not south:ll,lr,rr=rr,lr.T,ll
            sl=positive_solve(g+ll,np.column_stack((lr,force)))
            tr,loc=sl[:,:N],sl[:,N:];g=rr-lr.T@tr;force=-lr.T@loc
            np.savez(work/(key+'.npz'),back=back,tr=tr,loc=loc)
            entries[i].append([a,b,name]);sweep.append((key,a,b,name))
        entries[i].sort()
    last=cells[len(COUNT)-1];path=data/f'physical-collar-{last}.npy'
    if digest(path)!=base['fieldSha'][path.name]:raise ValueError('changed match')
    nxt=np.load(path,mmap_mode='r')[1 if south else 0].copy()
    for key,a,b,name in reversed(sweep):
        with np.load(work/(key+'.npz')) as q:
            x=q['loc']-q['tr']@nxt
            ed=np.vstack((x,nxt) if south else (nxt,x))
            z=np.vstack((ed,-q['back']@ed)).reshape(7,N,N-FIRST)
        if not np.isfinite(z).all():raise ArithmeticError('nonfinite adjoint')
        np.save(out/name,z,allow_pickle=False);nxt=x
    hm=np.sqrt(np.sum(M*np.sqrt(1+NTHETA**2)*np.sum(abs(nxt),axis=1)**2))*UP*2**EXP
    mass=orig['fieldMass2'].copy();proj=mass.copy()
    zero=np.zeros((len(cells),N));sup=np.zeros_like(zero)
    for k,i in enumerate(cells):
        l,r=map(float,nodes[i:i+2])
        if k<len(COUNT):
            mass[k],proj[k],zero[k],sup[k]=price_element(l,r,entries[i],out)
        else:
            path=data/f'physical-collar-{i}.npy'
            if digest(path)!=base['fieldSha'][path.name]:raise ValueError('different old collar')
            c,cr=shape_coefficients(np.load(path,mmap_mode='r'))
            sup[k]=np.ldexp(np.sum(abs(c)+cr,axis=(0,2))*UP,EXP)
            entries[i]=[[l,r,path.name]]
    cost=out/'fine-costs.npz'
    np.savez_compressed(cost,cells=cells,fieldMass2=mass,projectedMass2=proj,
        testComplementMass2=zero,modalSup=sup,cutCoefficients=np.ldexp(nxt,EXP),nodes=nodes)
    result=dict(side=base['side'],cells=cells,scaleExponent=EXP,h1=float(np.sqrt(mass.sum())*UP),
        hHalfCut=float(hm),projectedH1=float(np.sqrt(proj.sum())*UP),
        sourceComplementDerivative=float(np.sqrt(zero.sum())*UP),counts=COUNT,segments=entries,
        baseSummarySha=digest(data/'summary.json'),pricesSha=digest(cost),
        fieldSha={p.name:digest(p) for p in sorted(out.glob('*.npy'))})
    (out/'refined.json').write_text(json.dumps(result,indent=2)+'\n')
    print('REFINED_TEST_COSTS',base['side'],result['projectedH1'],result['sourceComplementDerivative'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('old',type=Path);p.add_argument('out',type=Path)
    o=p.parse_args();main(o.root,o.old,o.out)
