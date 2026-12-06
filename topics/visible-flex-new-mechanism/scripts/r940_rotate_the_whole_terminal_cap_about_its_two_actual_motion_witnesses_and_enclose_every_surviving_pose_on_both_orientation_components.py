"""Develop a full rigid-pose stabilizer and certify which angular intervals each actual labelled path excludes."""
import json
import math
import sys
from pathlib import Path

from flint import arb,ctx
import paths


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),arb(0))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def along(a,t,b):
    return [x+t*y for x,y in zip(a,b)]


def unit(x):
    nn=dot(x,x).sqrt()
    if not nn>0:raise ValueError('degenerate stabilizer')
    return [v/nn for v in x]


def main(cfg,old,out):
    ctx.prec=110;out.mkdir(parents=True,exist_ok=True)
    inp=json.loads(next(old.rglob('actual-labelled-diagonal-paths.json')).read_text())
    ns=cfg['directed_steps'];nx=cfg['new_bend_steps'];nrot=cfg['angle_intervals'];nshift=cfg['bearing_shifts']
    (A,B,_,L),(AX,BX,_,LF)=paths.enclose_generators(ns,10)
    rat=paths.rat;pi=arb.pi();rn=rat(cfg['shape']['nose']);rf=rat(cfg['shape']['flare']);R=rat(cfg['shape']['bend'])
    a=rn*B[-1];xe=R*B[-1];q=arb(1)/128;cc=1/(1+q*q).sqrt();ss=q*cc
    r1=a+rf*(cc*AX[-1]-ss*BX[-1]);r0=r1*(arb(1)/4).exp()
    ht=arb('0.00037148769').union(arb('0.00037189709'));Z=ht+rf*(ss*AX[-1]+cc*BX[-1])+rat(cfg['L'])+xe+rat(cfg['shift'])
    cy=rat(cfg['yaw']).cos();sy=rat(cfg['yaw']).sin();tol=arb(1)/1000000;dil=(1+tol)/(1-tol)
    def target(name,tq,g):
        if name=='mouth':ax=xe;r=a
        else:
            j=ns*tq[0]//tq[1]
            if j*tq[1]!=ns*tq[0]:raise ArithmeticError('angular station')
            ax=xe+rat(cfg['Lh'])+rn*A[j];r=a-rn*B[j]
        s,c=g.sin(),g.cos()
        return [cy*ax+sy*r*s,-sy*ax+cy*r*s,Z-r*c]
    specified=cfg['stations']
    O=target(specified[3][0],specified[3][1],2*pi*72/144)
    P=target(specified[4][0],specified[4][1],2*pi*123/144)
    axis=unit(along(P,-1,O));ref=unit(cross(axis,[arb(0),arb(0),arb(1)]))
    azgrid=[(2*pi*j/nrot).union(2*pi*(j+1)/nrot) for j in range(nrot)]
    grids=[(w.cos(),w.sin()) for w in azgrid]
    lens=R*L;kk=[]
    for i in range(nx):
        lo=arb(i)/nx;hi=arb(i+1)/nx
        k=paths.arbrate(lo).union(paths.arbrate(hi))
        if 2*i<=nx<=2*(i+1):k=k.union(arb(1))
        kk.append(a*k/R)
    def bend(phi):
        total=arb(0)
        for i,jr in enumerate(kk):
            j=i*8//nx;du=phi[j+1]-phi[j]
            x0=arb(i*8)/nx-j;x1=arb((i+1)*8)/nx-j
            w=(phi[j]+x0*du).union(phi[j]+x1*du)
            h=1-jr*w.cos();v=du*8*a/lens
            total=(total+lens/nx*(h*h+v*v).sqrt()).upper()
        return total
    source=[];coeff=[[],[]];names=[]
    for row,(name,tq,gq) in zip(inp,specified):
        ang=list(map(rat,row['angles']))
        if gq is not None:ang[-1]=2*pi*gq[0]/gq[1]
        # The angular term of each other traversed segment is invariant under
        # u->+-u+shift, exactly. Only the curvature-weighted elbow length changes.
        extra=(r0-r1)/cc+sum((rat(v) for i,v in enumerate(row['directed_legs']) if i!=2),arb(0))
        for j in range(nshift):
            sh=2*pi*j/nshift
            for sign in [1,-1]:
                ph=[sign*y+sh for y in ang]
                U=rat(row['path_upper']) if j==0 else extra+bend(ph[5:14])
                d0=target(name,tq,ph[-1]);src=[r0*ph[0].cos(),r0*ph[0].sin(),arb(0)]
                delta=along(d0,-1,O);parallel=dot(delta,axis)
                W=along(along(O,-1,src),parallel,axis)
                perp=along(delta,-parallel,axis)
                for orient,c in enumerate([perp,along(perp,-2*dot(perp,ref),ref)]):
                    fst=cross(axis,c)
                    coeff[orient].append([dot(W,W)+dot(c,c)-dil*U*U,2*dot(W,c),2*dot(W,fst)])
                names.append(name);source.append([name,j,sign,paths.old.high(U)])
    cases={key:[i for i,v in enumerate(names) if v in subset] for key,subset in {
            'whole_beyond_elbow':set(names),'whole_nose':set(names)-{'mouth'},
            'outer_half_nose':set(names)-{'mouth','cap_side'}}.items()}
    allres=[]
    for orient,forms in enumerate(coeff):
        for key,ids in cases.items():
            mask=[];minsep=1.e50;witness=[]
            for i,(co,si) in enumerate(grids):
                # Having one positive lower bound excludes every rigid pose in this box.
                gap=-1.e50;best=-1
                for h in ids:
                    C,S,T=forms[h];lo=paths.old.low(C+S*co+T*si)
                    if lo>gap:gap=lo;best=h
                mask.append(gap>0);minsep=min(minsep,gap);witness.append(best)
            groups=[];first=None
            for i,x in enumerate(mask+[True]):
                if not x and first is None:first=i
                if x and first is not None:groups.append([first,i]);first=None
            row=dict(subset=key,orientation=1 if orient==0 else -1,intervals=nrot,excluded=sum(mask),
                     smallest_positive_test_over_circle=minsep,surviving_grid_runs=groups)
            allres.append(row);print('TRUE_TWO_WITNESS_STABILIZER',json.dumps(row),flush=True)
            (out/f'per-interval-proofs-{key}-{orient}.json').write_text(json.dumps(witness))
    (out/'all-stabilizer-tests.json').write_text(json.dumps(dict(cases=allres,path_lengths=source,coefficients=[
        [[str(x) for x in row] for row in orient] for orient in coeff]),indent=1)+'\n')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
