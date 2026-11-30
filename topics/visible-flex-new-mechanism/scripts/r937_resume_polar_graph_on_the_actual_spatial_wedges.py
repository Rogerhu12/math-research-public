"""Continue the actual six-step global graph test using local directions at fixed true polar angle."""
import argparse,hashlib,io,json,time,zipfile
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
from r894_certified_mass_energy_on_registered_tangent_boxes import wave
from r937_directed_projection_of_the_entire_actual_six_step_surface import (
    Actual,EndCap,START,END,cross,read_current,recover,six)

PREVIOUS='9473921871bfdcd154017eb08844f3133e0ce60999e292f8ccbe13b4ab29dc8c'
RATES=('1/32','1/16','1/8','1/4','1/2')
NR=32;NA=48;RMAX=Q(2)  # The last radius bin extends to infinity.


def parse(x):return tuple(map(Q,x))

def span(rect):
    a,b,p,q=rect
    return (b-a)*(q-p)


def receive(path,ident):
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=PREVIOUS:raise ValueError('different graph root')
    with zipfile.ZipFile(io.BytesIO(raw)) as f:
        def load(name):
            member,=[n for n in f.namelist() if n==name or n.endswith('/'+name)]
            return f.read(member)
        summary=json.loads(load('summary.json'))
        if summary['actual_six_shape']!=ident or summary['unresolved_final']!=0 or tuple(summary['audited_lambda'])!=RATES:
            raise ValueError('different signed graph frontier')
        pending=load('pending_cells.json')
        if hashlib.sha256(pending).hexdigest()!=summary['pending_cells_sha256']:raise ValueError('different graph frontier bytes')
        rows=json.loads(pending)
    areas={k:Q(summary['covered_area'][k]) for k in RATES}
    work=[(parse(r['box']),r['depth'],tuple(r['rate'])) for r in rows]
    for k in RATES:
        if areas[k]+sum(span(b) for b,d,ks in work if k in ks)!=END-START:
            raise ValueError('old complete/pending areas do not add')
    return areas,work


def data(model,rect):
    P,U,V=model.field(*rect);N=cross(U,V)
    r=(P[0].sq()+P[1].sq()).sqrt();theta=P[0]*V[1]-P[1]*V[0]
    h=-(N[0]*P[0]+N[1]*P[1]);c=-r*N[2]
    return P,r,theta,h,c


def subdivide(rect):
    a,b,p,q=rect;m=(a+b)/2;n=(p+q)/2
    return [(a,m,p,n),(a,m,n,q),(m,b,p,n),(m,b,n,q)]


def inset(rect):
    a,b,p,q=rect;m=(a+b)/2;n=(p+q)/2
    return (m-(b-a)/512,m+(b-a)/512,n-(q-p)/512,n+(q-p)/512)


def boxes_in_image(P,r,directions):
    # For any range beyond RMAX the caller conservatively masks all radial bins.
    if r.lo<=0 or r.hi>RMAX:return None
    ir=[i for i in range(NR) if r.hi>=i*RMAX/NR and r.lo<=(i+1)*RMAX/NR]
    x,y=P[:2]
    # A true point in a wedge of width < pi satisfies both oriented inequalities.
    # Using upper bounds can only include additional possible wedges.
    cross_at=[c*y-s*x for c,s in directions]
    js=[j for j in range(NA) if cross_at[j].hi>=0 and cross_at[(j+1)%NA].lo<=0]
    if not ir or not js:raise ArithmeticError('empty polar image partition')
    return ir,js


def classify(model,rect,keys):
    P,r,theta,h,c=data(model,rect);common=(r,P[2],theta)
    local={k:common+(h+Q(k)*c,) for k in keys}
    return P,r,{k:all(z.lo>0 for z in v) for k,v in local.items()},{
        k:[(i,str(z.hi)) for i,z in enumerate(v) if z.hi<0] for k,v in local.items()}


