"""Enclose the signed displacement polynomials in the terminal similarity and certify clearance of the conformal pole on the complete family."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from flint import arb,ctx
from scipy.spatial import ConvexHull,distance
from directed_nonuniform_world_motion import shift
from certify_full_marked_world_positions import a,frac,Endpoint,J,apply,exact_rotation
from directed_terminal_point import B,D as RET
from canonical_joint_normal import material,report
from geometry import Basis
from physical_ridge_work import Surface,Ridge


def normcap(x):
    # The array contains fixed, finite binary coefficients; integer dyadic
    # upper coordinate bounds keep arbitrarily large parameter banks cheap.
    x=np.asarray(x).reshape(-1,x.shape[-1])
    peak=np.max(abs(x))
    if peak==0:return arb(0)
    power=int(np.frexp(peak)[1])-23
    u=np.ceil(np.ldexp(abs(x),-power)).astype(np.int64)
    return (arb(int(np.max(np.sum(u*u,axis=1)))).sqrt()*arb(2)**power).upper()


def matrixcap(Q):
    v=arb(0)
    for mat in np.asarray(Q).reshape(-1,3,3):
        col=[[a(float(mat[i,j])) for i in range(3)] for j in range(3)]
        rows=[sum(abs(sum(x*y for x,y in zip(c,d))).upper() for d in col) for c in col]
        v=max(v,max(rows).sqrt().upper())
    return v


def conform(R,b):
    d=1-R*b
    if not d>0:raise ArithmeticError(('global pole clearances',str(R),str(b)))
    return (R/d).upper()


def unreturned_radius(p,e,w,rr):
    f=e.f.F;d=f.data;logs=[]
    br=normcap(np.asarray(B))
    def returned(R,c):
        if not br*R<1:raise ArithmeticError(('unresolved original conjugating pole',str(br*R)))
        # Enclose each entire E by exact sums of the stored binary terms.
        lim=arb(0)
        for row in c:
            V=[[sum(a(row[k])*a(RET[k,i,j]) for k in range(5)) for j in range(3)] for i in range(3)]
            lim=max(lim,(max(sum(abs(v).upper() for v in z) for z in V)*max(sum(abs(V[i][j]).upper() for i in range(3)) for j in range(3))).sqrt().upper())
        den=1-lim*br*R
        if not den>0:raise ArithmeticError(('unresolved conjugate radial coefficient',str(den)))
        return (a(float(np.max(c[:,5]))).exp()*R*(1+lim)/den).upper()
    allr=[];disp=a(f.h)*normcap(f.direction['xyz'])
    for j in range(len(f.t)-1):
        sl=slice(j,j+2);bb=normcap(d['first_mobius'][sl]);base=normcap(d['core'][sl])
        pre=(conform(base,bb)+normcap(d['normal_field'][sl]))*matrixcap(d['right_matrix'][sl])+normcap(d['outer'][sl])
        r1=returned(pre,np.asarray(d['parent_return'][sl]).reshape(-1,6))
        r2=returned(r1+disp,np.asarray(f.selected[sl]).reshape(-1,6))
        allr.append(r2)
    R=max(allr)
    R+=normcap(e.f.P)
    patch=e.patch;R+=sum(abs(a(c))*normcap(np.array(n)) for c,n in zip(patch['coefficients'],patch['normals']))
    # The wider secant is a convex mixture at every point and time.
    c=np.load(p/'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz')['coefficients']
    if c.min()<0 or np.rint(c*2**45).astype(np.int64).sum(axis=2).max()>2**45:raise ArithmeticError('loss of physical convex coefficient hull')
    h=rr['widths'];C=rr['control']
    extra=max(sum((a(u)+a(v))*a(j) for u,v,j in zip(x,y,h)) for x,y in zip(C[0],C[1]))
    return (R+extra).upper()


def coeff(X,Y,rec):
    ii=np.asarray(rec['labels'],int);ws=[a(x) for x in rec['weights']];s=sum(ws);ws=np.array([v/s for v in ws],dtype=object)
    X=np.array(X,dtype=object)[ii];Y=np.array(Y,dtype=object)[ii];X-=ws@X;Y-=ws@Y
    Z=X.T@(ws[:,None]*Y);U,_,Vt=np.linalg.svd(np.array([[float(x.mid()) for x in row] for row in Z]));V=Vt.T.copy()
    if np.linalg.det(U)<0:U[:,2]*=-1
    if np.linalg.det(V)<0:V[:,2]*=-1
    P=exact_rotation(U).T@Z@exact_rotation(V)
    if not(P[0,0]>P[1,1] and P[1,1]>abs(P[2,2])):raise ArithmeticError('singular-value order')
    g=(P[0,0]+P[1,1]+int(rec['sign'])*P[2,2]+sum(abs(P[i,j]).upper() for i in range(3) for j in range(3) if i!=j)).upper()
    aa=sum(w*sum(v*v for v in row) for w,row in zip(ws,X)).lower()
    bb=sum(w*sum(v*v for v in row) for w,row in zip(ws,Y)).lower()
    return aa,bb,g


def mob(x,b):
    n=sum(y*y for y in x);q=1-2*sum(y*v for y,v in zip(x,b))+n*sum(y*y for y in b)
    if not q>0:raise ArithmeticError('terminal pole')
    return [(y-n*v)/q for y,v in zip(x,b)]


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=Surface(p);rr=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    ns=rr['normals'];levels=rr['levels'];hw=rr['widths'];c=rr['control'][0]-rr['control'][1]
    soft=np.load(p/'moving_conformal_physical_maps_with_whole_area_integral_normalization.npz');b=soft['parameter']
    info=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    sec=np.load(p/'wider-convex-secant-torus-with-individually-protected-true-material-witnesses.npz')
    X=[];active={};rad=None;rad_failure=None
    for t in (0,1):
        model=Endpoint(p,t);A=[model.anchor(q) for q in sec['anchor_labels']];j=0 if t==0 else -1
        def raw(y,z):return mob(shift(apply(sec['coefficients'][j],y,z,A,sec['spatial_shape']),ns,levels,hw,c[j]),list(map(a,b[j])))
        X.append([raw(*model.actual([J(x) for x in q])) for q in info['material_sites']])
        if t==0:
            try:rad=unreturned_radius(p,model,w,rr)
            except ArithmeticError as err:rad_failure=str(err)
        if t:
            Z=material((61,67),.381);fr=Ridge(ns,levels,hw).transformed(w.physical(1.,Z),c[-1])[:,0]
            p2=np.sum(fr*fr,axis=1);db=1-2*fr@b[-1]+p2*(b[-1]@b[-1]);Y=(fr-p2[:,None]*b[-1])/db[:,None]
            ii=ConvexHull(Y).vertices;d=distance.cdist(Y[ii],Y[ii]);u,v=np.unravel_index(np.argmax(d),d.shape)
            zz=Z[ii[[u,v]]];pts=[raw(model.anchor(q),[J(x) for x in q]) for q in zz];ch=sum((x-y)**2 for x,y in zip(*pts)).sqrt()
            active=dict(raw_points=zz.tolist(),unscaled_directed_chord=str(ch))
    B=max(normcap(row) for row in b);pole=(1-rad*B).lower() if rad is not None else None
    cap=arb(2634433801231)/10**12;k=arb(3)/10*cap
    thresholds=[];rows=[]
    for record in info['measures']:
        aa,bb,cc=coeff(*X,record);dis=cc*cc-bb*(aa-k*k)
        root=arb(0) if dis<0 else ((cc+dis.sqrt())/bb).upper()
        thresholds.append(root);rows.append(dict(sign=record['sign'],aa=str(aa),bb=str(bb),c_upper=str(cc),terminal_similarity_threshold=str(root)))
    threshold=max(*thresholds,(cap/ch.lower()).upper());den=10**9;s0=Fraction(1+int(float(threshold)*den),den)
    if not frac(s0)>threshold:raise ArithmeticError('incorrect upward rationalization')
    trial=np.array(soft['independent'])[-1,1]
    res=dict(conjugate_failure=rad_failure,full_time_clear=bool(pole is not None and pole>0),complete_five_step_unscaled_world_radius=str(rad),largest_mobius_radius=str(B),all_time_pole_clearance=str(pole),
        conditional_scale_lower=str(s0),measured_terminal_scale=float(trial),signed_polynomials=rows,terminal_diameter_witness=active)
    report(out,'full-time-conformal-pole-clearance-and-robust-two-sign-terminal-similarity-window.json',res)
    print('certified conformal pole and robust terminal similarity window',res,flush=True)


if __name__=='__main__':main()
