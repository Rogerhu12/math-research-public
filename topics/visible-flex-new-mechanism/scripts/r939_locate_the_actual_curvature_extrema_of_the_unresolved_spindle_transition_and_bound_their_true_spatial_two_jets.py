"""Locate actual transition maxima and give outward curvature intervals at their exact material parameters."""
import json, math, sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from flint import arb, ctx
from scipy.optimize import minimize

import r939_enclose_the_entire_moving_cap_and_fourier_difference_in_three_coordinates_in_both_spindle_transition_belts as mixed
import r939_change_the_true_offgrid_principal_bending_and_both_angular_and_radial_labels_of_the_complete_explicit_spindle_sphere as src

a=mixed.a
rim=mixed.rim
ref=mixed.ref


def weights(n,x):
    return [math.comb(n,j)*x**j*(1-x)**(n-j) for j in range(n+1)]


def values(table,x):
    w=weights(len(table)-1,x)
    return [sum(v*a.av(q) for v,q in zip(w,col)) for col in table.T]


def kernel(raw,err,tw,sw,u,p):
    m=raw.shape[-3]
    trig=[(u*k+p*arb.pi()/2) for k in range(m)]
    cs,ss=[x.cos() for x in trig],[-x.sin() for x in trig]
    # The central values use exact coefficients of the cached integer atlas.
    # The per-coefficient error passes through positive Bernstein weights of sum one.
    out=[]
    for dim in range(3):
        value=arb(0);error=arb(0)
        for k in range(m):
            for real,w in enumerate((cs[k],ss[k])):
                coef=sum(v*sum(y*int(j) for y,j in zip(sw,col)) for v,col in zip(tw,raw[:,:,k,dim,real]))
                value+=w*(k**p)*coef
                error+=abs(w)*(k**p)*int(err[k,dim,real])
        out.append((value+mixed.normbox(error))/a.Q)
    return mixed.vec(out)


