"""Move the initial spindle and its later surfaces at real focal points while controlling the full initial displacement."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

import r939_continue_the_two_actual_registered_helicoidal_collars_through_wide_disjoint_spindle_strips_on_their_frozen_new_initial_metric as prior


dom,Jet,wide,screw=prior.dom,prior.Jet,prior.wide,prior.screw
repair=dom.material.repair
principal=repair.lib.md.core.prev.shape.principal
fraction=Fraction.from_float


def anchored(z,Y):
    P=Y[0,1:3].transpose(1,2,0)
    return {**z,'jets':Y,'G':dom.tr(P)@P,'whiten':screw.space.des.whiten(Y[0])}


def full(worlds,cfg):
    vals=[wide.geometry(z,cfg) for z in worlds]
    return vals,[max(v[k] for v in vals) for k in ('e','k','k0','ball')]


def locate(worlds,edge,cfg):
    pools=[[],[]]
    fixed=[0.,0.]
    for j,z in enumerate(worlds):
        for it,t in enumerate(z['times']):
            f=repair.frame(z,it,cfg)
            K=f['K']
            ids=np.argsort(abs(K).ravel())[-75:]
            for index in ids:
                i,d=divmod(int(index),2)
                k=float(K[i,d])
                s,u=float(z['s'][i]),float(z['u'][i])
                kind=int(it!=0)
                if abs(s)>=edge-.0004:
                    fixed[kind]=max(fixed[kind],abs(k))
                    continue
                v=f['V'][i,:,d]
                I=f['I'][i]
                ell=I@v
                n=f['N'][i]
                e=n*np.sign(k)*(-1)
                acc=z['jets'][it,3,i]*(v[0]**2)+2*z['jets'][it,4,i]*np.prod(v)+z['jets'][it,5,i]*(v[1]**2)
                if abs(float(acc@n)-k)>abs(float(acc@n)+k):e=-e
                e=np.trunc(e*(2**33))/(2**33)
                if sum(fraction(float(x))**2 for x in e)>1:raise ValueError('direction exceeds its unit bound')
                pools[kind].append((abs(k),dict(s=s,u=u,t=float(t),ell=ell.tolist(),normal=e.tolist(),
                    delta=max(0.,abs(k)-cfg['focal_aim']),witness=[j,it,i,d],signed_k=k)))
    chosen=[]
    for kind,pool in enumerate(pools):
        rows=[]
        for strength,v in sorted(pool,key=lambda a:-a[0]):
            if not v['delta']:break
            def near(a):
                du=abs((a['u']-v['u']+np.pi)%(2*np.pi)-np.pi)
                return abs(a['s']-v['s'])<.28 and du<.42 and abs(a['t']-v['t'])<.16
            if any(near(a) for a in rows):continue
            rows.append(v)
            if len(rows)>=cfg['focal_sites'][kind]:break
        chosen.append(rows)
    return chosen,fixed


def make_specs(chosen,edge,profile,budget):
    hs,hu,ht=profile
    specs=[[],[]]
    for kind,rows in enumerate(chosen):
        for w in rows:
            rw=min(hs,.96*(edge-abs(w['s'])))
            # h_u is a chord of the material unit circle, hence a single periodic angular support.
            uw=hu
            l0,l1=map(fraction,w['ell'])
            cap=Fraction(128,3125)*((l0*fraction(rw))**2+(l1*fraction(uw))**2)*fraction(w['delta'])
            spec={**w,'rw':rw,'uw':uw,'tw':ht if kind else max(.48,ht),'c0_bound':float(cap)}
            specs[kind].append(spec)
    bound=sum(Fraction(128,3125)*sum((fraction(float(l))*fraction(float(h)))**2 for l,h in zip(w['ell'],(w['rw'],w['uw'])))*fraction(w['delta']) for w in specs[0])
    shrink=min(Fraction(1),budget/max(bound,Fraction(1,10**60)))
    # Store a downward-rounded dyadic scalar before it enters the actual material functions.
    sh=float(shrink.numerator*2**40//shrink.denominator)/(2**40)
    return specs,sh,bound*fraction(sh)


def directions(z,specs,initial_scale):
    moves=[]
    for kind,rows in enumerate(specs):
        ans=np.zeros_like(z['jets'])
        for m in rows:
            ds=z['s']-m['s']
            du=z['u']-m['u']
            q=(ds/m['rw'])**2+(2*np.sin(du/2)/m['uw'])**2
            ids=np.flatnonzero(q<1)
            if not len(ids):continue
            s=Jet(ds[ids],1,0);u=Jet(du[ids],0,1)
            x=s*(1/m['rw']);y=(u*.5).sin()*(2/m['uw'])
            c=1-x*x-y*y
            ray=s*m['ell'][0]+u.sin()*m['ell'][1]
            scalar=.5*m['delta']*(initial_scale if not kind else 1.)*(c*c)*(c*c)*ray*ray
            space=scalar.a[:,:,None]*np.asarray(m['normal'])[None,None,:]
            for it,t in enumerate(z['times']):
                dt=(t-m['t'])/m['tw']
                if abs(dt)>=1:continue
                amp=(1-dt*dt)**4
                if kind:
                    ramp=min(1.,t/.065)
                    amp*=ramp**3*(10-15*ramp+6*ramp*ramp)
                ans[it][:,ids]+=amp*space
        moves.append(ans)
    return moves


def quick(worlds):
    e=k=k0=0.
    for z in worlds:
        for it,Y in enumerate(z['jets']):
            P=Y[1:3].transpose(1,2,0)@z['whiten']
            e=max(e,float(np.max(abs(np.linalg.eigvalsh(dom.tr(P)@P)-1))))
            K=principal(Y)[0]
            val=float(np.max(abs(K)))
            if not np.isfinite(val):raise ValueError('singular actual physical trial')
            k=max(k,val)
            if it==0:k0=max(k0,val)
    return [e,k,k0]


def update(worlds,moves,a,b):
    return [anchored(z,z['jets']+a*v[0]+b*v[1]) for z,v in zip(worlds,moves)]


def merit(v):
    return v[0]+.17*v[1]+.36*v[2]+2*v[3]


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    edge=donor.cap.pole-donor.cap.S*donor.verified-.1005
    worlds=[]
    for j in range(5):
        z=screw.space.des.arrays(f'registered/projected-initial-body-{j}.npz')
        with np.load(f'broad/wide-donor-field-1-{j}.npz') as f:field=f['delta']
        Y=z['jets']+.14*(z['s']<0)[None,None,:,None]*field
        worlds.append(anchored(z,Y))
    parents=[z['jets'][0,0].copy() for z in worlds]
    vals,base=full(worlds,cfg)
    if abs(base[0]-.20025615404)>2.e-8 or abs(base[1]-2.63999199328)>2.e-8:
        raise ValueError('the preceding nondominated south field was not restored')
    limit=Fraction(39,10000)
    spent=Fraction(0)
    report=dict(original=vals,steps=[],initial_move_limit=str(limit),edge=float(edge))
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    for step in range(cfg['focal_steps']):
        marks,hard=locate(worlds,edge,cfg)
        rec=dict(marks=marks,hard_maxima=hard,models=[],trials=[])
        report['steps'].append(rec);save()
        if not marks[0] and not marks[1]:break
        options=[];data=[]
        for j,profile in enumerate(cfg['focal_profiles']):
            specs,sh,cap=make_specs(marks,edge,profile,(limit-spent)/(cfg['focal_steps']-step))
            moves=[directions(z,specs,sh) for z in worlds]
            data.append((moves,cap))
            rec['models'].append(dict(specs=specs,profile=profile,initial_scale=sh,unit_bound=str(cap)))
            for a,b in cfg['focal_amplitudes']:
                result=quick(update(worlds,moves,a,b))
                options.append((result[0]+.17*result[1]+.36*result[2],j,a,b,result))
            save()
        opts=sorted(options,key=lambda v:v[0])
        chosen=opts[:4]
        for comp in (0,1,2):
            alt=min(opts,key=lambda v:v[-1][comp])
            if alt not in chosen:chosen.append(alt)
        # Include an actual initial-changing candidate, even when the local metric extrema tie exactly.
        cand=[v for v in opts if v[2]>0]
        if cand and cand[0] not in chosen:chosen.append(cand[0])
        rec['all_measured']=options;best=None
        for _,j,a,b,pred in chosen:
            new=update(worlds,data[j][0],a,b)
            vv,g=full(new,cfg)
            if max(abs(np.array(pred)-g[:3]))>2.e-7:
                raise ArithmeticError('full surface and local material readings differ')
            moved=max(np.linalg.norm(z['jets'][0,0]-y,axis=1).max() for z,y in zip(new,parents))
            upper=spent+fraction(a)*data[j][1]
            if upper>limit or moved>float(upper)+1e-10:
                raise ArithmeticError('the initial spatial displacement exceeded the rigorous scalar budget')
            rec['trials'].append(dict(profile=j,a=a,b=b,full=vv,peaks=g,initial_bound=str(upper),sampled_initial_move=float(moved)))
            eligible=(g[0]<=base[0]+.017 and g[3]<=base[3]+.005 and g[2]<=base[2]+.0002)
            if eligible and merit(g)<merit(base)-1.e-6 and (best is None or merit(g)<merit(best[0])):
                best=(g,new,upper,[j,a,b])
            save()
        print('ACTUAL_MOVING_INITIAL_FOCAL',step,json.dumps([(v['profile'],v['a'],v['b'],v['peaks']) for v in rec['trials']]),flush=True)
        if best is None:break
        base,worlds,spent,rec['selected']=best
        rec['accepted_peaks']=base
        rec['initial_bound']=str(spent)
        for j,z in enumerate(worlds):
            np.savez_compressed(out/f'moving-initial-focal-{j}.npz',**{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
        save()
    report['final']=base
    report['total_initial_bound']=str(spent)
    save()
    print('MOVING_INITIAL_FOCAL_FINAL',json.dumps(dict(peaks=base,bound=str(spent),steps=[v.get('selected') for v in report['steps']])),flush=True)

if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
