"""Enclose the actual normalized inverse-matrix torus on the entire material domain."""
from fractions import Fraction as F
from pathlib import Path
from math import nextafter,inf
import hashlib,json
import numpy as np
from flint import ctx
import actual_anchored_inverse_path as model
import true_physical_scale_enclosure as checker

RUN=49013151926
ZIP='94721a181f102b1df26a3d4c9266d67aadf0d4450793dc2628daa842dbdab171'
OUT='continuous_registered_spectral_window_of_the_returned_normalized_inverse_matrix_torus.json'
AXES=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))

def det(a):
    return (a[0,0]*(a[1,1]*a[2,2]-a[1,2]*a[2,1])
            -a[0,1]*(a[1,0]*a[2,2]-a[1,2]*a[2,0])
            +a[0,2]*(a[1,0]*a[2,1]-a[1,1]*a[2,0]))

def exact_forms():
    return [np.array([[F(3*int(i==j),2)-F(int(a[i])*int(a[j]),2*int(a@a))
                        for j in range(3)] for i in range(3)],dtype=object) for a in model.AXES]

def node_matrices(su,coeff,nodes):
    eye=np.array([[F(int(i==j)) for j in range(3)] for i in range(3)],dtype=object)
    base=[];forms=exact_forms()
    for row in coeff:
        m=int(su)*eye
        for number,form in zip(row,forms):
            m=m-int(number)*form
        base.append(m*F(1,model.UNIT))
    allnodes=[]
    for k in range(436):
        j=max(0,min(int(np.searchsorted(nodes,k,side='right'))-1,len(nodes)-2))
        t=F(k-int(nodes[j]),int(nodes[j+1]-nodes[j]))
        allnodes.append((1-t)*base[j]+t*base[j+1])
    return allnodes,base

def positive(a):
    return a[0,0]>0 and a[0,0]*a[1,1]>a[0,1]**2 and det(a)>0

def common_floor(base):
    eye=np.array([[F(int(i==j)) for j in range(3)] for i in range(3)],dtype=object)
    def lower(sign):
        lo,hi=(0,2**21) if sign==1 else (-2**21,0)
        while hi-lo>1:
            m=(lo+hi)//2
            if all(positive(sign*g-F(m,2**20)*eye) for g in base):lo=m
            else:hi=m
        if not all(positive(sign*g-F(lo,2**20)*eye) for g in base):
            raise ValueError('the real inverse spectra leave the search range')
        return F(lo,2**20)
    return lower(1),-lower(-1)

def values(a):
    d=det(a);out=[]
    for i,j in AXES:
        rows=[x for x in range(3) if x!=j]
        cols=[x for x in range(3) if x!=i]
        cofactor=(-1)**(i+j)*(a[rows[0],cols[0]]*a[rows[1],cols[1]]-a[rows[0],cols[1]]*a[rows[1],cols[0]])
        out.append(cofactor-d*int(i==j))
    return out+[d]

def bernstein(x):
    # Invert the exact cubic's values at 0, 1/3, 2/3 and 1.
    a,b,c,d=x
    g=27*b-8*a-d;h=27*c-a-8*d
    return [a,(2*g-h)/18,(2*h-g)/18,d]

def data_file(matrices):
    with Path('actual-inverse-spatial-coefficients.meta').open('w') as output:
        for first,last in zip(matrices,matrices[1:]):
            samples=[values((1-t)*first+t*last) for t in (F(0),F(1,3),F(2,3),F(1))]
            coeff=[bernstein(z) for z in zip(*samples)]
            if min(coeff[-1])<=0:raise ValueError('nonpositive exact determinant control')
            # Evaluate at an additional rational point of the actual physical edge.
            v=F(2,5);true=values((1-v)*first+v*last)
            for i,(a,b,c,d) in enumerate(coeff):
                if a*(1-v)**3+3*b*v*(1-v)**2+3*c*v**2*(1-v)+d*v**3 != true[i]:
                    raise ArithmeticError('actual spatial inverse coefficients do not reproduce')
                for x in (a,b,c,d):
                    y=float(x);lo=y if F(y)<=x else nextafter(y,-inf);hi=y if F(y)>=x else nextafter(y,inf)
                    output.write(f'{lo!r} {hi!r}\n')