def bounded(z,raw,er,indices,pose,cor,cw,t,s,u,radii,side):
    dt,ds,du=map(a.frac,radii)
    t,s,u=map(a.frac,(t,s,u))
    times=list(map(a.frac,z['times']));grid=list(map(a.frac,z['s']))
    st,se=max(F(0),t-dt),min(F(1),t+dt)
    sl,sr=s-ds,s+ds;ul,ur=u-du,u+du
    full=[]
    S,pole,inner,outer=[a.frac(z[k]) for k in ('S','pole','inner','outer')]
    core_limit=side*(pole-outer*S);rim_limit=side*(pole-inner*S)
    # Remain in the analytic blend and let split source knot boxes share their closed boundary.
    sl=max(sl,min(core_limit,rim_limit));sr=min(sr,max(core_limit,rim_limit))
    if sl>sr:return None
    for ep,(ta,tb) in enumerate(zip(times[:-1],times[1:])):
        if tb<st or se<ta:continue
        tl,th=max(st,ta),min(se,tb)
        tvalue=rim.box((tl-ta)/(tb-ta),(th-ta)/(tb-ta))
        center,quat,params=pose
        h,k,yaw=values(params[ep],tvalue)
        R=rim.rotation(values(quat[ep],tvalue),k+yaw)
        tpose=(h,k,R,arb(0),arb(0),mixed.vec([arb(0)]*3))
        tw=weights(3,tvalue)
        for i,j in enumerate(indices):
            sa,sb=grid[j:j+2]
            if sb<sl or sr<sa:continue
            l,rr=max(sl,sa),min(sr,sb);svalue=rim.box((l-sa)/(sb-sa),(rr-sa)/(sb-sa))
            theta=(a.av(pole)-side*rim.box(l,rr))/a.av(S);angle=rim.box(ul,ur)
            caps,_=mixed.cap(tpose,a.av(S),theta,angle,side,80,True)
            cp=mixed.cap(tpose,a.av(S),theta,angle,side,80,False)
            qt=[f[ep,:,i].copy() for f in raw]
            ee=[e.copy() for e in er]
            cc=np.asarray([int(v*a.Q) for v in center[ep].flat],np.int64).reshape(4,3)
            qt[0][:,:,0,:,0]-=cc[:,None,:];ee[0][0,:,0]+=1
            rows=[kernel(qt[m],ee[m],tw,weights(5-m,svalue),angle,order)
                  for m,order in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
            D=[v-w for v,w in zip(rows,[cp,*caps])]
            x=(theta-a.av(inner))/a.av(outer-inner);dx=-side/a.av(S*(outer-inner))
            wt=x**3*(10-15*x+6*x**2);ws=30*x**2*(1-x)**2*dx
            wss=60*x*(1-x)*(1-2*x)*dx**2
            jet=[caps[0]+wt*D[1]+ws*D[0],caps[1]+wt*D[2],
                 caps[2]+wt*D[3]+2*ws*D[1]+wss*D[0],caps[3]+wt*D[4]+ws*D[2],
                 caps[4]+wt*D[5]]
            J=[tuple(v[0,None,:] for v in mixed.arbs_to_box([row])) for row in jet]
            for row,amp in zip(cor,cw):
                if not amp:continue
                aa=angle-a.av(a.frac(row[1]))
                si=mixed.limits(aa.sin());co=mixed.limits(aa.cos())
                corr=ref.bump(ref.exact_box(tl,th),ref.exact_box(l,rr),
                              (tuple(np.asarray([v]) for v in si),tuple(np.asarray([v]) for v in co)),row)
                if corr is not None:J=[mixed.c.add(v,ref.add_vector(w,row[8:11],amp)) for v,w in zip(J,corr)]
            P,U,ss,su,uu=[mixed.boxvec(q,0) for q in J]
            norm=np.cross(P,U);N=norm/sum(v**2 for v in norm).sqrt()
            dot=lambda g,h:sum(x*y for x,y in zip(g,h))
            E,H,G=dot(P,P),dot(P,U),dot(U,U)
            e,f,g=dot(N,ss),dot(N,su),dot(N,uu)
            det=E*G-H**2
            if not (E>0 and det>0):return None
            disc=(e*G+E*g-2*f*H)**2-4*det*(e*g-f**2)
            if disc.upper()<0:raise ArithmeticError('unphysical negative principal discriminant')
            d=disc.sqrt() if disc>0 else arb(0).union(disc.upper().sqrt())
            kk=[(e*G+E*g-2*f*H+w*d)/(2*det) for w in (-1,1)]
            q=[abs(k) for k in kk]
            lo=max(float(v.lower()) for v in q);hi=max(float(v.upper()) for v in q)
            full.append((np.nextafter(lo,-np.inf),np.nextafter(hi,np.inf)))
    if not full:return None
    return [min(x[0] for x in full),max(x[1] for x in full)]


def run(cfg,out):
    ctx.prec=144
    src.mod.native.fit.f.wide.setup(.048)
    z=np.load('input/movie-0.npz')
    X=src.shape.base.Movie.load('input/movie-0.npz')
    with np.load('repaired/normal-fields.npz') as a0:rows=a0['rows'];cw=a0['coefficients']
    with np.load('atlas/time-radial-fourier-enclosures.npz') as a0:
        raw=[a0[f'field_{j}'] for j in range(3)]
        er=[a0[f'error_{j}'] for j in range(3)];ix=a0['radial_indices']
    temp=a.spline_controls(z['times'])
    poses=[tuple(temp@a.fractions(z[f'{k}_{side}']) for k in ['C','quat','h_phase_yaw']) for side in (0,1)]
    report=dict(source=47495688726,source_area='both true remaining mixed transition belts',sides=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    for side,extra in [(-1,.006900),(1,.006425)]:
        lower=X.inner+extra;upper=X.outer
        theta=np.linspace(lower,upper,cfg['meridional'])
        u=np.arange(cfg['angles'])*2*np.pi/cfg['angles']
        tgrid=np.linspace(0,1,cfg['times'])
        ss=side*(X.pole-X.S*theta);ss0,uu=np.meshgrid(ss,u,indexing='ij')
        peaks=[]
        for it,t in enumerate(tgrid):
            j=X.read(t,ss,u).reshape(6,-1,3)
            J=src.shape.apply(j,t,ss0.ravel(),uu.ravel(),rows,cw)
            ev=np.abs(src.shape.principal(J)[0]).max(axis=1)
            for i in np.argsort(ev)[-3:]:peaks.append((float(ev[i]),float(t),float(ss0.flat[i]),float(uu.flat[i])))
        peaks.sort(reverse=True)
        chosen=[]
        for val,t,s,u0 in peaks:
            if any(abs(t-r[1])<.12 and abs(s-r[2])<.035 and abs(np.angle(np.exp(1j*(u0-r[3]))))<.18 for r in chosen):continue
            chosen.append((val,t,s,u0))
            if len(chosen)>=cfg['local_searches']:break
        rec=dict(side=side,grid_max=peaks[0],points=len(ss0.ravel())*len(tgrid),refined=[])
        report['sides'].append(rec);save()
        def value(g):
            t,s,u0=map(float,g)
            j=X.read(t,np.array([s]),np.array([u0])).reshape(6,1,3)
            j=src.shape.apply(j,t,np.array([s]),np.array([u0]),rows,cw)
            return float(abs(src.shape.principal(j)[0]).max())
        for _,t,s,u0 in chosen:
            lower_s,upper_s=sorted([float(ss[0]),float(ss[-1])])
            fit=minimize(lambda x:-value(x),[t,s,u0],method='Nelder-Mead',
                         bounds=[(0.,1.),(lower_s+1e-10,upper_s-1e-10),(u0-.28,u0+.28)],
                         options=dict(maxiter=110,xatol=1e-8,fatol=1e-9))
            t1,s1,u1=map(float,fit.x)
            reads=[]
            for radius in cfg['local_radii']:
                rad=(radius*.8,radius,radius*2)
                bounds=bounded(z,raw,er,ix,poses[(side+1)//2],rows,cw,t1,s1,u1,rad,side)
                reads.append([list(rad),bounds])
            rec['refined'].append(dict(time=t1,s=s1,u=u1,physical=value(fit.x),evaluations=int(fit.nfev),directed=reads))
            save()
        print('PHYSICAL_MIXED_EXTREMUM',json.dumps(rec),flush=True)
    save()


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