def main():
    ap=argparse.ArgumentParser()
    for k in ('original','contact','six','previous','out'):ap.add_argument(k,type=Path)
    ap.add_argument('--seconds',type=int,default=860);ap.add_argument('--max-depth',type=int,default=11)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    st,_=read_current(a.original);_,knots,modes,_,_=recover(a.contact);q,ident=six(a.six,knots,modes)
    model=Actual(st,q,knots,modes,EndCap(24));areas,original=receive(a.previous,ident)
    # Process cells most relevant to the almost complete first original rate first.
    original.sort(key=lambda v:('1/32' not in v[2],v[0][0],v[0][2]))
    todo=deque(original);remainders=[];witness={};directions=[wave(Q(j,NA),Q(j,NA),1) for j in range(NA)]
    started=time.monotonic();count=0
    while todo and time.monotonic()-started<a.seconds:
        rect,depth,keys=todo.popleft();count+=1
        try:P,r,passed,negative=classify(model,rect,keys)
        except ArithmeticError:
            P=r=None;passed={k:False for k in keys};negative={k:[] for k in keys}
        bad=tuple(k for k in keys if not passed[k])
        for k in keys:
            if passed[k]:areas[k]+=span(rect)
            if negative[k] and k not in witness:witness[k]=dict(box=list(map(str,rect)),upper=negative[k])
        if not bad:continue
        # A true negative rectangle excludes only the specified constant slope.
        # The other slopes may still prove injectivity along this actual azimuth.
        if count%31==1:
            probed=tuple(k for k in bad if k not in witness)
            if probed:
                small=inset(rect)
                try:_,_,_,ng=classify(model,small,probed)
                except ArithmeticError:ng={}
                for k,z in ng.items():
                    if z:witness[k]=dict(box=list(map(str,small)),upper=z)
        # A uniformly negative rectangle need not be split further for that rate.
        retired=tuple(k for k in bad if negative[k] or depth>=a.max_depth)
        if retired:remainders.append((rect,depth,retired))
        rest=tuple(k for k in bad if k not in retired)
        if rest:
            for child in subdivide(rect):todo.append((child,depth+1,rest))
    left=remainders+list(todo)
    for k in RATES:
        if areas[k]+sum(span(b) for b,d,ks in left if k in ks)!=END-START:
            raise ArithmeticError('the continuation lost a material cell')
    # An arbitrary slope can be chosen separately on each true polar ray and
    # radius bin. Unvisited cells are enclosed as well; a time limit never allows
    # a missing cell to become a positive certificate.
    allowed=[[set(RATES) for i in range(NR)] for j in range(NA)]
    groups={}
    for box,depth,ks in left:groups.setdefault(box,set()).update(ks)
    imaging_start=time.monotonic();images=0
    for rect,ks in groups.items():
        if time.monotonic()-imaging_start>=a.seconds:
            for line in allowed:
                for cell in line:cell.difference_update(ks)
            continue
        try:
            P=model.field(*rect)[0];r=(P[0].sq()+P[1].sq()).sqrt()
            loc=boxes_in_image(P,r,directions)
        except ArithmeticError:loc=None
        ir,js=loc if loc is not None else (range(NR),range(NA))
        for j in js:
            for i in ir:allowed[j][i].difference_update(ks)
        images+=1
    piecewise=all(v for line in allowed for v in line)
    global_ok=[k for k,v in areas.items() if v==END-START]
    if any(k in witness for k in global_ok):raise ArithmeticError('incompatible signs')
    out=dict(source_six=ident,continuation=PREVIOUS,checked=count,remaining=len(left),imaged_pending=images,
             previous_covered_and_new={k:str(v) for k,v in areas.items()},negative_constant_rates=witness,
             complete_global_fixed_rates=global_ok,complete_piecewise_polar_height=piecewise,
             projected_table=[[sorted(v) for v in line] for line in allowed],whole_side_graph=bool(global_ok or piecewise),
             complete_metric=False,all_moving_self_balls=False)
    frontier=[dict(box=list(map(str,b)),depth=d,rate=ks) for b,d,ks in left]
    p=a.out/'pending.json';p.write_text(json.dumps(frontier,separators=(',',':'))+'\n')
    out['pending_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
    (a.out/'summary.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='projected_table'},separators=(',',':')),flush=True)


if __name__=='__main__':main()
