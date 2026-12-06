"""Restore all times of the two independently reweighted compact source families, including both later axial maps."""
from pathlib import Path
import json,sys,time
import numpy as np
import r940_recover_the_complete_spindle_after_spreading_two_traced_inherited_physical_sources_by_positive_line_averages as former
import r940_choose_separate_positive_source_mixtures_at_the_remaining_spindle_focal_points_including_both_ordered_endpoints_in_the_same_physical_model as mixture

full,spread=former.full,former.spread
Q=spread.Q


def union_bound(fs,raw,owners,mapping,weights):
    # Each nonnegative coefficient row comes from a single original primitive.
    centers=[[Q(float(v)) for v in f.C] for f in fs]
    radii=[Q(float(max(f.r,getattr(f,'rz',f.r)))) for f in fs]
    dz=[Q(float(getattr(f,'rz',f.r))) for f in fs]
    for term,i,w in zip(owners,mapping,weights):
        if not w or not hasattr(term,'original'):continue
        shift=[Q(float(v)) for v in term.displacement]
        rr=Q(float(max(fs[i].r,getattr(fs[i],'rz',fs[i].r))))+spread.sqrt_up(sum(s*s for s in shift))
        radii[i]=max(radii[i],rr)
        if shift[2]<0 or centers[i][2]-dz[i]<=Q(499999,10000000) or centers[i][2]+dz[i]+shift[2]>=Q(65,100):
            raise ArithmeticError("An active averaged primitive enters a hard height range")
    L=[abs(Q(float(c)))*spread.fields.lip(f) for f,c in zip(fs,raw)]
    return max((sum((b for b,D,r in zip(L,centers,radii) if b and sum((x-y)**2 for x,y in zip(C,D))<=(R+r)**2),Q()) for a,C,R in zip(L,centers,radii) if a),default=Q())


class Movie(former.Movie):
    def __init__(self,cfg,src,parent=None):
        self.parent=former.Movie(dict(cfg,positive_source_line_averages=[]),src,parent)
        self.ts=self.parent.ts;self.initial=self.parent.initial;self.clearance=self.parent.clearance
        self.axial={};self.bounds={}
        law=self.parent.parent.parent.parent
        for j,name in sorted(cfg['independent_positive_source_mixtures'].items()):
            j=int(j)
            target=law.parent.parent if j==3 else law.parent
            original=target.weights
            t=self.ts[j];live=original(t)
            D,alpha,b0=mixture.base_controls(src,j,live)
            with np.load(Path(src)/name) as d:
                if int(d['index'])!=j or float(d['time'])!=t:raise ArithmeticError("The later source mixture belongs to a different time")
                keys=[tuple(map(int,k)) for k in d['keys']];z=d['mix'].copy();b1=float(d['additional_height'])
                saved=d['columns'].tolist()
            rec,cols=mixture.setup(live,D,alpha,keys)
            if list(map(str,cols))!=saved or min(z)<0 or abs(b1)>.02:raise ValueError("Invalid positive source controls")
            for key in keys:
                if sum((Q(float(v)) for v,(s,g,_) in zip(z,cols) if key==(s,g)),Q())>1:raise ValueError("A convex source row sums to more than one")
            self.axial[j]=b1;self.parent.axial[j]=b0
            raw={id(f):co for jj,f,g,co,groups in target.stages if jj==j}
            plans={};bounds=[]
            for (srcfs,owners,_),(F,allowners,coeff,w,mods) in zip(live,rec):
                lookup={id(f):i for i,f in enumerate(srcfs)}
                mapping=np.array([lookup[id(getattr(f,'original',f))] for f in F],dtype=int)
                # A single correction is a convex combination of the original base
                # smoothing and two genuine line averages. A mute term contributes zero.
                weight=w.copy()
                for idx,direction in mods:weight+=z[idx]*direction
                if weight.min()<-1.e-13:raise ArithmeticError("Negative mixture coefficient")
                keep=np.r_[np.ones(len(srcfs),bool),weight[len(srcfs):]>0]
                flags=np.flatnonzero(keep);F=[F[i] for i in flags];mapping=mapping[flags];weight=weight[flags]
                newowners=np.r_[owners,np.arange(len(F)-len(srcfs))+int(owners.max())+1]
                bound=union_bound(srcfs,raw[id(srcfs)],F,mapping,weight)
                if bound>=1:raise ArithmeticError("Unresolved global ambient map")
                bounds.append(float(bound));plans[id(srcfs)]=(F,mapping,weight,newowners)
            self.bounds[j]=bounds
            def update(now,orig=original,definitions=plans,surface=target):
                live=orig(now)
                if not any(id(f) in definitions for f,_,_ in live):return live
                g=former.cap_gate(surface,now,self.clearance);answer=[]
                for fs,owners,co in live:
                    if id(fs) not in definitions or g==0:
                        answer.append((fs,owners,co));continue
                    F,mapping,w,groups=definitions[id(fs)]
                    a=g*w.copy();a[:len(fs)]+=1-g
                    answer.append((F,groups,co[mapping]*a))
                return answer
            target.weights=update


def main(cfg,src,out):
    start=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=Movie(pc,src)
    rows=[]
    for j in (3,8):
        with np.load(src/f'coupled-source-mixture-patch-{j}.npz') as d:
            uv=d['coordinate'];W=d['W'];K=d['K']
            ids=np.unique(np.r_[np.argmax(abs(K).max(axis=1)),np.linspace(0,len(uv)-1,51,dtype=int)])
            z=M.eval(M.ts[j],uv[ids,0],uv[ids,1],True)
            e=float(abs(full.base.core.pack(z)-W[:,ids]).max());dk=float(abs(z['K']-K[ids]).max())
            if max(e,dk)>4e-8:raise ArithmeticError(("Restored source mixture disagrees with the measured physical two-jet",j,e,dk))
            # Include nonanchor times where the inherited sources keep their original positive temporal profiles.
            zmid=M.eval((M.ts[j]+M.ts[j-1])/2,uv[ids[:5],0],uv[ids[:5],1],True)
            if not np.all(np.isfinite(full.base.core.pack(zmid))):raise ArithmeticError("Incomplete intermediate physical field")
            rows.append(dict(anchor=j,positions=len(ids),intermediate_points=5,W_error=e,K_error=dk,strongest_global_bound=max(M.bounds[j])))
    report=dict(seconds=time.perf_counter()-start,anchors=rows)
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_COMPLETE_SOURCE_MIXTURE',json.dumps(report),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
