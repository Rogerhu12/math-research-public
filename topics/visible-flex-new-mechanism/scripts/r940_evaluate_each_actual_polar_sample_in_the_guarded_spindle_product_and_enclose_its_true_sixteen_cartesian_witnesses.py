"""Evaluate the actual finite product cutoff on every stored polar material latitude and bearing."""
from pathlib import Path
from fractions import Fraction as Q
import json
import math
import sys
import time
import numpy as np
from scipy.spatial import cKDTree
from flint import ctx
import r940_certify_the_open_spindle_control_gates_by_enclosing_the_entire_actual_hard_polar_disk_and_its_interior_test_points as net

old,ex=net.old,net.ex
unit=1<<38


def limits(q):
    l,h=old.pre.output_box(q)
    return np.array([math.floor(Q(x)*unit) for x in l],np.int64),np.array([math.ceil(Q(x)*unit) for x in h],np.int64)


def actual_disk(pose,alpha,na=192,nr=29):
    pi=old.prior.arb.pi();dots=[(2*pi*k/na).cos() for k in range(na)];sins=[(2*pi*k/na).sin() for k in range(na)]
    cross=[pose.beta[(j+1)%3]*pose.axis[(j+2)%3]-pose.beta[(j+2)%3]*pose.axis[(j+1)%3] for j in range(3)]
    lows=[];highs=[];cache={}
    for i in range(nr):
        theta=alpha*(1-ex(i)/nr);st,ct=theta.sin(),theta.cos()
        for k in range(na):
            idx=min(k%(na//2),(-k)%(na//2));key=i,idx
            if key not in cache:
                eta=(st*dots[idx]).asin()
                cache[key]=old.pre.elliptic(eta,pose.h,n=512)
            v=cache[key]
            if na//4<k<3*na//4:v=-v
            eta=(st*dots[k]).asin();phi=(st*sins[k]/ct).atan()/pose.h
            ce=eta.cos();ss=pose.S*pose.h
            p=[pose.S*v*pose.axis[l]+ss*ce*phi.sin()*cross[l]+ss*(ce*phi.cos()-1)*pose.beta[l] for l in range(3)]
            lo,hi=limits(p);lows.append(lo-1);highs.append(hi+1)
    lows.append(np.zeros(3,dtype=np.int64));highs.append(np.zeros(3,dtype=np.int64))
    return np.array(lows),np.array(highs)


def step(y):
    def endpoint(x):
        if x<=0:return ex(0)
        if x>=1:return ex(1)
        return old.pre.ease(x)
    return old.pre.hull(endpoint(y.lower()),endpoint(y.upper()))


def low(x):
    return math.floor(Q(old.pre.output_box([x])[0][0])*unit)


def high(x):
    return math.ceil(Q(old.pre.output_box([x])[1][0])*unit)


def tight_gate(f,plo,phi,cv,pad,stats):
    # The integer mesh controls the cheap interval bounding boxes. Exact Arb values are used
    # for every point surviving a separating coordinate; there is no floating nearest-neighbor decision.
    if f.mode<=2:
        rr=ex(f.r);a=rr+cv+pad;b=a+pad;cl,ch=limits(old.vec(f.C))
        lower=plo-ch;upper=phi-cl
        valid=np.all((lower<high(b))&(upper> -high(b)),axis=1);ids=np.flatnonzero(valid)
        if not len(ids):return ex(1)
        product=ex(1)
        for idx in ids:
            ranges=[old.pre.hull(ex(int(l))/unit,ex(int(h))/unit) for l,h in zip(lower[idx],upper[idx],strict=True)]
            d2=sum((v*v for v in ranges),ex(0))
            # Square intervals may extend below zero, but d2 is a Euclidean norm.
            if d2>=b*b:continue
            if d2<=a*a:return ex(0)
            product*=step((d2-a*a)/(b*b-a*a));stats['angular_distances_in_product']+=1
        return product
    z=ex(f.interval[1])+cv+pad;i=np.flatnonzero(plo[:,2]<high(z+pad))
    if not len(i):return ex(1)
    product=ex(1)
    for ix in i:
        q=old.pre.hull(ex(int(plo[ix,2]))/unit,ex(int(phi[ix,2]))/unit)
        if q<=z:return ex(0)
        if not q>=z+pad:product*=step((q-z)/pad);stats['sampled_heights_in_product']+=1
    return product


def table(stage,t,pose,counts):
    rr=stage.support.p.raw.right;alpha=ex(rr.alpha)
    dl,dh=actual_disk(pose,alpha);pole=list(pose.pole);v=[];changes=[];audit={}
    cap=super(type(stage),stage).hard(float(t.mid()))[0][29*192:]
    approx=(dl+dh)/(2*unit)+np.array([float(x.mid()) for x in pose.pole])
    tree=cKDTree(cap);d,idx=tree.query(approx)
    audit.update(source_material_cap_class=type(rr).__module__+'.'+type(rr).__name__,
        set_error=float(np.max(d)),pointwise_error=float(np.linalg.norm(approx-cap,axis=1).max()),
        bijective_distinct=int(len(np.unique(idx))),first_indices=idx[:8].tolist())
    if audit['set_error']>5.e-8 or audit['bijective_distinct']!=len(cap):
        return None,audit
    for l,m,r,co,op,fs in stage.closed_records:
        a=old.activation(t,l,m,r)
        if a==0:continue
        cv=ex(op['S'])*ex(op['cut'])/58+ex(op['S'])*abs(ex(op['cut']).sin())*old.pre.hull(ex(np.pi),old.prior.arb.pi())/192
        pad=ex(op['pad']);pl,ph=limits(pole);al=dl+pl;ah=dh+ph
        for f,k in zip(fs,co,strict=True):
            if k==0:continue
            gate=tight_gate(f,al,ah,cv,pad,counts)
            key='on' if gate==1 else 'off' if gate==0 else 'fractional';counts['gate_counts'][key]+=1
            if gate==0:continue
            strength=ex(k)*a*gate;e=old.vec(f.e)
            v.append((f.mode,old.vec(f.C),e,old.vec(f.v),ex(f.r),f.interval,strength,gate))
            if f.mode==3:
                if e[2]!=0:raise ArithmeticError('A cap translation gained a vertical component')
                pole=old.add(pole,old.scale(strength,e))
    exact=stage.applied(float(t.mid()))[1][0][29*192:];delta=np.array([float((p-b).mid()) for p,b in zip(pole,pose.pole,strict=True)])
    audit['finished_cap_evaluation_error']=float(np.max(np.linalg.norm((approx+delta)-exact[idx],axis=1)))
    return v,audit


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=176;pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text());M=old.pre.original.movie.Movie(pc,src)
    rows=json.loads((src/'actual-spindle-point-boxes-after-implicit-midpoint-flows-and-guarded-middle-frame-fields.json').read_text());res=[]
    for rec in rows:
        j=rec['index'];t=M.ts[j];_,chain,_=old.pre.original.map_nodes(M,j);stage=chain[18];pose=old.flow.translated_pose(chain,t)
        counts=dict(gate_counts=dict(on=0,off=0,fractional=0),angular_distances_in_product=0,sampled_heights_in_product=0,
            inactive_midpoint=0,genuine_midpoint_steps=0,directed_root_contractions=0,axis_operations=0,active_local_steps=0,
            active_closed_source=0,active_undecided_guard=0,genuine_possible_fractional_gates=0)
        v,audit=table(stage,ex(t),pose,counts);print('REGISTERED_TRUE_ANGULAR_GATE_AUDIT',json.dumps(dict(index=j,**audit)),flush=True)
        if v is None:
            res.append(dict(index=j,audit=audit,matching=False));continue
        if audit['finished_cap_evaluation_error']>5.e-7:raise ArithmeticError(('Cap center transfer diverged',j,audit))
        plans=old.before_cover(stage,pose,ex(t));pts=[]
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:nom=z['level_18_X']
        for entry in rec['points_by_original_material_seed']:
            b=entry['boxes'][-1];X=[old.pre.hull(ex(float.fromhex(a)),ex(float.fromhex(b))) for a,b in zip(b['lower'],b['upper'],strict=True)]
            X=old.flow.move(X,plans,pose,counts);X=net.move(X,v,counts)
            box=old.pre.record(X,nom[entry['id']]);box['level']=18;pts.append(dict(id=entry['id'],boxes=[box]))
        group=dict(index=j,time=t,levels=[18],matching=True,audit=audit,counts=counts,points_by_original_material_seed=pts,
            max_error=max(row['boxes'][0]['error_upper_display'] for row in pts))
        res.append(group);print('REGISTERED_TRUE_ANGULAR_GATE_POSITIONS',json.dumps({k:d for k,d in group.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'directed-spindle-witness-positions-after-the-actual-discrete-polar-product.json').write_text(json.dumps(res,allow_nan=False))
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,groups=[{k:v for k,v in r.items() if k!='points_by_original_material_seed'} for r in res])))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
