"""Recover effective inherited weights and enclose genuine line averages before the last five ambient maps."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
import sys
import time
import numpy as np
from flint import arb,ctx
import r940_enclose_the_original_spindle_witnesses_through_inherited_source_mixtures_and_the_positive_height_spline as rough

p=rough.previous;ex=p.ex;hull=p.hull;vec=p.vec;sub=p.sub;add=p.add;dot=p.dot;scale=p.scale
zero=ex(0)


def roots_and_weights():
    def leg(x):return x*(429*x**6-693*x**4+315*x*x-35)/16
    def derivative(x):return (3003*x**6-3465*x**4+945*x**2-35)/16
    centers=np.polynomial.legendre.leggauss(7)[0];roots=[];weights=[]
    for q in centers:
        c=Q(float(q));r=Q(1,10**13);a,b=c-r,c+r
        if leg(a)*leg(b)>=0 or roots and not roots[-1]<ex(a):raise ArithmeticError('Legendre roots do not have seven disjoint brackets')
        x=hull(ex(a),ex(b));roots.append(x);weights.append(2/((1-x*x)*derivative(x)**2))
    return roots,weights


def line_value(f,X,gauss):
    if not hasattr(f,'original'):return rough.primitive(f,X)
    base=f.original;dis=vec(f.displacement);d=sub(X,vec(base.C));radii=[base.r,base.r,getattr(base,'rz',base.r)]
    if rough.outside(base,sub(X,scale(hull(zero,ex(1)),dis))):return zero
    inv=[1/ex(r)**2 for r in radii];v=sum((e*e*k for e,k in zip(dis,inv,strict=True)),zero)
    b=sum((a*e*k for a,e,k in zip(d,dis,inv,strict=True)),zero);c=sum((a*a*k for a,k in zip(d,inv,strict=True)),zero)
    cuts=[zero,ex(1)]
    for level in ([ex(1),ex(base.inner2)] if hasattr(base,'inner2') else [ex(1)]):
        disc=b*b-v*(c-level);l,u=p.endpoints(disc)
        root=hull(ex(max(l,0)).sqrt(),ex(max(u,0)).sqrt())
        cuts.extend((rough.clamp((b-root)/v),rough.clamp((b+root)/v)))
    limits=[p.endpoints(z) for z in cuts]
    # Sorting each endpoint separately encloses each ordered exact crossing even at a double root.
    edges=[hull(ex(l),ex(u)) for l,u in zip(sorted(row[0] for row in limits),sorted(row[1] for row in limits),strict=True)]
    ret=zero
    for l,r in zip(edges,edges[1:]):
        if l==r and (l==0 or l==1):continue
        middle=(l+r)/2;half=(r-l)/2
        ret+=half*sum((w*rough.primitive(base,sub(X,scale(middle+half*z,dis))) for z,w in zip(*gauss,strict=True)),zero)
    return ret


def source(X,node,j,minimum,gauss,stats):
    table={}
    for o in getattr(node.weights,'__defaults__',()) or ():
        if isinstance(o,dict) and all(isinstance(k,int) for k in o):table.update(o)
    cap=minimum-p.cover()
    for idx,fs,owners,co,group in node.stages:
        if idx!=j:continue
        if id(fs) in table:
            fields,mapping,weights,_=table[id(fs)]
            if not cap>ex(.65)+ex(.02):raise ArithmeticError('Source blend is fractional')
        else:fields,mapping,weights=fs,range(len(fs)),np.ones(len(fs))
        offset=vec([0,0,0])
        for f,i,w in zip(fields,mapping,weights,strict=True):
            if co[i]==0 or w==0:continue
            val=line_value(f,X,gauss)
            if val==0:continue
            C,r,e,v=group[owners[i]]
            if cap-ex(C[2])-ex(r)>ex(.001)+ex(.00001):
                guard=ex(1);stats['certain_full']+=1
            else:guard=hull(zero,ex(1));stats['undecided']+=1
            # Each mixture row uses one base amplitude and at most three disjoint group choices.
            # With scales in the unit interval its computed binary64 weights differ by less than 1e-12.
            # The definition using the stored dyadic weights is also contained in these intervals.
            if not -Q(1,10**12)<=Q(float(w))<=1+Q(1,10**12):raise ArithmeticError('Mixture coefficient leaves its certified box')
            wd=ex(float(w))+hull(-ex(Q(1,10**12)),ex(Q(1,10**12)))
            offset=add(offset,scale(ex(float(co[i]))*wd*guard*val,vec(f.e)))
            stats['averages']+=int(hasattr(f,'original'))
        X=add(X,offset)
    return X


def tail(x,m):
    t=rough.positive(1-x)
    return sum((ex(Q((-1)**j*comb(m,j)*2**(m-j),(m+j+1)*(m+j+2)))*t**(m+j+2) for j in range(m+1)),zero)


def flat_tail(x,l):
    w=rough.clamp((1-x)/(1-l));v=rough.positive(l-x)
    return (1-l)**2*w**5*(ex(Q(1,2))+w*(-ex(Q(1,2))+w/7))+v*((1-l)+v)/2


def strip(f,X):
    d=sub(X,vec(f.C));norm=dot(d,d)
    if norm>ex(f.r)**2*(1+ex(Q(1,10**12))):return zero
    # Both the exact normalized axis specified by the original vector and its saved floating evaluation are included.
    v=[q+hull(-ex(Q(1,10**13)),ex(Q(1,10**13))) for q in vec(f.v)]
    s=dot(d,v)
    if not hasattr(f,'a'):return s*rough.positive(1-norm/ex(f.r)**2)**5
    a,b,R=ex(f.a),ex(f.b),ex(f.radius);y=sub(d,scale(s,v));sq=dot(y,y)
    if abs(s)>=b or sq>=R*R:return zero
    if hasattr(f,'lam'):
        l=ex(f.lam);tau=ex(f.tau)
        if abs(s)<=l*a:B=-a*b*(l/2+(1-l)**2/7)+s*s/2
        else:B=(a*a*flat_tail(abs(s)/a,l)-a*b*flat_tail(abs(s)/b,l))/(1-a/b)
        lo,hi=p.endpoints(sq);radius=hull(ex(max(0,lo)).sqrt(),ex(max(0,hi)).sqrt())
        return B*rough.cutoff((radius-tau*R)/((1-tau)*R))
    B=(a*a*tail(abs(s)/a,f.m)-a*b*tail(abs(s)/b,f.m))/(1-a/b)
    return B*rough.positive(1-sq**2/R**4)**5


def field_group(X,fs,co,minimum,stats):
    d=vec([0,0,0])
    for f,c in zip(fs,co,strict=True):
        if c==0:continue
        v=strip(f,X)
        if v==0:continue
        if minimum-p.cover()-ex(f.C[2])-ex(f.r)>ex(.001)+ex(.00001):g=ex(1);stats['certain_full']+=1
        else:g=hull(zero,ex(1));stats['undecided']+=1
        d=add(d,scale(ex(float(c))*g*v,vec(f.e)))
    return add(X,d)


def vertical(X,c,minimum):
    if c==0:return X,minimum
    if not minimum-p.cover()>ex(.69):raise ArithmeticError('Upper cap axial cutoff is unresolved')
    if not X[2]>0:raise ArithmeticError('The seed crossed its hemisphere')
    coefficient=ex(float(c));width=ex(.67)-ex(.25)
    dz=coefficient*rough.axial(X[2],ex(.25),ex(.67))
    return [X[0],X[1],X[2]+dz],minimum+coefficient*width*16/35


def final_maps(X,chain,j,level,minimum,stats):
    node=chain[level]
    if level==4:
        X,minimum=vertical(X,node.first.get(j,0.),minimum)
        if j in node.strips:
            fs,c=node.strips[j];X=field_group(X,fs,c,minimum,stats)
        return vertical(X,node.last.get(j,0.),minimum)
    if level==3:
        for idx,_,fs,c,h in node.stages:
            if idx==j:X=field_group(X,fs,c,minimum,stats);X,minimum=vertical(X,h,minimum)
        return X,minimum
    if level in (2,1):return vertical(X,node.axial.get(j,0.),minimum)
    f,h,_=node.maps[j]
    if not minimum-p.cover()>ex(.67)+ex(.0005):raise ArithmeticError('Terminal ambient gates are unresolved')
    d=sub(X,vec(f.C));s=sum(((v/ex(r))**2 for v,r in zip(d,f.r,strict=True)),zero)
    chi=rough.cutoff((s-ex(f.core)**2)/(1-ex(f.core)**2))
    X=add(X,scale(ex(f.scale)*chi,sub(X,vec(f.A))))
    return vertical(X,h,minimum)


def main(cfg,src,out):
    tic=time.perf_counter();ctx.prec=176;gauss=roots_and_weights()
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=p.old.pre.original.movie.Movie(pc,src)
    saved=json.loads((src/'directed-original-spindle-positions-after-eight-height-angular-and-focal-ancestors.json').read_text())
    rows=[]
    for row in saved:
        j=row['index'];_,chain,_=p.old.pre.original.map_nodes(M,j);base=ex(Q(row['entire_cap_lower_height']))
        with np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz') as z:
            nominal={k:z[f'level_{k}_X'] for k in range(10)}
        reports=[];errors={};stats=dict(averages=0,certain_full=0,undecided=0)
        for pt in row['points_by_original_material_seed']:
            b=pt['boxes'][-1];i=pt['id'];minimum=base
            X=[hull(ex(float.fromhex(l)),ex(float.fromhex(u))) for l,u in zip(b['lower'],b['upper'],strict=True)]
            boxes=[]
            for level in range(9,-1,-1):
                if level>=6:X=source(X,chain[level],j,minimum,gauss,stats)
                elif level==5:
                    old=X;X=rough.height(X,chain[level],j,minimum)
                    # Every hard cap point lies above the end of both height profiles.
                    ref=[zero,zero,minimum];new=rough.height(ref,chain[level],j,minimum)
                    minimum=new[2]
                else:X,minimum=final_maps(X,chain,j,level,minimum,stats)
                b=p.pre.record(X,nominal[level][i]);b['level']=level;boxes.append(b)
                errors[level]=max(errors.get(level,0),b['error_upper_display'])
            reports.append(dict(id=i,boxes=boxes))
        result=dict(index=j,points_by_original_material_seed=reports,max_errors=errors,stats=stats)
        rows.append(result);(out/'directed-original-spindle-positions-through-the-final-actual-field.json').write_text(json.dumps(rows))
        print('REGISTERED_FINAL_ORIGINAL_SPINDLE_POSITIONS',json.dumps({k:v for k,v in result.items() if k!='points_by_original_material_seed'}),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-tic,rows=[{k:v for k,v in row.items() if k!='points_by_original_material_seed'} for row in rows])))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
