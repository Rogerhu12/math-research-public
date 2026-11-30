"""Follow the real fixed-frequency shoulder/regular-cap branch in amplitude and measure all three shoulder metric components."""
import argparse,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from regular_cap_darboux import digest,write,METRIC

SOFT=Path(__file__).resolve().parents[2]/"geometry_605683e0_cone/soft_turns"
sys.path.insert(0,str(SOFT))
from regular_joint import solve_step
from audit import jets,read_field

def profile(src,packet,out):
    meta,obj,f,sol=read_field(src,packet)
    if meta['cap_metric_sha256']!=METRIC or not meta['fixed']:raise ValueError('Different physical cap or unfrozen physical meridian')
    N=1024
    s=np.unique(np.r_[sol.x,(sol.x[1:]+sol.x[:-1])/2,np.linspace(sol.x[0],sol.x[-1],257)])
    best=[(-1,None) for _ in range(4)]
    basis=f.basis(N)
    for start in range(0,len(s),4):
        ss=s[start:start+4];_,Xs,Xt,*_=jets(obj,f,sol,ss,np.zeros(len(ss)),N,basis)
        r,rs,rss=f.profile(ss);T=Xt/r[:,None,None]
        dot=lambda p,q:np.sum(p*q,axis=2)
        E=dot(Xs,Xs)-1;F=dot(Xs,T);G=dot(T,T)-1
        op=(abs(E+G)+np.hypot(E-G,2*F))/2
        for k,V in enumerate((abs(E),abs(F),abs(G),op)):
            i,j=np.unravel_index(V.argmax(),V.shape)
            if V[i,j]<=best[k][0]:continue
            theta=np.asarray(f.geo(ss[i:i+1],N)["theta"][0],dtype=float)
            uh=2*np.pi*np.arange(N)/N
            assert abs(theta[0])<1e-10 and min(np.diff(theta))>0
            ring=[]
            for comp in (E[i],F[i],G[i]):
                v=np.interp(uh,np.r_[theta,2*np.pi],np.r_[comp,comp[0]])
                co=2*abs(np.fft.rfft(v))/N;co[0]/=2
                ii=np.argsort(-co)[:8]
                ring.append(dict(max=float(max(abs(comp))),leading_uniform_material_angle_coefficients=[[int(j),float(co[j])] for j in ii]))
            best[k]=(float(V[i,j]),dict(s=float(ss[i]),r=float(r[i]),rs=float(rs[i]),rss=float(rss[i]),
                computational_angle=float(uh[j]),material_angle=float(theta[j]),components=[float(z[i,j]) for z in (E,F,G)],physical_ring=ring))
    output=dict(source=digest(packet/'physical.npz'),modes=obj.M,peak=meta['peak'],q=meta['actual_primary'],angular=N,radial=len(s),
        components={name:dict(max_sample=x,where=y) for name,(x,y) in zip(('E','F','G','op'),best)})
    write(out,output)
    print('TRUE-GEOMETRY',json.dumps(output),flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','seed','old','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();work=a.out;work.mkdir()
    seed=json.loads((a.seed/'summary.json').read_text());old=json.loads((a.old/'summary.json').read_text())
    assert seed['raw_sha256']=='373ffa858e7abb72fd1e687fa3fde49ff81574a78847d33cb5e1406b76f434c1' and seed['modes']==14 and seed['fixed']
    assert old['raw_sha256']=='e5da002c444d8c641fec536100a8aa43703dbec268f5aad24898a521bf9e7166' and old['modes']==11 and old['peak']==.5570866179093914
    assert seed['turn_caps']==old['turn_caps']==[1.95,1.8] and old['cap_metric_sha256']==seed['cap_metric_sha256']==METRIC
    for packet,label in ((a.old,'q145'),(a.seed,'q120')):
        profile(a.source,packet,work/(label+'-complete-metric.json'))
    prior=a.seed;q=seed['actual_primary'];step=.005;maximum=.155;has_lock=False
    for i in range(1,60):
        if q>=maximum-1e-12:break
        goal=min(q+step,maximum)
        if q<.145-1e-12:goal=min(goal,.145)
        dest=work/f'design-{i:03d}';last=json.loads((prior/'summary.json').read_text())
        args=SimpleNamespace(source=a.source,out=dest,freeze=None,restart=prior,q=goal,
            modes=14,cap_modes=48,radial=24,tol=2e-7,max_nodes=1700,linear_peak=last['peak'],turn_caps=last['turn_caps'])
        try:
            solve_step(args,design=True)
        except (ValueError,RuntimeError,FloatingPointError,np.linalg.LinAlgError) as e:
            dest.mkdir(exist_ok=True);write(dest/'failure.json',dict(goal=goal,source=digest(prior/'state.npz'),error=repr(e)))
            print('Q-DESIGN-STOP',goal,repr(e),flush=True);step/=2
            if step<.00008:break
            continue
        meta=json.loads((dest/'summary.json').read_text())
        assert meta['solver_success'] and not meta['fixed'] and abs(meta['actual_primary']-goal)<1e-12
        if not has_lock and goal>=.145-1e-12:
            lock=work/'frozen-q145'
            try:
                args2=SimpleNamespace(source=a.source,out=lock,freeze=a.old,restart=dest,
                    modes=14,cap_modes=48,radial=24,tol=2e-7,max_nodes=2300)
                solve_step(args2)
                lockmeta=json.loads((lock/'summary.json').read_text())
                assert lockmeta['fixed'] and lockmeta['peak']==old['peak']
                profile(a.source,lock,work/'q145-new-complete-metric.json')
            except (ValueError,RuntimeError,FloatingPointError,np.linalg.LinAlgError) as e:
                lock.mkdir(exist_ok=True);write(lock/'failure.json',dict(source=meta['raw_sha256'],error=repr(e)))
            has_lock=True
        prior=dest;q=goal;step=min(.005,step*1.4)
    write(work/'design-return.json',dict(last_accepted_q=q,last_sha=digest(prior/'state.npz'),target=maximum,
        actual_frozen_q145_exists=(work/'frozen-q145'/'accepted-ready').exists(),
        originally_frozen_seed_peak=seed['peak'],angles_and_radial_degrees=[14,48,24],
        scope='Design continuation pays a different meridian at each q; only the q145 lock freezes the preexisting physical meridian.'))
if __name__=="__main__":main()
