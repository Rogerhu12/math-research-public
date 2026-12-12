"""Bound the complete curvature and physical height barrier of the calibrated thick sphere's waist band."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb as A,arb_poly as Poly,arb_mat as Matrix,ctx
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc
import r940_118_physical_source as src

def halves(a):
    return src.split(a)

def divide(a,depth):
    rows=[a]
    for _ in range(depth):
        rows=[c for r in rows for c in halves(r)]
    return rows


def jets_on_spans(data,cfg,parts):
    out=[];width=cfg['mesh'][1];h=cfg['h']
    for axis in range(3):
        f=[Poly(d) for d in data[6*axis:6*axis+6]]
        v=src.grad(f,width);a=[s.derivative()*(1/h) for s in f]
        fields=[f,v,a,src.grad(v,width),[s.derivative()*(1/h) for s in v],[s.derivative()*(1/h) for s in a]]
        out.append([divide([s(src.unit) for s in series],parts) for series in fields])
    blocks=[]
    for k in range(2**parts):
        fields=[[src.hull(out[i][j][k]) for i in range(3)] for j in range(6)]
        blocks.append((fields,out[2][0][k][-1]))
    return blocks


def curv(x,y):
    a,b=x[1:3];c,d=y[1:3]
    n0=src.cross(a,b);n2=src.cross(c,d)
    n1=[(u+v)/2 for u,v in zip(src.cross(a,d),src.cross(c,b))]
    n=[a.union(b).union(c) for a,b,c in zip(n0,n1,n2)]
    sq=sum(q**2 for q in n)
    if not sq>0:raise ArithmeticError('singular area enclosure')
    bil=[]
    for a,b in zip(x[3:],y[3:]):
        bil.append(src.hull([src.dot(n0,a),(src.dot(n0,b)+2*src.dot(n1,a))/3,
                             (src.dot(n2,a)+2*src.dot(n1,b))/3,src.dot(n2,b)]))
    l,m,e=bil
    return (l*e-m*m)/sq**2


def cosine(K,x):
    if K==0:return A(1)
    return (K.sqrt()*x).cos() if K>0 else ((-K).sqrt()*x).cosh()


def certified_width(lo,hi,barrier,r,eps,free):
    # Use outward dyadic bisection on physical width. The comparison ratio is increasing.
    a,b=A(0),min(A('.2'),barrier.lower(),r)
    for _ in range(46):
        x=(a+b)/2
        H=cosine(lo,x);L=cosine(hi,x)
        if L>0 and (H*H-L*L < eps*(H*H+L*L) if free else H*H<(1+eps)*L*L):a=x
        else:b=x
    return a.lower()


def main():
    cfg0=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=cfg0['precision']
    cfg=json.loads((root/'controls.json').read_text());spec=cfg['sources'][0]
    if hashlib.sha256((root/spec['input']).read_bytes()).hexdigest()!=spec['sha']:raise ValueError('changed original surface')
    raw=np.load(root/spec['input']);V,Ks,K,n=arc.controls(cfg,raw);src.waist_k=Ks;scale=src.exact(raw['x'][0]).exp()
    old=json.loads((root/'certified-118-interval-three-arc-correction.json').read_text())
    bound=A(old['absolute_log_scale_bound']).upper();r=A(old['reach_lower']).lower()
    nt=cfg0['quadrant'];d=cfg0['angular_order'];parts=cfg0['radial_splits']
    if d%2!=1:raise ValueError('half-turn Taylor quadrature requires an odd last remainder order')
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),
               mesh=[A(str(k)) for k in cfg['knots']],h=src.pi/(4*nt))
    weights=Matrix(arc.cardinal_rows(cfg))
    coeff=[Matrix(src.bernstein(cfg,v[n:],K).tolist()[:18])*scale for v in V]
    az=[src.angles(A(0),v[:n],cfg['top'],2*nt,d,cfg['C'])[1] for v in V]
    curves=[None]*(2**parts);height=[None]*(2**parts);count=0
    for j in range(nt):
        base=[(A0*E[j]).tolist() for A0,E in zip(coeff,az)]
        flat=Matrix([[p for line in tab for p in line] for tab in base])
        qs=(weights*flat).tolist();left=None
        for row in qs:
            right=jets_on_spans([row[i:i+d+1] for i in range(0,len(row),d+1)],cfg,parts)
            if left is not None:
                for k,((x,z),(y,w)) in enumerate(zip(left,right)):
                    g=curv(x,y);h=z.union(w)
                    curves[k]=g if curves[k] is None else curves[k].union(g)
                    height[k]=h if height[k] is None else height[k].union(h);count+=1
            left=right
    factor=(A(0,1)*(10*bound)).exp();zlo=(-bound).exp().lower();K0=None;rows=[]
    for k,(g,barrier) in enumerate(zip(curves,height)):
        g=g*factor;K0=g if K0 is None else K0.union(g);h=(barrier.lower()*zlo).lower()
        if not h>0:raise ValueError('no positive world-height barrier at the outside material latitude')
        lo,hi=K0.lower(),K0.upper();level=cfg['mesh'][1]*(k+1)/(2**parts)
        a=certified_width(lo,hi,h,r,A('.000001'),True);b=certified_width(lo,hi,h,r,A('.000001'),False)
        rows.append(dict(material_maximum=str(level),gauss_lower=str(lo),gauss_upper=str(hi),barrier=str(h),free_common_half_width=str(a),own_initial_half_width=str(b)))
    print('TRUE FULL-CIRCLE FOCUSED FERMI WIDTHS',json.dumps(rows),flush=True)
    (out/'true-gauss-curvature-height-and-one-ppm-common-waist-widths.json').write_text(json.dumps(dict(rows=rows,half_movie_cells=count,quadrant=nt,original_breaks=cfg['breakpoints']),indent=2)+'\n')
if __name__=='__main__':main()
