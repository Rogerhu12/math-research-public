"""Directed full two-jets of a specified quartic-time continuation of 237 true 54-field controls."""
from math import comb, factorial
import json
from pathlib import Path

import numpy as np
from flint import arb as A, arb_poly as Poly, arb_mat as Matrix

import r940_118_physical_source as src
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc


class Jet:
    """Value, two first derivatives, and the vv, va, aa derivatives."""
    def __init__(self,*entries):
        self.x=entries

    def __add__(self,z):
        return Jet(*(x+y for x,y in zip(self.x,z.x)))

    def __sub__(self,z):
        return Jet(*(x-y for x,y in zip(self.x,z.x)))

    def __mul__(self,z):
        if not isinstance(z,Jet):
            return Jet(*(x*z for x in self.x))
        a,v,t,p,q,c=self.x
        b,w,s,f,g,h=z.x
        return Jet(a*b,v*b+a*w,t*b+a*s,p*b+2*v*w+a*f,q*b+v*s+t*w+a*g,c*b+2*t*s+a*h)

    def inverse_length(self):
        a,v,t,p,q,c=self.x
        if not a>0:raise ArithmeticError('base area')
        d=1/a.sqrt();e=-d/(2*a);f=-3*e/(2*a)
        return Jet(d,e*v,e*t,e*p+f*v*v,e*q+f*v*t,e*c+f*t*t)


def bump(x,c,w):
    u=(x-c)/w
    y=1-u**2
    z=max(A(0),y.lower()).union(max(A(0),y.upper()))
    return z**4,-8*u*z**3/w,(-8*z**3+48*u**2*z**2)/w**2


def convex_row(row,lo,hi):
    """A Bernstein range on [lo,hi] by exact triangular blossom steps."""
    coeff=list(row)
    left=[]
    while coeff:
        left.append(coeff[0])
        coeff=[(1-hi)*x+hi*y for x,y in zip(coeff,coeff[1:])]
    if not hi>0:return left[0]
    t=lo/hi
    right=[]
    while left:
        right.append(left[-1])
        left=[(1-t)*x+t*y for x,y in zip(left,left[1:])]
    return src.hull(right)


def coefficient_model(raw,k,mesh,h):
    width=mesh[k+1]-mesh[k]
    fields={}
    for axis in range(3):
        line=[Poly(a) for a in raw[18*k+6*axis:18*k+6*axis+6]]
        for dv in range(4):
            if dv:line=src.grad(line,width)
            terms=line
            for da in range(4-dv):
                if da:terms=[p.derivative()*(1/h) for p in terms]
                fields[axis,dv,da]=terms
    return fields


def test_box(base,change,rad,angle,clock,knots,slopes,physical_diagonal,R):
    vl,vr,y0,y1=rad
    al,ar,phi0,phi1=angle
    tl,tr=clock
    jets=[]
    for axis in range(3):
        def field(i,j):
            def evaluate(rows):
                line=[p(al.union(ar)) for p in rows[axis,i,j]]
                return convex_row(line,vl,vr)
            return (evaluate(base)+(tl.union(tr)-A('.5'))*evaluate(change))*physical_diagonal
        terms={(i,j):field(i,j) for i in range(4) for j in range(4-i)}
        ids=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        jets.append(tuple(Jet(*(terms[i+di,j+dj] for i,j in ids))
                          for di,dj in ((0,0),(1,0),(0,1))))
    X,U,V=map(list,zip(*jets))
    C=src.cross(V,U)
    length2=C[0]*C[0]+C[1]*C[1]+C[2]*C[2]
    unit=length2.inverse_length()
    N=[w*unit for w in C]
    factors=[Jet(*([A(0)]*6)) for _ in range(3)]
    for k,(vc,vw) in enumerate(knots):
        f,v,p=bump(y0.union(y1),vc,vw)
        for j,(ac,aw) in enumerate(slopes):
            g,t,q=bump(phi0.union(phi1),ac,aw)
            w=Jet(f*g,v*g,f*t,p*g,v*t,f*q)
            for z in range(3):
                factors[z]=factors[z]+w*convex_row(time_fields[9*k+3*j+z],tl,tr)
    new=[x+a*factors[0]+v*factors[1]+t*factors[2] for x,a,v,t in zip(X,N,U,V)]
    F,V,A1,P,Q,D=map(list,zip(*(j.x for j in new)))
    C=src.cross(A1,V);det=src.dot(C,C)
    if not det>0:return 'changed immersion'
    if not V[2]>0:return 'changed height'
    area=det.sqrt()
    if not area*src.dot(F[:2],C[:2])>R*src.dot(C[:2],C[:2]):return 'changed horizontal support'
    g,h,j=src.dot(V,V),src.dot(V,A1),src.dot(A1,A1)
    b,m,n=[R*src.dot(C,e) for e in (P,Q,D)]
    for sign in (-1,1):
        if not src.pos(area*g+sign*b,area*h+sign*m,area*j+sign*n):
            return 'changed focal'
    return None


