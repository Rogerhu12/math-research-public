"""Prepare a shared true angular atlas, evaluate four independent phases, and fit real latitude poses."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from acceleration import AccelerationGraph
from arc_lats import Arc
from pose_arc import Worlds,PH,RR,layer
from ribbon import forms,spin,jj
LAYOUTS=[('work',1,37,.217),('held',2,53,.439),('independent',3,79,.761)]
def recover(config):
    m=AccelerationGraph(json.loads(Path(config).read_text()));d=m.delta.copy()
    m.delta[1:]=d[1:]*np.array([1/8192,1/128,1/128,1/128,1/128]);m.tail[1:]=.020*m.W[1:]
    return m
def stations(m,order):
    g=np.polynomial.legendre.leggauss(order)[0]
    pts=[0.,m.X[-1]]
    for i in range(1,6):
        # Use the actual material seams and several independent interior nodes per genuine radial cell.
        B=np.unique([0.,m.delta[i],m.near[i],3*m.near[i],m.hr[i],m.tail[i],.12*m.W[i],.28*m.W[i],.5*m.W[i],.79*m.W[i],m.W[i]])
        pts.extend(m.X[i-1]+B);pts.extend((m.X[i-1]+B[:-1,None]+np.diff(B)[:,None]*(1+g)/2).ravel())
    return np.unique(pts)
def prepare(cfg,out):
    out.mkdir(exist_ok=True,parents=True);w=recover(cfg)
    for tag,n,nu,off in LAYOUTS:
        x=stations(w,n);u=2*np.pi*(np.arange(nu)+off)/nu;ac=Arc(w,x,96)
        xx,uu=np.meshgrid(x,u,indexing='ij');y=w.evaluate(xx,uu,0.,0.)
        np.savez_compressed(out/(tag+'-base.npz'),x=x,u=u,jets=y,coefficient=ac.a,offset=ac.offset,n=ac.n)
        print('SINGLE_POSITIVE_ATLAS',tag,len(x),nu,ac.min_density,float(abs(forms(y)[3]).max()),flush=True)
def phase(cfg,src,out,idx):
    out.mkdir(exist_ok=True,parents=True);w=recover(cfg);idx=int(idx);t=PH[idx]
    for tag,*_ in LAYOUTS:
        retained=out/(tag+f'-phase-{idx}.npz')
        if retained.is_file():
            with np.load(retained) as prior:
                r=prior['jets']
                if not np.isclose(float(prior['t']),t) or r.ndim!=3 or r.shape[1:]!=(6,3) or not np.all(np.isfinite(r)):
                    raise ArithmeticError('incompatible retained true phase')
            print('REUSED_COMPLETE_PHASE_LAYOUT',idx,tag,len(r),flush=True)
            continue
        f=np.load(next(src.rglob(tag+'-base.npz')));ac=Arc.__new__(Arc);ac.world=w;ac.x=f['x']
        ac.a=f['coefficient'];ac.offset=f['offset'];ac.n=int(f['n']);ac.du=2*np.pi/ac.n;ac.L=w.X[-1]
        ac.prefix=np.concatenate([np.zeros((len(ac.x),1,3)),np.cumsum(ac.a,axis=1)],axis=1)
        y=ac.field(f['u'],t,0.);P=y[:,1:3];gg=P@P.swapaxes(1,2);D=f['jets'][:,1:3];G=D@D.swapaxes(1,2)
        b=np.linalg.inv(np.linalg.cholesky(G));sp=np.linalg.eigvalsh(b@gg@b.swapaxes(1,2))
        np.savez_compressed(out/(tag+f'-phase-{idx}.npz'),t=t,jets=y,x=ac.x,u=f['u'],spec=sp)
        print('TRUE_REGISTERED_PHASE',idx,tag,len(y),float(abs(sp-1).max()),float(abs(forms(y)[3]).max()),flush=True)
def world(w,src,tag):
    W=Worlds.__new__(Worlds);base=np.load(next(src.rglob(tag+'-base.npz')))
    W.xs=base['x'];W.ang=base['u'];xx,uu=np.meshgrid(W.xs,W.ang,indexing='ij')
    W.shape=xx.shape;W.u=uu.ravel();W.x=xx.ravel()
    W.baseline=np.array([base['jets']]+[np.load(next(src.rglob(tag+f'-phase-{i}.npz')))['jets'] for i in range(1,5)])
    br=np.unique(np.r_[w.X,(w.X[:-1]+w.X[1:])/2])
    kn=np.r_[[0.]*5,br,[br[-1]]*5];b=BSpline(kn,np.eye(len(kn)-6)[:,3:-3],5)
    W.D=[b(W.x,nu=i) for i in range(3)];W.nb=W.D[0].shape[1]
    p,n=jj.hard(w.c,30,181);W.hard=[(spin(p,t),spin(n,t)) for t in PH];W.tabs=jj.meridians(w.c,119)
    return W
def metrics(rows):
    allrows=[v for l in rows for v in l]
    return [max(a['metric'] for a in allrows),max(a['curvature'] for a in allrows),
            min(min(p[0] for p in a['hard_and_self_signed_gaps']) for a in allrows),
            min(min(a['lower_static_envelopes']) for a in allrows)]
def fit(cfg,src,out):
    out.mkdir(exist_ok=True,parents=True);w=recover(cfg);ws=[world(w,src,k[0]) for k in LAYOUTS]
    layers=[];history=[]
    def read(cs):return [m.read(cs,True)[-1] for m in ws]
    rows=read(layers);first=rows;initial=metrics(rows)
    print('REGISTERED_FIVE_TRUE_WORLDS',json.dumps(initial),flush=True)
    for it in range(3):
        gg,kk,gp,ls=metrics(rows);lim=max(1/RR,kk)+2.e-9
        direction,status=ws[0].direction(layers,.018/(1+.15*it),lim)
        accepted=None
        if direction is not None:
            for step in (1.,.5,.25,.125,.0625,.015625,.00390625,.0009765625,.000244140625):
                cs=[*layers,step*direction]
                # Full pair audits are required only after passing the exact algebraic tensor/curvature tests.
                simple=[m.read(cs)[-1] for m in ws]
                high=max(a['metric'] for ll in simple for a in ll);kmax=max(a['curvature'] for ll in simple for a in ll)
                if high>=gg-1e-7 or kmax>lim+4e-9:continue
                r=read(cs);new=metrics(r)
                if new[2]<min(-1.e-8,gp)-1.e-8 or new[3]<min(-1.e-8,ls)-1.e-8:continue
                if accepted is None or new[0]<accepted[0][0]:accepted=new,step,r
        if accepted is None:history.append(dict(status=status,rejected=True));break
        info,step,rows=accepted;layers.append(step*direction);history.append(dict(step=step,metrics=info,status=status))
        print('TRUE_LATITUDE_REPAIR',json.dumps(history[-1]),flush=True)
    for m,(tag,*_) in zip(ws,LAYOUTS):
        np.savez_compressed(out/(tag+'-assembled-five.npz'),x=m.xs,u=m.ang,phases=PH,original=m.baseline,
                            actual=m.evaluate(layers),layers=np.array(layers))
    (out/'retained-five-registered-physical-layers.json').write_text(json.dumps(dict(first=first,final=rows,history=history,
        baseline_summaries=initial,final_summaries=metrics(rows),sphere_radius=RR),allow_nan=False))
    print('FINAL_REAL_POSES',metrics(rows),len(layers),flush=True)
if __name__=='__main__':
    mode=sys.argv[1];args=[Path(a) for a in sys.argv[2:]]
    if mode=='prepare':prepare(*args)
    elif mode=='fit':fit(*args)
    else:phase(*args[:-1],str(args[-1]))
