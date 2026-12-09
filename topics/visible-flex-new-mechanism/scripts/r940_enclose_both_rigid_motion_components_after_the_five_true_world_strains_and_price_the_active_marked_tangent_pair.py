"""Evaluate the actual marked positions and the two full directional Gram matrices after five nonuniform physical updates."""
from pathlib import Path
import json
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from directed_terminal_point import J,a
from certify_full_marked_world_positions import Endpoint,apply,motion,frac
from independent_registered_wide_torus import Wide
from directed_endpoint_grams import Charts
from canonical_joint_normal import report


def shift(point,normals,levels,widths,coeff):
    result=list(point)
    for n,b,h,c in zip(normals,levels,widths,coeff):
        if c==0:continue
        u=(sum(x*a(v) for x,v in zip(point,n))-a(b))/a(h)
        if isinstance(u,J):
            v=u.x.tanh();du=1-v*v;v=u.scalar(v,du,-2*v*du)
        else:v=u.tanh()
        w=a(h)*a(c)
        result=[x-v*(w*a(s)) for x,s in zip(result,n)]
    return result


def main():
    ctx.prec=192
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    cs=z['control'][0]-z['control'][1]
    assert np.all(cs[0]>=0)
    budget=max(sum(Fraction.from_float(float(v)) for v in row) for row in z['control'].sum(axis=0))
    dirs=[sum(Fraction.from_float(float(v))**2 for v in row) for row in z['normals']]
    assert max(dirs)<=1 and budget<1
    cap=Fraction(724255760999517136588851,274877906944000000000000)
    osc=sum(Fraction.from_float(float(h))*Fraction.from_float(float(c)) for h,c in zip(z['widths'],z['control'][:,-1].sum(axis=0)))
    info=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    sh=np.load(p/'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz')
    w=Wide(p);q=np.array([.13791609703139726,.4695274914232447]);X=[];G=[]
    for it,t in enumerate((0,1)):
        model=Endpoint(p,t);ctr=[model.anchor(v) for v in sh['anchor_labels']]
        raw=[model.actual([J(x) for x in v]) for v in info['material_sites']]
        arg=z['normals'],z['levels'],z['widths'],cs[[0,-1][it]]
        X.append([shift(apply(sh['coefficients'][[0,-1][it]],yy,zz,ctr,sh['spatial_shape']),*arg) for yy,zz in raw])
        chart=Charts(p,t,w)
        rows=[shift(chart.eval(q,d,True),*arg) for d in ([1,0],[0,1])]
        T=np.array([[u.d for u in row] for row in rows],dtype=object);G.append(T@T.T)
    mr=[motion(*X,rec) for rec in info['measures']]
    D=[np.array([[float(x.mid()) for x in row] for row in g]) for g in G]
    ll=[]
    for hi,lo in ((0,1),(1,0)):
        lam,V=eigh(D[hi],D[lo]);v=np.array([a(np.rint(q*2**36)/2**36) for q in V[:,-1]],dtype=object)
        k=[v@g@v for g in G];ll.append((k[hi]-k[lo])/(k[hi]+k[lo]))
    res=dict(material_sites=len(X[0]),signed_material_ratios=[str(v/frac(cap)) for v in mr],
             world_chord_image_lower=str(Fraction(957984,10**7)-osc),all_time_world_jacobian_lower=str(1-budget),
             original_initial_diameter_reused_by_contraction=str(cap),common_label=q.tolist(),endpoint_pair_lower=[str(v) for v in ll],
             physical_endpoint_grams=[[[str(x) for x in row] for row in g] for g in G])
    report(out,'directed-motion-and-one-common-material-point-of-the-actual-five-world-step-torus.json',res)
    print('certified five-step nonuniform world endpoints',res,flush=True)


if __name__=='__main__':main()
