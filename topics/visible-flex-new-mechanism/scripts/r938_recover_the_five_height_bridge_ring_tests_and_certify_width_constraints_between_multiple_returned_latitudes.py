"""Use only stored Cartesian positions for common-metric width certificates and earlier hard rims."""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

import r938_verify_a_latitude_shape_obstruction_on_positive_width_cartesian_twojet_boxes as boxes

SCALE = 1 << 80
ANGLES = (0., math.pi / 2)
FIELDS = ('X', 'Xu', 'Xuu')


def ceilq(q):
    return -(-q.numerator // q.denominator)


def ceilroot(n):
    a = math.isqrt(n)
    return a + (a*a < n)


def rd(q):
    return q.numerator * SCALE // q.denominator


def ru(q):
    return ceilq(q * SCALE)


def fd(x):
    return Fraction.from_float(float(x))


def atlas_file(folder, ref):
    p = folder / ref['name']
    raw = p.read_bytes()
    if 'bytes' in ref and (len(raw) != ref['bytes'] or hashlib.sha256(raw).hexdigest() != ref['sha256']):
        raise ValueError(f'Archive member differs: {p}')
    return p, dict(name=p.name, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def save_record(p, data):
    p.write_text(json.dumps(data, allow_nan=False, separators=(',', ':')) + '\n')
    return dict(name=p.name, bytes=p.stat().st_size, sha256=hashlib.sha256(p.read_bytes()).hexdigest())


def integer_chord(a, b, delta, lower):
    dist = [abs(fd(x)-fd(y)) for x,y in zip(a,b,strict=True)]
    lengths = [max(0,d-2*delta) if lower else d+2*delta for d in dist]
    sq = sum(d*d for d in lengths) * SCALE**2
    sq = Fraction(sq)
    if lower:
        return math.isqrt(sq.numerator//sq.denominator)
    return ceilroot(ceilq(sq))


def asin_polynomial(x, n):
    total = Fraction(0)
    coeff = Fraction(1)
    power = x
    for j in range(n):
        total += coeff*power/(2*j+1)
        coeff *= Fraction(2*j+1,2*j+2)
        power *= x*x
    return total


def arc_upper(d, r):
    x = Fraction(d, SCALE)/(2*r)
    if x >= 1:
        return None
    if x <= Fraction(4,5):
        # asin x positive series. For all j>=n, binom(2j,j)/4^j<=1.
        n = 20
        top = asin_polynomial(x,n) + x**(2*n+1)/((2*n+1)*(1-x*x))
    else:
        # pi/2 = 8 atan(1/5) - 2 atan(1/239), rigorous alternating bounds.
        def atan_part(m,n):
            return sum(Fraction((-1)**j,(2*j+1)*m**(2*j+1)) for j in range(n))
        half_pi = 8*atan_part(5,11)-2*atan_part(239,4)
        sq=(1-x*x)*SCALE**2
        y=Fraction(math.isqrt(sq.numerator//sq.denominator),SCALE)
        top=half_pi-asin_polynomial(y,8)
    return ru(2*r*top)


def read_rings(folder, refs, cfg, fill_peaks=False):
    rings = {}
    peaks = []
    manifest = []
    for ig, item in enumerate(refs):
        p, actual = atlas_file(folder,item)
        manifest.append(actual)
        with np.load(p, allow_pickle=False) as f:
            t,u,theta=f['t'],f['source_u'],f['material_theta']
            X=f['X']
            if X.shape!=(len(t),len(u),3) or theta.shape!=X.shape[:2] or not np.all(np.isfinite(X)):
                raise ValueError('Invalid position or label array')
            rad=tuple((int(np.argmin(abs(np.angle(np.exp(1j*(u-a)))))), a) for a in ANGLES)
            J=f['source_jets']
            if J is not None and (J.shape!=(6,*X.shape) or np.max(abs(J[0]-X))>2e-12):
                raise ValueError('Source/physical position disagreement')
            for j,tj in enumerate(t):
                cur=rings.setdefault(float(tj),dict(x=[],origin=[],axes={},jets=None,peak=None))
                cur['x'].append(X[j])
                cur['origin'].extend((ig,j,k) for k in range(len(u)))
                for axis,(k,a) in enumerate(rad):
                    if max(abs(np.angle(np.exp(1j*(u[k]-a)))),abs(np.angle(np.exp(1j*(theta[j,k]-a))))) < 2e-13:
                        cur['axes'].setdefault(axis,(ig,j,k,X[j,k].copy()))
                X0,T,U,TT,TU,UU=J[:,j]
                N=np.cross(U,T);area=np.linalg.norm(N,axis=-1)
                if np.min(area)<=0:
                    raise ValueError('Singular stored regular layout')
                N=N/area[:,None]
                dot=lambda a,b:np.einsum('ij,ij->i',a,b)
                E,F,G=dot(T,T),dot(T,U),dot(U,U)
                l,m,n=dot(TT,N),dot(TU,N),dot(UU,N)
                mean=(G*l-2*F*m+E*n)/(2*area**2)
                gauss=(l*n-m*m)/area**2
                kabs=abs(mean)+np.sqrt(np.maximum(0.,mean*mean-gauss))
                ii=int(np.argmax(kabs))
                entry=(float(kabs[ii]),(ig,j,ii),float(u[ii]))
                if cur['peak'] is None or cur['peak'][0]<entry[0]:
                    cur['peak']=entry
                if ig==0:
                    cur['jets']=(u.copy(),J[:,j].copy())
            if fill_peaks:
                idx=set(np.argmin(abs(t-v)) for v in cfg['released_peaks'])
                XX,Xu,Xuu=X,f['Xu'],f['Xuu']
                for j in idx:
                    peaks.append((float(t[j]),ig,theta[j],np.stack([XX[j],Xu[j],Xuu[j]])))
    for q in rings.values():
        q['x']=np.concatenate(q['x'])
    return rings,manifest,peaks


def restore_checks(data,out,cfg):
    rows=[]
    for ti in sorted(set(min((r[0] for r in data),key=lambda t:abs(t-v)) for v in cfg['released_peaks'])):
        same=[r for r in data if r[0]==ti]
        ang=np.concatenate([r[2] for r in same])%(2*np.pi)
        order=np.argsort(ang)
        keep=np.r_[True,np.diff(ang[order])>1e-12]
        J=np.concatenate([r[3] for r in same],axis=1)[:,order[keep]]
        n=len(J[0])
        if n<24:
            raise ValueError(f'Incomplete set of returned points at {ti}')
        s=boxes.verify(*J,Fraction(7,25),cfg['large_box'],cfg['separations']+[n//8,n//4,n//2],24,28)
        ref=save_record(out/('restored-five-ring-box-'+str(len(rows))+'.json'),s)
        rows.append(dict(t=ti,count=n,status=s['status'],unresolved=s.get('unresolved'),file=ref))
    return rows


def nearest(sorted_values,x):
    return min(sorted_values,key=lambda y:abs(y-x))


def build_pairs(rings, selected):
    prepared={t:cKDTree(rings[t]['x']) for t in selected}
    edges=[]
    for j,tj in enumerate(selected):
        b=rings[tj]
        for i in range(j):
            a=rings[selected[i]]
            d,k=prepared[tj].query(a['x'],workers=1)
            n=int(np.argmin(d));m=int(k[n])
            common=sorted(a['axes'].keys() & b['axes'].keys())
            far=[(a['axes'][u],b['axes'][u],u) for u in common]
            edges.append((i,j,far,(a['origin'][n],a['x'][n],b['origin'][m],b['x'][m])))
    return edges


def certify_pairs(pairs,delta,radius):
    edges=[]
    for i,j,far,near in pairs:
        lower=0
        far_record=None
        for a,b,axis in far:
            val=integer_chord(a[3],b[3],delta,True)
            if val>lower or far_record is None:
                lower=val
                far_record=dict(axis=axis,left=list(a[:3]),right=list(b[:3]),x=a[3].tolist(),y=b[3].tolist())
        # Monotonicity gives lower zero even if no jointly registered axis.
        edges.append((i,j,lower,dict(kind='lower',H=lower,endpoint=far_record)))
        aa,x,bb,y=near
        dist=integer_chord(x,y,delta,False)
        f=arc_upper(dist,radius)
        if f is not None:
            edges.append((j,i,f,dict(kind='upper',F=f,d=dist,left=list(aa),right=list(bb),x=x.tolist(),y=y.tolist())))
    return edges


def find_cycle(n, edges, q):
    # Recording the predecessor edge, not only its source, keeps any parallel constraints distinct.
    weighted=[(a,b,val if k['kind']=='lower' else -ceilq(q*val)) for a,b,val,k in edges]
    dist=[0]*n
    pred=[None]*n
    for _ in range(n):
        changed=None
        for j,(a,b,v) in enumerate(weighted):
            if dist[b] < dist[a]+v:
                dist[b]=dist[a]+v
                pred[b]=j
                changed=b
        if changed is None:
            return None
    x=changed
    for _ in range(n):
        if pred[x] is None:
            raise ArithmeticError('Failed to reach a predecessor cycle')
        x=weighted[pred[x]][0]
    end=x
    cycle=[]
    while True:
        k=pred[x];cycle.append(k);x=weighted[k][0]
        if x==end:
            break
        if len(cycle)>n:
            raise ArithmeticError('Broken predecessor ring')
    cycle.reverse()
    if sum(weighted[k][2] for k in cycle)<=0:
        raise ArithmeticError('Selected predecessor cycle has no strict positive weight')
    return cycle


def width_bound(n,edges,ts):
    if not n:
        return dict(status='no sampled station in interval')
    q=Fraction(1)
    cycle=find_cycle(n,edges,q)
    if cycle is None:
        return dict(status='no positive cycle for outward bounds at q=1')
    best=cycle
    qlo=q
    qhi=None
    for _ in range(16):
        q*=2
        trial=find_cycle(n,edges,q)
        if trial is None:
            qhi=q
            break
        qlo=q;best=trial
    if qhi is not None:
        for _ in range(28):
            q=(qlo+qhi)/2
            trial=find_cycle(n,edges,q)
            if trial is None:
                qhi=q
            else:
                best=trial;qlo=q
    h=sum(edges[k][2] for k in best if edges[k][3]['kind']=='lower')
    f=sum(edges[k][2] for k in best if edges[k][3]['kind']=='upper')
    eps=Fraction(h*h-f*f,h*h+f*f) if f else Fraction(1)
    if eps<=0:
        raise ArithmeticError('Cycle gives no positive metric-error bound')
    cycle=[dict(start=ts[edges[k][0]],end=ts[edges[k][1]],**edges[k][3]) for k in best]
    return dict(status='positive exact cycle on the given position boxes',epsilon_lower=str(eps),
        display=float(eps),H=h,F=f,scale=SCALE,cycle=cycle)

def graph_bend(a,b,h):
    # Extremal possible mean transverse displacement for |dq/dx|<=K, q=T·e_perp.
    def displacement(K,sign):
        rows=[(sign,0.),(a,sign*K),(b+sign*K*h,-sign*K)]
        points=[0.,h]
        for i,(c,m) in enumerate(rows):
            for d,n in rows[:i]:
                if m!=n:
                    x=(c-d)/(n-m)
                    if 0<x<h:points.append(x)
        points=sorted(set(points));total=0.
        for x,y in zip(points[:-1],points[1:],strict=True):
            ch=min(rows,key=lambda row:sign*(row[0]+row[1]*(x+y)/2))
            q0,q1=np.clip(ch[0]+ch[1]*np.array([x,y]),-1.,1.)
            den=math.sqrt(max(0.,1-q0*q0))+math.sqrt(max(0.,1-q1*q1))
            if den==0:return math.copysign(math.inf,q0)
            total+=(y-x)*(q0+q1)/den
        return total
    def feasible(K):
        return abs(a-b)<=K*h and displacement(K,-1)<=0<=displacement(K,1)
    low=0.;high=max(1.,abs(a-b)/h)
    for _ in range(18):
        if feasible(high):break
        high*=2
    else:return None
    for _ in range(45):
        mid=(low+high)/2
        if feasible(mid):high=mid
        else:low=mid
    return [float(low),float(high)]


def curve(q,lam):
    u,J=q['jets']
    X,T,U,TT,TU,UU=J
    R=np.linalg.norm(X[:,:2],axis=1);z=X[:,2]
    if np.min(R)<=0:raise ValueError('Polar chart sampled at axis')
    eta=z/R**lam
    def transform(V):
        rad=(X[:,:2]*V[:,:2]).sum(1)/R
        phi=(X[:,0]*V[:,1]-X[:,1]*V[:,0])/R**2
        de=(V[:,2]-lam*z*rad/R)/R**lam
        return rad,phi,de
    rt,pt,et=transform(T);ru_,pu,eu=transform(U)
    jac=pu*et-pt*eu
    n=np.cross(U,T);n/=np.linalg.norm(n,axis=1)[:,None]
    phase=np.unwrap(np.arctan2(X[:,1],X[:,0]))
    axes=[]
    for a in ANGLES:
        k=int(np.argmin(abs(np.angle(np.exp(1j*(u-a))))))
        if abs(np.angle(np.exp(1j*(u[k]-a))))>2e-13:
            raise ValueError('Earlier-edge diagnostic needs both stored mirror samples')
        te=np.array([rt[k],T[k,2]])
        A=TT[k]
        # The absolute signed normal curvature is invariant under meridian reparametrization.
        km=float(np.dot(A,n[k])/np.dot(T[k],T[k]))
        axes.append((np.array([R[k],z[k]]),te/np.linalg.norm(te),km))
    return dict(phi=phase,eta=eta,phi_u=float(pu.min()),jac=float(jac.min()),
        n=n,X=X,axes=axes)


def inspect_starts(rings,cfg):
    radial=sorted(t for t,q in rings.items() if q['jets'] is not None)
    tR=nearest(radial,cfg['fixed_right'])
    right=curve(rings[tR],cfg['lambda'])
    ans=[]
    query=np.arange(1024)*2*math.pi/1024
    def eta_at(r):
        return np.interp(query,r['phi'],r['eta'],period=2*math.pi)
    re=eta_at(right)
    for ask in cfg['left_choices']:
        t=nearest(radial,ask)
        left=curve(rings[t],cfg['lambda'])
        if t>=tR:raise ValueError('Invalid left/right ordering')
        all_peak=max((q['peak'][0],s,q['peak'][1],q['peak'][2]) for s,q in rings.items()
                     if s<=t and q['peak'] is not None)
        route=[]
        for (a,ta,ka),(b,tb,kb) in zip(left['axes'],right['axes'],strict=True):
            h=float(np.linalg.norm(b-a));v=(b-a)/h;w=np.array([-v[1],v[0]])
            dots=[float(ta@v),float(tb@v)]
            route.append(dict(chord=h,tangent_projections=dots,actual_end_normal_bend=[ka,kb],
                chord_graph_K=graph_bend(float(ta@w),float(tb@w),h) if min(dots)>0 else None))
        x=left['X'][:,None,:]-right['X'][None,:,:]
        nn=left['n'][:,None,:]+right['n'][None,:,:]
        margin={}
        for rs in cfg['radii']:
            r=float(Fraction(rs));sides=[]
            for sign in (-1,1):
                e=np.linalg.norm(x+sign*r*nn,axis=-1)-2*r
                idx=np.unravel_index(e.argmin(),e.shape)
                sides.append(dict(value=float(e[idx]),indices=[int(j) for j in idx],sign=sign))
            margin[rs]=min(sides,key=lambda d:d['value'])
        ans.append(dict(requested=ask,t=t,t_right=tR,current_k_at_actual_left=rings[t]['peak'],
            max_k_on_retained_sample=all_peak,mirror=route,min_phi_u=[left['phi_u'],right['phi_u']],
            min_flow_jac=[left['jac'],right['jac']],minimum_interpolated_eta_gap=float(np.min(re-eta_at(left))),
            opposed_normal_ball_distance_minus_diameter=margin))
    return ans


def read_graph(rings,cfg,out,tag,save):
    radii=[Fraction(x) for x in cfg['radii']]
    if any(r<=0 for r in radii):raise ValueError('Nonpositive design reach')
    ts=sorted(t for t,v in rings.items() if set(v['axes'])=={0,1})
    if len(ts)<8:raise ValueError('Too few exactly identified mirror-containing layouts')
    # A separate, explicitly prescribed polar location can be used with either mirror.
    tip=cfg['top_pole_t'];point=np.asarray(cfg['top_pole_xyz'],dtype=float)
    if tip<=ts[-1]:raise ValueError('Prescribed polar latitude does not follow the regular circles')
    rings[tip]=dict(x=point[None,:],origin=[(-1,-1,0)],axes={a:(-1,-1,0,point) for a in (0,1)})
    ts.append(tip)
    targets=list(np.linspace(ts[0],ts[-1],cfg['stations']))
    targets+=cfg['left_choices']+cfg['released_peaks']+[cfg['fixed_right'],tip]
    selected=sorted(set(nearest(ts,x) for x in targets))
    intervals=[('full',0,tip),('fixed polar region',nearest(ts,cfg['fixed_right']),tip)]
    for start in cfg['left_choices']:
        b=nearest(ts,start)
        intervals.append(('retained up to '+str(start),0,b))
        intervals.append(('two fixed ends '+str(start),0,tip))
    pairs=build_pairs(rings,selected)
    result=[]
    for dx in cfg['position_boxes']:
        delta=Fraction(dx)
        if delta<0:raise ValueError('Negative position box')
        for rs,r in zip(cfg['radii'],radii,strict=True):
            edges=certify_pairs(pairs,delta,r)
            for name,a,b in intervals:
                if name.startswith('two fixed ends'):
                    t_left=nearest(ts,float(name.split()[-1]))
                    keep=[i for i,t in enumerate(selected) if t<=t_left or t>=nearest(ts,cfg['fixed_right'])]
                else:
                    keep=[i for i,t in enumerate(selected) if a<=t<=b]
                remap={i:j for j,i in enumerate(keep)}
                subset=[(remap[i],remap[j],val,k) for i,j,val,k in edges if i in remap and j in remap]
                stat=[selected[i] for i in keep]
                proof=width_bound(len(stat),subset,stat)
                record=dict(candidate=tag,interval=name,position_box=dx,reach_radius=rs,stations=stat,
                    hypothesis='Both identified axis positions and every listed near-chord point belong to their specified coordinate boxes on the indicated latitudes. The registered mirrors are common reference meridians. No interval enclosure of the numerical source is assumed.',**proof)
                file=save_record(out/('width-'+tag+'-'+str(len(result))+'.json'),record)
                result.append(dict(interval=name,position_box=dx,radius=rs,epsilon_lower=proof.get('epsilon_lower'),
                    display=proof.get('display'),cycle_edges=len(proof.get('cycle',[])),file=file))
            save(result)
    return result


def run(cfg,base,out,doc,save):
    for tag in cfg['objects']:
        pin=cfg[tag];folder=base/tag
        sp,_=atlas_file(folder,pin['summary'])
        _,state_meta=atlas_file(folder,pin['state'])
        summary=json.loads(sp.read_bytes())
        if tag=='new':
            if summary.get('status')!='partial' or summary.get('error')!="KeyError('files')" or summary.get('accepted_steps')!=2:
                raise ValueError('The two-step partial parent changed')
            if summary['state']!=state_meta or len(summary['stages'])!=2:
                raise ValueError('New final state differs')
        mats,manifest,peaks=read_rings(folder,pin['maps'],cfg,tag=='new')
        obj=dict(registered_members=manifest,state=state_meta,conditional_cycles=[])
        doc['objects'][tag]=obj;save()
        if tag=='new':
            obj['restored_five_box_checks']=restore_checks(peaks,out,cfg);save()
        obj['earlier_fixed_edges']=inspect_starts(mats,cfg);save()
        def write(rows):
            obj['conditional_cycles']=rows.copy();save()
        obj['conditional_cycles']=read_graph(mats,cfg,out,tag,write)
        del mats
        save()


def main():
    par=argparse.ArgumentParser()
    for k in ('config','input','out'):
        par.add_argument('--'+k,type=Path,required=True)
    opt=par.parse_args()
    out=opt.out;out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(opt.config.read_bytes());start=time.perf_counter_ns()
    rep=dict(status='entered',old_ODE=0,old_PDE=0,old_fits=0,old_LPs=0,objects={})
    def save():
        rep['science_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp'
        p.write_text(json.dumps(rep,allow_nan=False)+'\n')
        p.replace(out/'summary.json')
    save()
    try:
        run(cfg,opt.input,out,rep,save)
        rep['status']='complete';save()
    except Exception as e:
        rep.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