def main():
    ctx.prec=200;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    record=json.loads((p/model.OUT).read_text());base=json.loads((p/model.BOUNDS).read_text())
    donor=json.loads((p/model.anchor.OUT).read_text());choice=record['selected']
    if (not record['finished'] or choice!=0 or not base['finished'] or not base['strict_against_parent']
        or base['grade_counts']!=[11404741,267180583,0,0] or donor['selected']!=1):
        raise ValueError('the actual inverse path or complete original material proof is missing')
    accepted=record['trials'][choice]
    if accepted['certified_rolling_intervals']!=435 or accepted['independent']['peak']>=record['fine_donor']['peak']:
        raise ValueError('different saved physical path')
    with np.load(p/model.anchor.PAR,allow_pickle=False) as z,np.load(p/model.PAR,allow_pickle=False) as a:
        K=z['controls'];d=int(z['spatial_denominator']);sha=hashlib.sha256(K.tobytes()).hexdigest()
        if not (sha==str(z['world_sha256'].item())==str(a['base_control_sha'].item())==base['physical_control']==record['world_sha']):
            raise ValueError('wrong anchored-density Cartesian body')
        ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);pr=z['initial_product']
        f=z['log_metric'];fd=int(z['log_metric_denominator']);nodes=a['nodes'];coeff=a['coeff'];su=int(a['inverse_scale'])
        if (su!=16844325 or int(a['unit'])!=model.UNIT or int(a['choice'])!=choice
            or not np.array_equal(z['clock'],a['clock']) or not np.array_equal(a['physical_axes'],model.AXES)
            or not np.array_equal(nodes,record['nodes']) or not np.array_equal(coeff,accepted['coeff'])
            or coeff.shape!=(len(nodes),9) or coeff.dtype.kind!='i' or np.any(coeff<0) or coeff[[0,-1]].any()
            or (2*coeff.sum(1)>su).any() or nodes[0]!=0 or nodes[-1]!=435 or np.any(np.diff(nodes)<=0)):
            raise ValueError('different positive integer inverse-matrix law')
    world,small=node_matrices(su,coeff,nodes)
    lower,upper=common_floor(small);old=F(2743,8192)
    if not 0<lower<=upper:raise ValueError('invalid full inverse spectrum')
    rough=max(1-(1-old)/upper,(1+old)/lower-1)
    hist=dict(source=RUN,archive=ZIP,control_sha=sha,choice=choice,inverse_eigen_bounds=[str(lower),str(upper)],
              first_whole_domain_upper=str(rough),rolling_radius=record['rolling_radius_lower'],
              signed=record['signed'],unmarked=record['unmarked'],finished=False)
    def save():(o/OUT).write_text(json.dumps(hist))
    save();print('whole-domain inherited metric bound for the actual inverse matrix',hist,flush=True)
    data_file(world)
    original=checker.complete_window
    def build(*args,**kwargs):
        header=Path('frozen_product_tile.hpp');source=header.read_text()
        def replace(a,b):
            nonlocal source
            if source.count(a)!=1:raise ValueError('unexpected interval program '+a)
            source=source.replace(a,b)
        replace('constexpr double requested[3]', '#include <tuple>\n#include <map>\n#include "actual_inverse_matrix_bernstein.hpp"\nconstexpr double requested[3]')
        replace('void load_real_scales(){','void load_real_scales(){\n    load_actual_inverse();')
        replace('I scaling=complete_scale(t);','I scaling(1.);auto correction=inverse_correction(v,t);\n'
                '    for(int i=0;i<3;i++){mv[i]=mv[i]+correction[i];delta[i]=correction[i];}')
        header.write_text(source)
        return original(*args,**kwargs)
    checker.complete_window=build
    eps=[F(2659,8192),F(2687,8192),F(2742,8192)]
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    try:
        result=checker.coverage(o,K,d,ref,rd,w,c,f,fd,np.full(436,checker.UNIT,dtype=np.int64),F(1),F(1),eps)
    finally:
        checker.complete_window=original
    hist.update(finished=True,full=result)
    save();print('directed whole-movie signed strain with physical inverse ellipsoids',result,flush=True)
if __name__=='__main__':
    main()
