"""Integrate the mirror velocity squares on every spatial cell and quartic time interval."""
import json
import math
import multiprocessing as mp
import sys
from pathlib import Path

from flint import arb,arb_mat,arb_poly

import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as base
from r940_calibrate_all_three_true_mirror_lengths_by_a_continuous_family_of_physical_diagonal_maps import integral,children,hull

A=arb
one=A(1)
zero=A(0)
UNIT=arb(0,1)


def zeros():
    return [[[A(0) for _ in range(9)] for _ in range(71)] for _ in range(2)]


def freeze(poly):
    mid=arb_poly([c.mid() for c in poly.coeffs()])
    # Each enclosed coefficient can depend on the point in [-1,1]. Only
    # the midpoint polynomial is integrated through its even moments.
    radius=sum((abs(poly[i]-mid[i]).upper() for i in range(len(poly))),zero)
    return mid,radius.upper()


def propagate(result,curves):
    frozen=[]
    error=zero
    size=zero
    for link in curves:
        controls=[]
        for row in link:
            parts=[freeze(P) for P in row]
            controls.append([P for P,delta in parts])
            error=max(error,*(delta for P,delta in parts))
            size=max(size,*(abs(P(UNIT)).upper() for P,delta in parts))
        frozen.append(controls)
    old=frozen[0][0]
    den0=(sum((max(zero,abs(P(UNIT)).lower())**2 for P in old),zero)).sqrt()
    den=den0-2*error
    assert den>0
    # The common physical scale and the normalized integration measure agree
    # with integral(). This single error covers either axis of every pair of
    # time control vectors, including the denominator in the initial weight.
    err=base.q.scale*((2*size*error+error**2)/den+size**2*(2*error)/(den0*den))
    curves=frozen
    square=old[0]**2+old[1]**2
    integral_weight=integral(square)
    degree=max(len(poly) for link in curves for row in link for poly in row)
    T=arb_poly([0,1])
    moments=[integral_weight(T**i) for i in range(2*degree-1)]
    matrix=arb_mat([[moments[i+j] for j in range(degree)] for i in range(degree)])
    for k,link in enumerate(curves):
        for axis in (0,1):
            V=arb_mat([[poly[i] for i in range(degree)] for row in link for poly in (row[axis],)])
            gram=V*matrix*V.transpose()
            for i in range(5):
                for j in range(i+1):
                    m=i+j
                    result[axis][k][m]+=(gram[i,j]+UNIT*err)*((2 if i!=j else 1)*math.comb(4,i)*math.comb(4,j))/math.comb(8,m)


