"""Correct newly found physical focal peaks by compact directional quadratic fields on the actual material sphere."""
import numpy as np

from scipy.spatial import cKDTree


def product(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
        a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))


def compact(x):
    base=np.maximum(1-x*x,0.)
    return base**4,-8*x*base**3,8*base**2*(7*x*x-1)*(base>0)


def patch(row,t,s,u):
    s0,u0,t0,ws,wu,wt,d1,d2,nx,ny,nz,amp=row
    x=s-s0;y=np.angle(np.exp(1j*(u-u0)))
    time=compact((t-t0)/wt)[0]
    out=np.zeros((6,len(s),3))
    hit=np.flatnonzero((abs(x)<ws)&(abs(y)<wu))
    if not len(hit) or time==0:return out
    x=x[hit];y=y[hit]
    s0,s1,s2=compact(x/ws);u0,u1,u2=compact(y/wu)
    g=np.stack((s0*u0,s1*u0/ws,s0*u1/wu,s2*u0/ws**2,s1*u1/(ws*wu),s0*u2/wu**2))
    l=d1*x+d2*y;one=np.ones_like(l)
    h=np.stack((.5*l*l,l*d1,l*d2,one*d1*d1,one*d1*d2,one*d2*d2))
    out[:,hit]=amp*time*product(h,g)[:,:,None]*np.array([nx,ny,nz])
    return out


def nearest_peaks(layouts,core,target,spacing,limit):
    options=[];peak=0.;witness=None
    for il,L in enumerate(layouts):
        for it,f in enumerate(L.frames):
            ev,V,P,g,N=core.prev.shape.principal(f.j)
            order=np.argmax(abs(ev),axis=1);point=np.arange(len(order));k=ev[point,order]
            m=int(np.argmax(abs(k)));maxk=float(abs(k[m]))
            if maxk>peak:peak=maxk;witness=[il,it,float(f.t),m,float(f.s[m]),float(f.u[m]),float(k[m])]
            ids=np.argsort(abs(k))[-16:];ids=ids[abs(k[ids])>target]
            for i in ids:
                allowed=f.cfg['pole']-.62*f.cfg['scale']-abs(f.s[i])
                if allowed<=1e-6:continue
                d=g[i]@V[i,:,order[i]]
                options.append((float(abs(k[i])),float(f.s[i]),float(f.u[i]),f.t,d,N[i],float(k[i]),allowed))
    options.sort(key=lambda a:a[0],reverse=True);chosen=[]
    for a in options:
        if any(abs(a[1]-b[1])<spacing[0] and abs(np.angle(np.exp(1j*(a[2]-b[2]))))<spacing[1]
               and abs(a[3]-b[3])<spacing[2] for b in chosen):continue
        chosen.append(a)
        if len(chosen)>=limit:break
    rows=[]
    for ab,s,u,t,d,N,k,allowed in chosen:
        ws=min(spacing[0]*2.5,.85*allowed);wu=spacing[1]*2.5;wt=spacing[2]*2.5
        # Preserve the original actual centre frame whenever its high-curvature sample lies at a different time.
        if abs(t-.5)>1e-8:wt=min(wt,.92*abs(t-.5))
        amp=-np.sign(k)*(ab-target+.006)
        rows.append([s,u,t,ws,wu,wt,*d,*N,amp])
    return np.asarray(rows,dtype=float).reshape(-1,12),peak,witness


def change(f,rows):
    out=np.zeros_like(f.j)
    for row in rows:out+=patch(row,f.t,f.s,f.u)
    return out


def verify(layouts,core,deltas,alpha,r):
    readings=[]
    for L,ds in zip(layouts,deltas):
        eps=0.;K=0.;gap=-np.inf
        for f,d in zip(L.frames,ds):
            j=f.j+alpha*d
            eps=max(eps,float(core.fast_metric(j,f.K).max()))
            K=max(K,float(abs(core.prev.shape.principal(j)[0]).max()))
            gap=max(gap,float(core.prev.prev.pair_gap(j,f.po,f.no,r)))
        readings.append([eps,K,gap])
    return np.array(readings)


def repair(layouts,core,cfg,out,report,save):
    steps=[];initial=max(f.eps for L in layouts for f in L.frames)
    for it in range(cfg['repair_steps']):
        radii=cfg['repair_widths'][it%len(cfg['repair_widths'])]
        rows,peak,at=nearest_peaks(layouts,core,cfg['repair_target'],radii,cfg['repair_centers'])
        rec=dict(index=it,worst=peak,at=at,centers=rows.tolist(),trials=[])
        report['repairs'].append(rec);save()
        if peak<cfg['k_accept']-.0003 or not len(rows):break
        ds=[[change(f,rows) for f in L.frames] for L in layouts]
        accepted=False
        for alpha in (1.,.65,.40,.25,.15,.08):
            reads=verify(layouts,core,ds,alpha,cfg['radius'])
            val=reads.max(axis=0)
            rr=dict(amplitude=alpha,worst=val.tolist(),per_layout=reads.tolist())
            rec['trials'].append(rr);save()
            if val[0]>initial+cfg['repair_g_allow'] or val[1]>=peak-.000045 or val[2]>0:continue
            actual=rows.copy();actual[:,-1]*=alpha;steps.extend(actual.tolist())
            for L,dd in zip(layouts,ds):
                for f,d in zip(L.frames,dd):
                    if np.any(d):f.j=f.j+alpha*d;f.update()
            rr['accepted']=True;accepted=True;break
        print('TRUE_LOCAL_FOCAL_REPAIR',it,at,len(rows),rec['trials'][-1]['worst'],accepted,flush=True)
        if steps:np.savez_compressed(out/'accepted-physical-focal-corrections.npz',rows=np.asarray(steps))
    return np.asarray(steps,dtype=float).reshape(-1,12)


def endpoint_bound(rows,t):
    from flint import arb
    movement=arb(0)
    for s,u,tc,ws,wu,wt,d1,d2,nx,ny,nz,amp in rows:
        z=(arb(t)-arb(float(tc)))/arb(float(wt))
        if abs(z)>=1:continue
        tw=(1-z*z)**4
        # For |v|<=1, v^2(1-v^2)^4 <= (1/5)(4/5)^4. Cauchy bounds the mixed linear form.
        norm=(arb(float(nx))**2+arb(float(ny))**2+arb(float(nz))**2).sqrt()
        movement+=tw*abs(arb(float(amp)))*norm*(arb(float(d1))*arb(float(ws)))**2*(arb(4)/5)**4/5
        movement+=tw*abs(arb(float(amp)))*norm*(arb(float(d2))*arb(float(wu)))**2*(arb(4)/5)**4/5
    return movement.upper()
