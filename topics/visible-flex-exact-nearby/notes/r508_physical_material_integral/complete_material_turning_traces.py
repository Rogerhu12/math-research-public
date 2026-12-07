"""All material L2 heights at the two true R540 turns, for the incoming 17-column basis."""
import argparse, json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,ballstack,dot_matrix
from paired_cap_wave_endpoints import trace_rows

def gram_norm(G):
    # Ritz vectors only choose a change of coordinates. Both matrices below
    # enclose all roundoff, including the defect in orthonormality.
    n=G.c.shape[0]
    _,V=np.linalg.eigh((G.c+G.c.T)/2)
    Q=Ball(V);T=Ball(V.T)
    H=dot_matrix(T,dot_matrix(G,Q))
    I=dot_matrix(T,Q)-Ball(np.eye(n))
    error=Ball(np.max(Ball(I.mag()).sum(axis=1).mag()))
    row=Ball(H.mag()).sum(axis=1)
    return float(np.nextafter((Ball(np.max(row.mag()))/(1-error)).sqrt().mag(),np.inf))


def gram(field):
    m=field.c.shape[1]-1
    if m!=268:raise ValueError('expected full degree 268')
    pw=[Ball(1.)];a=Ball(-.43,1e-16)
    for j in range(2*m):pw.append(pw[-1]*a)
    P=ballstack(pw);k=np.arange(m+1);i=k[:,None];j=k[None,:]
    K=(Ball(P.c[abs(i-j)],P.r[abs(i-j)])+Ball(P.c[i+j],P.r[i+j]))*.5
    return dot_matrix(field,dot_matrix(K,Ball(field.c.T,field.r.T)))

def spans(field):
    G=gram(field);out={}
    for label,q in [('all',list(range(17))),('P',[2,5]),('Q',[j for j in range(17) if j not in (2,5)])]:
        s=np.ix_(q,q);out[label]=gram_norm(Ball(G.c[s],G.r[s]))
    return out

def rows(old,fresh,root):
    values={}
    for path in [old,fresh]:
        with np.load(path) as f:
            for order,v in zip(f['orders'],trace_rows(f,root)):
                if int(order) in values:raise ValueError('repeated incoming row')
                values[int(order)]=v
    if sorted(values)!=list(range(8,25)):raise ValueError('missing incoming rows')
    return [values[i] for i in range(8,25)]

def seal(s,cap,old,fresh,otherold,othernew,output):
    from r508_material_scalar import Scalar,root_table
    from r508_material_field import scalar_fields
    from verified_material_wave_panels import basis,ScalarAngular
    from verified_finite_cap_trial import metric
    t=[4.671418214845624,6.230920331077978][s]
    root=Ball(t,3.e-15);lo,hi=root.hull()
    clk=[z for z in map(json.loads,(cap/'clock.ndjson').read_text().splitlines())
         if z['l']<=lo and z['r']>=hi]
    if len(clk)!=1:raise ValueError('root must be on a single reference metric panel')
    w=metric(clk[0],lo,hi)[2].rng();J=w*w;N=2048;cs=root_table(N)
    Z=Scalar(cap/'meta.json',cap/'jets.bin');A=ScalarAngular(Z,N,cs)
    i=Z.times.searchsorted(lo,'right')-1
    if i<0 or hi>Z.times[i+1]:raise ValueError('root exceeds scalar panel')
    (v,a,_,_),(p,_,_,_)=scalar_fields(A,i,lo,hi,'before' if not s else 'after')
    W=2*v.rng()-(p.rng()*p.rng()+a.rng()*a.rng())/J
    D=A.weight/(J*W*W.sqrt());C=basis(268,N,cs,1)[0]
    own=rows(old,fresh,root);opp=rows(otherold,othernew,root)
    with np.load(cap/'cols.npz') as z:
        if list(z['orders'])!=list(range(8,25)):raise ValueError('unexpected compact basis')
        dh=[];dp=[]
        for n in range(17):
            if n in (2,5):continue
            v=own[n];H=np.zeros(269);P=np.zeros(269)
            H[:65]=z['boundary'][:,n];P[:145]=(2*s-1)*z['flux'][0,0,:,n]
            h=v.at(0)-Ball(H);p=v.at(1)-Ball(P)
            k=Ball(np.arange(269,dtype=float))
            def norms(f):
                f=Ball(f.mag());y=(f*k).sum();yy=(f*k*k).sum()
                return [float(np.nextafter(y.mag(),np.inf)) for y in
                        [f.sum(),7.53*y,7.53**2*yy+24*y]]
            dh.append(norms(h));dp.append(norms(p))
            own[n]=ballstack([Ball(H),Ball(P)])
    first,second=(own,opp) if not s else (opp,own)
    Lh,Lp,Rh,Rp=[dot_matrix(ballstack([v.at(k) for v in V]),C) for V,k in
                  [(first,0),(first,1),(second,0),(second,1)]]
    tr=lambda a:Ball(a.c.T,a.r.T)
    U=dot_matrix(Lp*D,tr(Rh))/N-dot_matrix(Lh*D,tr(Rp))/N
    # Same analytic quadrature as the four-wave formula.  Quadratic trigonometric
    # products have degree at most 536. Bound their flat L2 norm by an l1 bound.
    norm=lambda zz:Ball(zz.mag()).sum(axis=-1)
    h,p,g,q=[norm(ballstack([v.at(k) for v in V])) for V,k in
             [(first,0),(first,1),(second,0),(second,1)]]
    err=1e-21*(p.at((slice(None),None))*g.at((None,slice(None)))+
               h.at((slice(None),None))*q.at((None,slice(None))))+1e-20
    U=U+Ball(0.,err.mag())
    ref=(Path(__file__).resolve().parent.parent/'2026-12-07-e68bc6c3-R558-finite-material-reference-margin.mjs').read_text()
    ref=json.JSONDecoder().raw_decode(ref.split('const data=',1)[1])[0]
    if ref['orders']!=list(range(8,25)) or ref['scale']!=100000000:raise ValueError('unexpected matrix')
    offset=U-Ball(np.array(ref['matrix'],dtype=float))/ref['scale']
    boxes={}
    for name,ir,jc in [('PQ',[2,5],[k for k in range(17) if k not in (2,5)]),
                       ('QP',[k for k in range(17) if k not in (2,5)],[2,5]),
                       ('QQ',[k for k in range(17) if k not in (2,5)],[k for k in range(17) if k not in (2,5)])]:
        V=Ball(offset.mag()[np.ix_(ir,jc)])
        boxes[name]=float(np.nextafter(((V*V).sum()).sqrt().mag(),np.inf))
    return dict(side=s,referenceBlockErrors=boxes,heightGram=spans(ballstack([v.at(0) for v in opp])),
                heightPatch=np.max(dh,axis=0).tolist(),numeratorPatch=np.max(dp,axis=0).tolist(),
                centralBounds=[z.tolist() for z in U.hull()],
                basisSpec=json.loads((fresh.parent/f'spec-{s}.json').read_text()),
                oppositeSpec=json.loads((othernew.parent/f'spec-{1-s}.json').read_text()))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for name in ['cap','old','fresh','otherold','othernew','output']:ap.add_argument(name,type=Path)
    ap.add_argument('--side',type=int,choices=(0,1),required=True);a=ap.parse_args()
    v=seal(a.side,a.cap,a.old,a.fresh,a.otherold,a.othernew,a.output)
    a.output.write_text(json.dumps(v,separators=(',',':'))+'\n')
    print(json.dumps({k:v[k] for k in ['side','heightGram','heightPatch','numeratorPatch','referenceBlockErrors']}))