def waist_curves(j):
    raw=base.s.bare_panel(j)
    _,aff,cub,_=base.curves(raw,0,j)
    ix=j//6
    weights=base.c.basis3(base.Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
    rad=[i for i in range(base.R.ncols()) if not base.R[0,i].is_zero()]
    ins=[]
    for t in range(285):
        row=[]
        for axis in (0,1):
            w=base.Poly([0])
            for b in range(4):
                v=sum(base.R[0,k]*base.c.exact(base.table[axis][t,k,ix+b]) for k in rad)/base.q.scale
                w+=weights[ix+b]*v
            row.append(w.derivative()*2)
        ins.append(row)
    links=[]
    for i in range(71):
        P=[aff[i],aff[i+1]] if i<43 else cub[i-43]
        source=[[X[k][0].derivative()*2 for k in (0,1)] for X in P]
        while len(source)<5:
            n=len(source)
            source=[source[0]]+[[A(l)/n*a+(1-A(l)/n)*b for a,b in zip(source[l-1],source[l])]
                                      for l in range(1,n)]+[source[-1]]
        links.append([[x+y for x,y in zip(Y,Z)] for Y,Z in zip(source,ins[4*i:4*i+5])])
    return links


def meridian_curves(edge,k,raw):
    links=base.quartics(raw,239*edge,k)[2]
    a=arb_poly([one/2,one/2]);b=arb_poly([one/2,-one/2])
    B=[5*math.comb(4,m)*(a**m)*(b**(4-m)) for m in range(5)]
    def read(P):
        out=[]
        for axis in (edge,2):
            v=[poly(1 if edge else -1) for poly in P[axis]]
            out.append(sum((w*(y-x) for x,y,w in zip(v,v[1:],B)),arb_poly([0])))
        return out
    return [list(map(read,link)) for link in links]


RAW={}
def worker(info):
    edge,begin,end=info
    ans=zeros()
    if edge==2:
        for j in range(begin,end):
            propagate(ans,waist_curves(j))
    else:
        for k in range(begin,end):
            propagate(ans,meridian_curves(edge,k,RAW[edge]))
    return edge,[[[str(v) for v in row] for row in component] for component in ans]


def assess(total):
    old=[row[0][0][0]+row[1][0][0] for row in total]
    ratio=((one+A('.00007475'))/(one-A('.00007475'))).sqrt()
    slack=(ratio-one)**2/2
    targets=[A('2.286702'),A('2.286702'),A('1.534398')]
    radius=A('.000036')
    C=A(11)
    margin=C*radius**2
    minimum=A(1);maximum=A(0);worst=A(0);first=None
    def enclosure(terms):
        L=[];share=[]
        for i in range(3):
            l,r=terms[2*i:2*i+2]
            z=hull([x+y for x,y in zip(l,r)])
            length=(old[i]+z)/2-old[i]*slack*(one+UNIT)/2
            p=hull(l)/length*((ratio+1/ratio)/2+UNIT*(ratio-1/ratio)/2)
            assert length>0 and p>0 and p<1
            L.append(length);share.append(p)
        a,b,d=share
        u,v,w=[(q/l).log() for q,l in zip(targets,L)]
        z=(d*u/a+(1-d)*v/b-w)/(d*(1-a)/a+(1-d)*(1-b)/b)
        x=(u-(1-a)*z)/a;y=(v-(1-b)*z)/b
        return [x,y,z],min(q.lower() for q in share+[1-q for q in share])
    for k in range(71):
        terms=[u[k] for edge in total for u in edge]
        if k==0:
            first,_=enclosure([[v[0]] for v in terms])
        for leaf in children(terms,6):
            alpha,mu=enclosure(leaf)
            minimum=min(minimum,mu)
            maximum=max(maximum,max(abs(v).upper() for v in alpha))
            worst=min(worst,min((2*u-v).lower() for u in alpha for v in alpha))
    assert minimum>A('.17') and 2/minimum-1<C
    assert maximum+margin<radius and 2*C*radius<1
    factor=(worst-3*margin).exp()
    upper=[v.upper()+margin for v in first]
    print('CALIBRATED_ALL_TIMES', 'minimum_share',str(minimum),'newton',str(maximum),
          'nonlinear',str(margin),'initial upper ppm',[str(v*1000000) for v in upper],
          'log_tube_lower_ppm',str((worst-3*margin)*1000000),
          'radius',str(A('.298672')*factor),flush=True)
    return dict(initial=list(map(str,upper)),tube=str(A('.298672')*factor),
                targets=list(map(str,targets)),minshare=str(minimum),maximum=str(maximum))


def main():
    base.initialize(sys.argv[4])
    RAW[0]=base.full(0);RAW[1]=base.full(239)
    tasks=[(e,k,min(k+12,102)) for e in (0,1) for k in range(0,102,12)]
    tasks += [(2,j,j+6) for j in range(0,240,6)]
    total=[zeros() for _ in range(3)]
    with mp.get_context('fork').Pool(4) as pool:
        for n,(edge,parts) in enumerate(pool.imap_unordered(worker,tasks)):
            for i in range(2):
                for j in range(71):
                    for k,v in enumerate(parts[i][j]):
                        total[edge][i][j][k]+=A(v)
            print('CALIBRATION_BLOCK',n+1,'of',len(tasks),'edge',edge,flush=True)
    data=[[[[str(v) for v in row] for row in comp] for comp in edge] for edge in total]
    Path('mirror-polynomial-moments.json').write_text(json.dumps(data,separators=(',',':')))
    Path('joint-mirror-boxes.json').write_text(json.dumps(assess(total)))


if __name__=='__main__':
    main()
