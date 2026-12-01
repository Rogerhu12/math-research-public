"""Locate the first possible positive Gaussian threshold crossing on a literal jet ray."""
from fractions import Fraction as Q
from math import comb


def add(a,b,sign=1):
    return [(a[i] if i<len(a) else 0)+sign*(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]


def product(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c


def dot(x,y):
    s=[0]
    for a,b in zip(x,y,strict=True):s=add(s,product(a,b))
    return s


def gaussian_data(parent,step,cutoff):
    """The sign agrees with K-cutoff whenever the two tangent vectors have rank two."""
    poly=lambda i:[[Q.from_float(float(parent[i][j])),Q.from_float(float(step[i][j]))] for j in range(3)]
    v,u,a,m,d=map(poly,(1,2,3,4,5))
    cross=[add(product(v[(i+1)%3],u[(i+2)%3]),product(v[(i+2)%3],u[(i+1)%3]),-1)
           for i in range(3)]
    area2=dot(cross,cross)
    l,b,n=dot(cross,a),dot(cross,m),dot(cross,d)
    return add(add(product(l,n),product(b,b),-1),
               [Q.from_float(float(cutoff))*k for k in product(area2,area2)],-1),area2


def gaussian_polynomial(parent,step,cutoff):
    return gaussian_data(parent,step,cutoff)[0]


def bernstein(poly,end):
    n=len(poly)-1
    return [sum(poly[j]*end**j*Q(comb(k,j),comb(n,j)) for j in range(k+1))
            for k in range(n+1)]


def half(controls):
    levels=[controls]
    while len(levels[-1])>1:
        previous=levels[-1]
        levels.append([(a+b)/2 for a,b in zip(previous,previous[1:])])
    return [z[0] for z in levels],[z[-1] for z in reversed(levels)]


def before_first(parent,step,last,cutoff=1e-10,depth=36):
    """Return the certified nonpositive prefix for the observed affine jet ray."""
    end=Q.from_float(float(last))
    if end<=0 or depth<0:raise ValueError('positive ray length and nonnegative depth required')
    coeff=gaussian_polynomial(parent,step,cutoff)
    controls=bernstein(coeff,end)
    def walk(b,l,r,n):
        if max(b)<=0:return r
        if min(b)>0 or n==0:return l
        left,right=half(b);mid=(l+r)/2
        old=walk(left,l,mid,n-1)
        return walk(right,mid,r,n-1) if old==mid else old
    return walk(controls,Q(0),end,depth)


def value(coeff,x):
    out=Q(0)
    for v in reversed(coeff):out=out*x+v
    return out


def probe(C,mean,path,fraction,extend=None,physical_geometry=None,ceiling=None):
    import argparse
    import hashlib
    from pathlib import Path
    import numpy as np
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for k in ('parent','shoulder','warm'):p.add_argument('--'+k,required=True,type=Path)
    for k in ('spans','modes','time-degree','radial','angles','phases','exchange-radial','exchange-angles','exchange-phases'):
        p.add_argument('--'+k,required=True,type=int)
    p.add_argument('--out',type=Path,required=True)
    for k,v in [('material-floor',.1848),('material-headroom',.00003),('diameter-search',3.694),('curvature-search',2.704),('offset-search',1.8)]:
        p.add_argument('--'+k,type=float,default=v)
    a,_=p.parse_known_args()
    space=C.R.Space(a.shoulder,a.parent,a.spans,a.modes,a.time_degree)
    for k in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):
        setattr(space,k,getattr(a,k))
    c=C.R.load_field(a.warm,space,True)
    with np.load(path,allow_pickle=False) as saved:
        d=saved['direction'].reshape(c.shape);signature=str(saved['grid_sha'])
        if str(saved['base'])!=C.R.sha(c) or str(saved['direction_sha'])!=C.R.sha(d):
            raise ValueError('foreign initial field or physical direction')
    spec=[(a.radial,a.angles,a.phases,.5),(a.radial+5,a.angles+13,a.phases+2,.231),
          (a.radial+11,a.angles+25,a.phases+4,.137),(a.exchange_radial,a.exchange_angles,a.exchange_phases,.137)]
    grids=[C.R.B.Grid(space,i,j,k,off,'initial-birth-'+str(s)) for s,(i,j,k,off) in enumerate(spec)]
    if mean.grid_signature(grids)!=signature:raise ValueError('material grid changed')
    if not 0<float(fraction)<=1:raise ValueError('invalid ray endpoint')
    end=Q.from_float(float(fraction));test=c+float(end)*d
    prefixes=[]
    for ig,g in enumerate(grids):
        sa,_,old=g.cone_debts(c,True); sb,debt,new=g.cone_debts(test,True)
        ix=tuple(np.unravel_index(np.argmax(debt),debt.shape));ih,ir,iu=ix
        at=ir,iu
        if old['mask'][at] or not new['mask'][at]:
            C.R.emit('actual-maximum-has-no-new-initial-mask',grid=ig,later_debt=float(debt[ix]));continue
        with g.slice(0):
            jets=np.array([g.base[0,ir,iu,j].copy()+g.apply(c,j)[0,ir,iu] for j in range(6)])
            delta=np.array([g.apply(d,j)[0,ir,iu] for j in range(6)])
        cutoff=sa['gaussian_search_minimum']
        poly,area2=gaussian_data(jets,delta,cutoff)
        det_lower=min(bernstein(area2,end))
        det_units=(det_lower*2**40).__floor__()
        if det_units<=0:raise ArithmeticError('positive tangent area on the examined ray is unverified')
        a0,a1=value(poly,Q(0)),value(poly,end)
        if a0>=0 or a1<=0:
            C.R.emit('literal-ray-and-observed-endpoint-signs-disagree',grid=ig,signs=[int(a0>0),int(a1>0)]);continue
        left=before_first(jets,delta,float(end),cutoff,40)
        right=min(end,left+end/Q(2**40))
        if value(poly,right)<=0:
            right=end
        assert value(poly,left)<=0 and value(poly,right)>0
        prefixes.append(left)
        chart,x=g.labels[ir]
        C.R.emit('certified-first-gaussian-birth-on-actual-literal-jet-ray',grid=ig,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 field=C.R.sha(c),direction=C.R.sha(d),angular_radial_time_grid=signature,parent_six_sha=C.R.sha(jets),
                 direction_six_sha=C.R.sha(delta),point=[int(chart),float(x),float(g.u[iu])],
                 later_phase=float(g.h[ih]),cutoff=float(cutoff),old_K=float(old['gaussian'][at]),tested_K=float(new['gaussian'][at]),
                 old_peak=sa['coorientation_max_debt'],rejected_peak=sb['coorientation_max_debt'],
                 no_positive_before=[left.numerator,left.denominator],positive_at=[right.numerator,right.denominator],
                 right_minus_left=float(right-left),positive_tangent_area_squared_lower_units=det_units,area_squared_denominator=2**40,
                 exact_polynomial_degree=len(poly)-1,observed_fraction=float(end),
                 all_material_coordinates_certified=False)

    if extend is None:return
    last_path,last_fraction=extend
    last=Q.from_float(float(last_fraction))
    actual=C.R.load_field(Path(last_path),space,True)
    if not (0<last<end) or not np.array_equal(actual,c+float(last)*d):
        raise ValueError('stored nonlinear parent is not on the same actual ray')
    rays=mean.load_step(C,grids,actual,(a.warm,path,str(float(last))))
    def evaluate(y):
        r=[g.evaluate(y) for g in grids];mat=space.material(y);margins=[]
        for ig,g in enumerate(grids):
            with g.slice(0):
                arr=np.stack([g.base[0,...,k,:]+g.apply(y,k)[0] for k in range(6)],axis=2)
            for ag,(ih,ir,iu),sg,pq,floor in rays.values():
                if ag!=ig:continue
                if ih!=0:raise ValueError('only initial principal rays expected')
                margins.append(C.curvature_functional(arr[ir,iu],pq,sg)-floor)
        peak=max(v['peak'] for v in r)
        hard=physical_geometry(space,r,mat) and min(margins)>=0. and mat['material_lower']>=space.material_floor+space.material_headroom and all(v['minimum_area']>1e-4 and v['normal_pose_max_debt']<=1e-8 for v in r)
        return dict(peaks=[v['peak'] for v in r],paired=bool(peak<=ceiling),hard=bool(hard),material=mat['material_lower'],
                    K=max(v['K'] for v in r),max_debt=max(v['coorientation_max_debt'] for v in r),
                    mean=sum(v['positive_debt_sum_squared'] for v in r)/sum(v['all_material_time_points'] for v in r),
                    normal_pose=max(v['normal_pose_max_debt'] for v in r),minimum_retained=min(margins))
    old=evaluate(actual)
    limit=min(prefixes,default=last)
    trial=Q((limit*1024).__floor__(),1024)
    # All other material sites and geometry are evaluated again. The event at
    # a particular initial latitude does not bound a different material site.
    for z in [trial,(last+trial)/2,(3*last+trial)/4]:
        if z<=last:break
        y=c+float(z)*d
        v=evaluate(y)
        ok=v['paired'] and v['hard'] and v['max_debt']<=old['max_debt'] and v['mean']<old['mean']*(1-1e-8)
        C.R.emit('nonlinear-verified-initial-ray-extension',parent=C.R.sha(actual),field=C.R.sha(y),
                 original_parent=C.R.sha(c),direction=C.R.sha(d),new_fraction=float(z),previous_fraction=float(last),
                 prior_maximum=old['max_debt'],prior_mean=old['mean'],accepted=bool(ok),**v)
        if ok:
            a.out.mkdir(parents=True,exist_ok=True)
            archive=C.R.save(a.out/'field.npz',space,y)
            C.R.emit('actual-extended-field-archive',field=C.R.sha(y),archive=archive,
                     original_direction_archive=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                     base_archive=hashlib.sha256(Path(a.warm).read_bytes()).hexdigest(),full_fraction=float(z),
                     retained=len(rays),whole_continuous_proof=False)
            return
