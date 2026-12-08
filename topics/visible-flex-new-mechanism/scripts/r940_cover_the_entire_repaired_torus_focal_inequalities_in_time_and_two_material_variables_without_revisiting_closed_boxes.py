"""Dyadic three-dimensional cover. Only unresolved spatial boxes descend to
the two child time slabs. Exact rational volumes account for the entire input."""
import os,sys,time,json,pathlib
from fractions import Fraction
from functools import lru_cache
import numpy as np
import r940_enclose_the_complete_focal_matrices_of_the_repaired_torus_in_the_original_spine_and_normal_angle as fc
mark=fc.mark;rep=fc.rep;pa=fc.pa;A=fc.A
@lru_cache(None)
def angular(n):
    args=[2*mark.pi*mark.bx(j,j+1,n) for j in range(n)]
    return (np.array([fc.proof.endpoints(a.cos(),fc.Q) for a in args],dtype=np.int64),
            np.array([fc.proof.endpoints(a.sin(),fc.Q) for a in args],dtype=np.int64))
def volume(item):
    j,den,nx,nu,octs=item
    return Fraction(sum(map(len,octs.values())),den*8*nx*nu)
def main():
    data=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    v=data['parent'];blend=mark.r(data['blend']);sc=[mark.r(x) for x in data['scale']]
    P=pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    part=int(os.environ['TIME_PART']);npiece=8;budget=float(os.environ.get('BUDGET','1050'))
    root=np.indices((8,16)).reshape(2,-1).T;initial={k:root for k in range(8)}
    work=[(j,32,8,16,initial) for j in range(4*part,4*part+4)]
    closed=Fraction();stats=[];remaining=[];t0=time.monotonic()
    while work and time.monotonic()-t0<budget:
        j,den,nx,nu,octs=work.pop();n=2048 if den<=64 else (4096 if den<=128 else 8192)
        if den>1024:n=16384
        try:src=fc.Enclosure(j,j+1,den,n,v,blend,sc,model)
        except ArithmeticError:
            if den>=4096:remaining.append((j,den,nx,nu,octs))
            else:work.extend((2*j+a,2*den,nx,nu,octs) for a in (0,1))
            continue
        while octs:
            co,si=angular(nu);open_={};passed=0;cnt=sum(map(len,octs.values()))
            for oc,rows in octs.items():
                bad=[]
                for sub in np.array_split(rows,max(1,(len(rows)+12287)//12288)):
                    try:ok,_=src.test(oc,sub,nx,nu,co,si)
                    except ArithmeticError:ok=np.zeros(len(sub),dtype=bool)
                    passed+=int(ok.sum())
                    if (~ok).any():bad.append(sub[~ok])
                if bad:open_[oc]=np.concatenate(bad)
            closed+=Fraction(passed,den*8*nx*nu);un=cnt-passed
            stats.append([j,den,n,nx,nu,cnt,passed,un])
            if not open_:break
            if nx>=min(1024,max(16,den//2)) or (un*4>450000):
                if den>=4096:
                    remaining.append((j,den,nx,nu,open_));break
                for a in (0,1):work.append((2*j+a,2*den,nx,nu,open_))
                break
            if time.monotonic()-t0>=budget:
                remaining.append((j,den,nx,nu,open_));break
            nx*=2;nu*=2
            octs={oc:np.concatenate([2*rows+[a,b] for a in (0,1) for b in (0,1)]) for oc,rows in open_.items()}
        if len(stats)%23<4:print('PROGRESS',part,j,den,len(stats),float(closed*npiece),len(work),time.monotonic()-t0,flush=True)
    remaining+=work;pending=sum((volume(x) for x in remaining),Fraction())
    assert closed+pending==Fraction(1,npiece)
    blocks=[];tags=[];start=0
    for j,den,nx,nu,octs in remaining:
        for oc,rows in octs.items():
            tags.append([j,den,nx,nu,oc,start,len(rows)]);blocks.append(rows.astype(np.int32));start+=len(rows)
    np.savez_compressed('repaired-torus-focal-residual-%d.npz'%part,metadata=np.array(tags,dtype=np.int64).reshape(-1,7),
                material=np.concatenate(blocks) if blocks else np.empty((0,2),dtype=np.int32),stats=np.array(stats,dtype=np.int64))
    report=dict(part=part,of=npiece,closed=str(closed),remaining=str(pending),remaining_boxes=start,tests=sum(k[5] for k in stats),
                closed_boxes=sum(k[6] for k in stats),time_intervals=len(set((k[0],k[1]) for k in stats)),elapsed=time.monotonic()-t0)
    with open('repaired-torus-three-dimensional-focal-price-%d.json'%part,'w') as f:json.dump(report,f)
    print('RESULT '+json.dumps(report,separators=(',',':')))
if __name__=='__main__':main()
