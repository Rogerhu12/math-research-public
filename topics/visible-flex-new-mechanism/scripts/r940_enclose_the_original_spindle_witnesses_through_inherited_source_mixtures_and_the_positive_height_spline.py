"""Propagate Arb boxes through the inherited compact mixtures and the actual positive height law."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import time
import numpy as np
from flint import arb,ctx
import r940_propagate_the_actual_spindle_witness_points_through_eight_height_width_angular_and_focal_ancestors_of_the_registered_motion as previous

ex,hull,vec,sub,add,dot,scale=previous.ex,previous.hull,previous.vec,previous.sub,previous.add,previous.dot,previous.scale
pre=previous.pre
zero=ex(0)


def positive(x):
    return previous.old.prior.pos(x)


def clamp(x):
    a,b=previous.endpoints(x)
    return hull(ex(min(1,max(0,a))),ex(min(1,max(0,b))))


def cutoff(x):
    t=clamp(x)
    return 1-t**3*(10+t*(-15+6*t))


def primitive(f,X):
    d=sub(X,vec(f.C));r=ex(f.r)
    if hasattr(f,'original'):
        # The support of every point on the recorded segment lies in its interval box.
        # Each integral is a positive average of the original polynomial on this segment.
        disp=vec(f.displacement);width=hull(zero,ex(1))
        broad=sub(X,scale(width,disp));base=f.original
        if outside(base,broad):return zero
        return sum((primitive(base,sub(X,scale(hull(ex(Fraction(i,32)),ex(Fraction(i+1,32))),disp))) for i in range(32)),zero)/32
    if outside(f,X):return zero
    sq=dot(d,d);q=sq/r**2
    if f.mode==3:return r*r*cutoff((q-ex(.16))/ex(.84))
    if f.mode==4:
        arg=dot(sub(X,vec(f.source)),vec(f.v))
        return cutoff((q-ex(f.inner2))/(1-ex(f.inner2)))*arg**2/2
    if getattr(f,'rz',f.r)!=f.r:
        q=sum(((v/ex(rr))**2 for v,rr in zip(d,[f.r,f.r,f.rz],strict=True)),zero)
    w=positive(1-q)**5
    if f.mode==0:return r*r*w/(10 if getattr(f,'kind',None)=='area' else 1)
    v=dot(d,vec(f.v))
    if f.mode==1:return r*v*w
    if f.mode==2:return v**2*w/2
    raise ArithmeticError(('Unknown inherited field',type(f).__name__,f.mode))


def outside(f,X):
    d=sub(X,vec(f.C));rr=[f.r,f.r,getattr(f,'rz',f.r)]
    return sum(((q/ex(r))**2 for q,r in zip(d,rr,strict=True)),zero)>=ex(1)


def source_groups(X,node,j,counters):
    table={}
    for entry in getattr(node.weights,'__defaults__',()) or ():
        if isinstance(entry,dict) and all(isinstance(k,int) for k in entry):
            table.update(entry)
    for index,fs,owners,co,groups in node.stages:
        if index!=j:continue
        terms=[(f,i) for i,f in enumerate(fs)]
        if id(fs) in table:
            expanded,mapping,weights,_=table[id(fs)]
            tol=Fraction(1,10**12)
            if any(not -tol<=Fraction(float(w))<=1+tol for w in weights):raise ArithmeticError("A stored positive source weight is outside its exact interval")
            # Each source row is a convex mixture; all appended terms are retained, even with zero actual gate.
            # Each original term is enqueued once. Signs and the actual cutoff need no decision to exclude a support.
            terms.extend((f,int(mapping[k])) for k,f in enumerate(expanded[len(fs):],len(fs)))
        delta=vec([0,0,0])
        for f,i in terms:
            if not co[i]:continue
            counters['terms']+=1
            value=primitive(f,X)
            if value==0:continue
            counters['intersected']+=1
            # Bound possible floating materialization of a rescaled original coefficient as well.
            unit=hull(-ex(Fraction(1,10**12)),1+ex(Fraction(1,10**12)))
            delta=add(delta,scale(ex(float(co[i]))*unit*value,vec(f.e)))
        X=add(X,delta)
    return X


def deboor(z,knots,controls,degree):
    lo,hi=previous.endpoints(z);pieces=[]
    n=len(controls)
    for i in range(degree,n):
        if knots[i]>=knots[i+1]:continue
        l,r=max(lo,knots[i]),min(hi,knots[i+1])
        if l>r:continue
        y=hull(ex(l),ex(r));v=[ex(t) for t in controls[i-degree:i+1]]
        for j in range(1,degree+1):
            for k in range(degree,j-1,-1):
                off=i-degree+k
                a=(y-ex(knots[off]))/ex(knots[off+degree-j+1]-knots[off])
                v[k]=(1-a)*v[k-1]+a*v[k]
        pieces.append(v[-1])
    if not pieces:raise ArithmeticError('The height lies outside every nonempty spline knot span')
    ans=pieces[0]
    for t in pieces[1:]:ans=hull(ans,t)
    return ans


def speed_primitive(f,z):
    knots=[Fraction(float(q)) for q in f.s.t];coeff=[Fraction(float(q)) for q in f.s.c]
    q=[Fraction()]
    for i,c in enumerate(coeff):q.append(q[-1]+c*(knots[i+6]-knots[i])/6)
    lo,hi=previous.endpoints(z)
    if hi<=knots[0]:return zero
    if lo>=knots[-1]:return ex(q[-1])
    a,b=max(lo,knots[0]),min(hi,knots[-1])
    out=deboor(hull(ex(a),ex(b)),[knots[0],*knots,knots[-1]],q,6)
    if lo<knots[0]:out=hull(out,zero)
    if hi>knots[-1]:out=hull(out,ex(q[-1]))
    return out


def axial(z,lo,hi):
    L=hi-lo;t=clamp((z-lo)/L)
    return 64*L*t**4*(ex(Fraction(1,4))+t*(-ex(Fraction(3,5))+t*(ex(Fraction(1,2))-t/7)))


def height(X,stage,j,minimum):
    if not X[2]>0:raise ArithmeticError('Hemisphere undecided')
    z=X[2];cover=previous.cover()
    if j in stage.replaced:
        f=stage.replaced[j];a,b=map(ex,f.band)
        if not minimum-cover>ex(max(f.hi,f.band[1]))+ex(.0007)+ex(.0025):raise ArithmeticError('The positive speed spline has an uncertain cap gate')
        dz=speed_primitive(f,z)+ex(f.c)*axial(z,a,b)
    elif j in stage.anchors:
        op=stage.anchors[j];a,b=ex(op['low']),ex(op['requested_high'])
        if not minimum-cover-ex(.004)>b or not b-a>ex(.075)+ex(.035):
            raise ArithmeticError('The remaining axial profile is clipped by the true polar disk')
        dz=ex(op['coefficient'])*axial(z,a,b)
    else:dz=zero
    return [X[0],X[1],z+dz]


def main(cfg,src,out):
    tic=time.perf_counter();ctx.prec=176
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=previous.old.pre.original.movie.Movie(pc,src)
    data=json.loads((src/'directed-original-spindle-positions-after-eight-height-angular-and-focal-ancestors.json').read_text())
    final=[]
    for row in data:
        j=row['index'];_,chain,_=previous.old.pre.original.map_nodes(M,j);minz=ex(Fraction(row['entire_cap_lower_height']))
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:
            nominal={k:z[f'level_{k}_X'] for k in range(5,10)}
        result=[];stats={};counts=dict(terms=0,intersected=0)
        for pt in row['points_by_original_material_seed']:
            b=pt['boxes'][-1];i=pt['id']
            X=[hull(ex(float.fromhex(l)),ex(float.fromhex(r))) for l,r in zip(b['lower'],b['upper'],strict=True)]
            boxes=[]
            for k in range(9,4,-1):
                X=source_groups(X,chain[k],j,counts) if k>=6 else height(X,chain[k],j,minz)
                b=pre.record(X,nominal[k][i]);b['level']=k;boxes.append(b)
                stats[k]=max(stats.get(k,0),b['error_upper_display'])
            result.append(dict(id=i,boxes=boxes))
        rec=dict(index=j,points_by_original_material_seed=result,max_errors=stats,counts=counts,
                 entire_cap_lower_height=row['entire_cap_lower_height'])
        final.append(rec)
        (out/'directed-original-spindle-positions-after-the-modified-chord-fields-and-positive-height.json').write_text(json.dumps(final))
        print('REGISTERED_INHERITED_SPINDLE_POSITIONS',json.dumps({k:v for k,v in rec.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-tic,levels=[9,8,7,6,5],rows=[{k:v for k,v in row.items() if k!='points_by_original_material_seed'} for row in final])))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