def run(options,root,out,cfg,V,K,n,scale,shared,old):
    global time_fields
    S=options['constrained_focal_boxes']
    with np.load(root/'joint-normal-and-tangent-physical-controls-1.npz',allow_pickle=False) as f:
        time=f['chord'].copy();values=f['coefficients'].copy()
    if not np.array_equal(time,np.arange(237)/4) or values.shape!=(237,54):
        raise ValueError('wrong physical continuation')
    def physical_row(index):
        row=[src.exact(v) for v in values[index]]
        if index==len(values)-1:
            old=row.copy()
            for k in range(6):
                for j,other in enumerate((1,0,2)):
                    for z,sign in enumerate((1,1,-1)):
                        row[9*k+3*j+z]=(old[9*k+3*j+z]+sign*old[9*k+3*other+z])/2
        return row
    nodes=[A(i)/4 for i in range(5)]
    interp=Matrix([[comb(4,j)*v**j*(1-v)**(4-j) for j in range(5)] for v in nodes]).inv()
    R=A(str(S['radius']));nt=options['quadrant'];degree=options['angular_order']
    if degree%2!=1:raise ValueError('odd angular remainder required')
    mesh=[A(str(x)) for x in cfg['knots']];h=src.pi/(4*nt)
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=mesh,h=h)
    wkts=Matrix(arc.cardinal_rows(cfg))
    specs=[(.22,.18),(.54,.23),(.80,.14),(.50,.48),(.34,.32),(.68,.29)]
    def dec(x):return A(str(x)).union(src.exact(float(x)))
    knots=[(dec(x),dec(y)) for x,y in specs]
    slopes=[(x.union(src.exact(float(y))),dec(z)) for x,y,z in
            ((src.pi/8,np.pi/8,.295),(3*src.pi/8,3*np.pi/8,.295),(src.pi/4,np.pi/4,.73))]
    coeff=[src.bernstein(cfg,v[n:],K) for v in V]
    # The joint-time evaluator bounds the *sum* of turning harmonics by its local
    # Taylor expansion; componentwise interval cosine bounds can include zero.
    import importlib.util
    module=importlib.util.spec_from_file_location('stable_angular_model',root/'joint-time-certified-source.py')
    stable=importlib.util.module_from_spec(module);module.loader.exec_module(stable)
    stable.waist_k=shared
    angles=[stable.angles(A(0),v[:n],cfg['top'],2*nt,degree,cfg['C'])[1] for v in V]
    records=json.loads((root/'actual-continuous-mirror-calibrations.json').read_text())
    good=0;bad=[];visits=0;maxdepth=[0,0,0]
    def visit(B,D,rad,angle,clock,diagonal,address,depth):
        nonlocal good,visits
        visits+=1
        for k,d in enumerate(depth):maxdepth[k]=max(maxdepth[k],d)
        try:failure=test_box(B,D,rad,angle,clock,knots,slopes,diagonal,R)
        except ArithmeticError as exc:failure=str(exc)
        if failure is None:
            good+=1
            return
        limits=S['depth']
        axes=[a for a in range(3) if depth[a]<limits[a]]
        if not axes or visits>=S.get('visit_limit',500000):
            bad.append([*address,*depth,failure])
            return
        # The physical angular base panel is already small.
        a=min(axes,key=lambda z:(depth[z]/max(limits[z],1),z))
        values=[rad,angle,clock];r=values[a]
        convert=lambda x,y:((x,(x+y)/2),((x+y)/2,y))
        lr=convert(r[0],r[1])
        if len(r)==4:
            ph=convert(r[2],r[3])
            lr=[(*z,*w) for z,w in zip(lr,ph)]
        sub=depth.copy();sub[a]+=1
        for k,row in enumerate(lr):
            if bad and S.get('first_failure',True):return
            values[a]=row
            visit(B,D,*values,diagonal,[*address,k],sub)
    for j in range(*S['angle_panels']):
        packed=[(c*m[j]).tolist() for c,m in zip(coeff,angles)]
        packed=(wkts*Matrix([[x for r in t for x in r] for t in packed])).tolist()
        length=degree+1
        packet=[Matrix([row[i:i+length] for i in range(0,len(row),length)]) for row in packed]
        for i in range(*S['chords']):
            bx=A(records[i]['log_scale'])
            diagonal=scale*(A(0,1)*abs(bx).upper()).exp()
            time_fields=(interp*Matrix([physical_row(k) for k in range(4*i,4*i+5)])).transpose().tolist()
            center=((packet[i]+packet[i+1])/2).tolist();delta=(packet[i+1]-packet[i]).tolist()
            for k in range(*S['radial_spans']):
                if bad and S.get('first_failure',True):break
                B=coefficient_model(center,k,mesh,h);D=coefficient_model(delta,k,mesh,h)
                visit(B,D,(A(0),A(1),mesh[k],mesh[k+1]),
                      (-A(1),A(1),2*j*h,2*(j+1)*h),(A(0),A(1)),diagonal,[j,i,k],[0,0,0])
            if bad and S.get('first_failure',True):break
        if bad and S.get('first_failure',True):break
    result=dict(complete=not bad,positive=good,visits=visits,remaining=bad[:50],
                central_symmetrization=True,depth=maxdepth,requested=S,angular_panels_per_quadrant=nt,whole_chords=59)
    (out/'directed-changed-quartic-field-focal-and-support-boxes.json').write_text(json.dumps(result,indent=2)+'\n')
    print('DIRECTED TWO-JETS OF THE QUARTIC 54-FIELD PHYSICAL MOVIE',json.dumps(result),flush=True)
