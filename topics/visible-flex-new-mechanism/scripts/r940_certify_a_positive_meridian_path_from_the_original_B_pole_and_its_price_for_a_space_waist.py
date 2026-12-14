"""Certify a connected positive-curvature path and the cost of its remaining tail for initial B."""
import functools
import json
from pathlib import Path

from flint import arb, arb_poly
import coupled as src


def intervals(side,extra):
    km=src.yk if side else src.xk
    end=src.q(km[-1])
    pts=[src.q(x) for x in km]+[end*j/96 for j in range(97)]
    for knots,_,_ in extra:
        pts.extend(knots)
    def compare(a,b):
        if a<b:return -1
        if a>b:return 1
        assert a==b
        return 0
    pts.sort(key=functools.cmp_to_key(compare))
    unique=[pts[0]]
    for x in pts[1:]:
        if x>unique[-1]:unique.append(x)
    return list(zip(unique,unique[1:]))


def polynomials(data,c,d):
    native,spectral,extra=data
    rows=dict(src.translated(spectral,c,d))
    vals=native(c,d)
    for j,key in enumerate([k for k in src.labels if k[1]<=25]):
        for i in range(6):rows[key][i]+=vals[i,j]
    for knots,L,v in extra:
        extra_jets=src.spline(knots,L,v,c,d)
        for h in range(3):
            for j in range(L):
                m=2*j+int(h!=2)
                tab=rows.setdefault((h,m),[arb(0)]*6)
                for i in range(6):tab[i]+=extra_jets[i,h*L+j]
    X=arb_poly([]);Z=arb_poly([]);Xqq=arb_poly([]);Zqq=arb_poly([])
    for (h,m),co in rows.items():
        if h==1:continue
        row=arb_poly(co)
        if h==0:
            X+=row;Xqq-=m*m*row
        else:
            Z+=row;Zqq-=m*m*row
    return X,Z,Xqq,Zqq


def price(side,data,u,v):
    origin=side and u==0
    c,d=(arb(0),v) if origin else ((u+v)/2,(v-u)/2)
    x,z,xqq,zqq=polynomials(data,c,d)
    dx=x.derivative()*(1/d);dz=z.derivative()*(1/d)
    dxx=dx.derivative()*(1/d);dzz=dz.derivative()*(1/d)
    det1=dx*dzz-dz*dxx
    det2=dx*zqq-dz*xqq
    if origin:
        # In the regular polar chart Xqq and Zr vanish at zero, and Zqq
        # has a zero of order >=2. These are the exact C2 polar jet rules
        # imposed on every physical, spectral and spline contribution.
        for entry in (xqq[0],dz[0],zqq[0],zqq[1]):
            assert abs(entry)<arb('1e-44')
        assert abs(det2[0])+abs(det2[1])<arb('1e-42')
        det2=arb_poly([det2[i] for i in range(2,det2.degree()+1)])*(1/d**2)
    positive=True;length=arb(0)
    segments=8
    first=0 if origin else -1
    width=arb(1-first)/segments
    for j in range(segments):
        t=arb(first+(j+arb(1)/2)*width,width/2)
        a,b=det1(t),det2(t)
        positive=positive and ((a>0 and b>0) or (a<0 and b<0))
        length+=width*d*(dx(t)**2+dz(t)**2).sqrt().upper()
    # Endpoint nearer the waist in the north-to-waist orientation.
    waistward=x(arb(1 if side else -1))
    return dict(positive=bool(positive),length=length,waistward=waistward,u=u,v=v,side=side)


def main():
    mats=src.load_inputs();layers=src.raw_layers()[0]
    cells=[]
    for side in (1,0):
        extra=[src.shape(side,*row) for row in layers]
        data=(src.native(side,0.),src.reverse(src.spectral_position(side,0.,mats)),extra)
        pieces=intervals(side,extra)
        if not side:pieces=pieces[::-1]
        for u,v in pieces:cells.append(price(side,data,u,v))
    tail=arb(0)
    for a in cells[::-1]:
        a['tail']=tail
        tail+=a['length']
    candidates=[]
    for j,a in enumerate(cells):
        if not a['positive']:break
        R=a['waistward']-a['tail']
        candidates.append((float(R.lower()),j))
    assert candidates
    best,j=max(candidates);a=cells[j]
    print('B_POSITIVE_PATH',json.dumps(dict(cells=len(cells),positive_prefix=len(candidates),anchor_index=j,
        side=a['side'],raw_parameter=str(a['v'] if a['side'] else a['u']),
        half_chord_lower=str(a['waistward'].lower()),remaining_length_upper=str(a['tail'].upper()),
        new_half_chord_lower=str((a['waistward']-a['tail']).lower()),total_length_upper=str(tail.upper()))),flush=True)
    assert best>.38
    Path('B-positive-locked-path.json').write_text(json.dumps(dict(count=len(cells),positive_prefix=len(candidates),
         anchor_index=j,side=a['side'],anchor_radius=str(a['waistward'].lower()),
         tail_upper=str(a['tail'].upper()),half_chord_lower=str((a['waistward']-a['tail']).lower())),indent=2))


if __name__=='__main__':
    main()
