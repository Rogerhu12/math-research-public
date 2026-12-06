"""Tighten the inverse images of actual native support cells before enclosing every required physical derivative."""
import json,sys,time
from math import comb
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
import r939_enclose_the_live_supports_of_the_original_negative_shoulder_in_physical_height_and_normal_angle_for_all_five_actual_donor_clocks as old
B,p,plane,I=old.B,old.p,old.plane,old.I

def dot2(a,b):
    return a[0]*b[0]+a[1]*b[1]

def intersect(x,y):
    lo=np.maximum(x.l,y.l);hi=np.minimum(x.h,y.h)
    if np.any(lo>hi):raise ArithmeticError("A restricted polynomial left the unreduced Bernstein hull")
    return I(lo,hi)

def center(c):
    n,m=c.l.shape[:2];y=I(0)
    for a in range(n):
        for b in range(m):
            w=comb(n-1,a)*comb(m-1,b)/2**(n+m-2)
            y=y+c[a,b]*w
    return y

def data(c,ref,ds,du):
    def der(x,d):
        if d==0:return (x.l.shape[0]-1)*(x[1:]-x[:-1])/ds
        return (x.l.shape[1]-1)*(x[:,1:]-x[:,:-1])/du
    T=der(c,0);U=der(c,1);A=der(T,0);M=der(T,1);C=der(U,1)
    ss=der(A,0);su=der(A,1);uu=der(M,1);uuu=der(C,1)
    rows=[c,T,U,A,M,C];means=[center(y) for y in rows];means[0]=means[0]+ref
    box=[B.hull(y) for y in rows];box[0]=box[0]+ref
    dz=[B.hull(y)*ds for y in (T,A,M,ss,su,uu)]
    dt=[B.hull(y)*du for y in (U,M,C,su,uu,uuu)]
    return means,box,dz,dt

def normal(W):
    return B.cross(W[2],W[1])

def slopes(W):
    _,T,U,A,M,C=W
    return B.cross(M,T)+B.cross(U,A),B.cross(C,T)+B.cross(U,M)

def solve_box(F0,J):
    # Unknowns are normalized deviations from the two-dimensional source Bernstein midpoint.
    a,b,c,d=[v.mid() for v in J];det=a*d-b*c
    use=np.isfinite(det)&(det!=0)
    safe=np.where(use,det,1.)
    C=[I(np.where(use,v/safe,0.)) for v in (d,-b,-c,a)]
    a,b,c,d=J;p,q,r,s=C
    D=[I(1)-p*a-q*c,-p*b-q*d,-r*a-s*c,I(1)-r*b-s*d]
    base=[-p*F0[0]-q*F0[1],-r*F0[0]-s*F0[1]]
    first=I(np.full_like(det,-.5),np.full_like(det,.5))
    x,y=first,first;keep=np.ones_like(det,dtype=bool)
    for _ in range(3):
        a1=base[0]+D[0]*x+D[1]*y;b1=base[1]+D[2]*x+D[3]*y
        xl=np.maximum(x.l,a1.l);xh=np.minimum(x.h,a1.h)
        yl=np.maximum(y.l,b1.l);yh=np.minimum(y.h,b1.h)
        keep&=(xl<=xh)&(yl<=yh)
        # Rows already proved empty cannot contribute and receive a harmless dummy midpoint.
        x=I(np.where(keep,xl,0.),np.where(keep,xh,0.))
        y=I(np.where(keep,yl,0.),np.where(keep,yh,0.))
    return keep,x,y

def contract(center_fields,box,jac_s,jac_u,ds,du,c,s,half,z):
    m=normal(box);a=normal(center_fields);ms,mu=slopes(box)
    den=c*m[:,0]+s*m[:,1];d0=c*a[:,0]+s*a[:,1]
    if np.any(den.l<=0) or np.any(d0.l<=0):
        raise ArithmeticError("Target angular preconditioner lost its strictly positive cosine branch")
    def angular(b):return (m[:,0]*b[:,1]-m[:,1]*b[:,0])/den.sq()
    F0=[center_fields[0][:,2]-z,(c*a[:,1]-s*a[:,0])/d0-half]
    JJ=[box[1][:,2]*ds,box[2][:,2]*du[:,0],angular(ms)*ds,angular(mu)*du[:,0]]
    ok,x,y=solve_box(F0,JJ);ids=np.flatnonzero(ok)
    W=[intersect(val[ids],mid[ids]+A[ids]*x[ids,None]+M[ids]*y[ids,None])
       for mid,val,A,M in zip(center_fields,box,jac_s,jac_u)]
    return ids,W,(x.h-x.l)[ids],(y.h-y.l)[ids]

def third_envelope(W,third):
    """Third derivative of the constrained support at fixed physical height and normal angle."""
    x,ys,yu,yss,ysu,yuu=W
    n=B.cross(yu,ys);xy=(n[:,0].sq()+n[:,1].sq()).sqrt()
    normal=[n[:,0]/xy,n[:,1]/xy];tangent=[-normal[1],normal[0]]
    ns,nu=slopes(W)
    def phider(v):return (n[:,0]*v[:,1]-n[:,1]*v[:,0])/xy.sq()
    ps,pu=phider(ns),phider(nu)
    jac=ys[:,2]*pu-yu[:,2]*ps
    if np.min(jac.l)<=0:raise ArithmeticError("No single native height/angle chart")
    pull=[[pu/jac,-ps/jac],[-yu[:,2]/jac,ys[:,2]/jac]]
    h=old.entries(W)[0]
    def project(v,b):return v[:,0]*b[0]+v[:,1]*b[1]
    def normal_plane(v):return project(v,normal)-h[1]*v[:,2]
    def n2(a,b):return [(a[0]*b[0]),a[0]*b[1]+a[1]*b[0],a[1]*b[1]]
    def n3(a,b,c):
        two=n2(a,b)
        return [two[0]*c[0],two[1]*c[0]+two[0]*c[1],two[2]*c[0]+two[1]*c[1],two[2]*c[1]]
    second=[yss,ysu,yuu];pgrad=[h[2],h[4]]
    rows=[]
    for i,j,k in ((0,0,0),(0,0,1),(0,1,1),(1,1,1)):
        V=[pull[i],pull[j],pull[k]]
        value=sum((a*normal_plane(v) for a,v in zip(n3(*V),third)),I(0))
        for a,b,c in ((i,j,k),(j,k,i),(k,i,j)):
            # One target derivative on n or p, and two old physical derivatives.
            weights=n2(pull[b],pull[c])
            value+=sum((v*(a*project(Y,tangent)-pgrad[a]*Y[:,2]) for v,Y in zip(weights,second)),I(0))
            if a*b:
                value-=sum((u*project(y,normal) for u,y in zip(pull[c],(ys,yu))),I(0))
        if i*j*k:value-=project(x,tangent)
        rows.append(value)
    return h,rows


def check_third_derivatives():
    # Synthetic exact chart with four nonzero third derivatives and a genuinely
    # sheared material parameter. All inputs at the test point are dyadic.
    A=[1.,.125,.25,-.375]
    V=[[.0625,-.03125],[.125,.1875],[.3125,-.15625],[-.25,.375]]
    ns=[np.array(a,float) for a in ((1,0),(0,1),(-1,0),(0,-1))]
    def spatial(i,j):
        xy=A[i]*ns[j]+(np.asarray(V[i]) if j==0 else 0.)
        return np.r_[xy,float(i==1 and j==0)]
    def support(i,j):return (A[i] if j==0 else 0.)+np.dot(V[i],ns[j])
    for zs,zu,ps,pu in ((1.,.25,-.125,1.),(.625,-.375,.1875,1.25)):
        def chart(i,j):
            v=np.zeros(3)
            for a in range(i+1):
                for b in range(j+1):
                    v+=comb(i,a)*comb(j,b)*zs**a*ps**(i-a)*zu**b*pu**(j-b)*spatial(a+b,i+j-a-b)
            return I(v[None,:])
        _,out=third_envelope([chart(a,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],
                           [chart(3-i,i) for i in range(4)])
        for i,row in enumerate(out):
            y=support(3-i,i)
            if not np.all((row.l<=y)&(y<=row.h)) or np.max(row.h-row.l)>5e-8:
                raise ArithmeticError(('The analytic third derivative on a sheared support chart was lost',i,row.l,row.h,y))


def wanted_height_bins(cfg,src,levels):
    from r939_enclose_the_lower_initial_spindle_after_preserving_the_signed_mirror_and_native_station_differences_and_the_true_bounded_field_cofactor import stop
    srcmeta=json.loads((src/cfg['native_clock']['info']).read_text())
    lo=p.q(srcmeta['domain_lo']);rel=srcmeta['released_options']
    clocks=[(p.q(srcmeta['normalized_d']),p.q(srcmeta['normalized_fade']))]+[(p.q(d),p.q(f)) for d,f in rel['clocks']]
    br=np.array([float(p.bound(q).l) for q in levels]);end=np.array([float(p.bound(q).h) for q in levels])
    active=np.zeros(len(levels)-1,dtype=bool)
    for row in json.loads((src/'required-physical-cells.json').read_text()):
        if not row['failed']:continue
        a,b=map(Q,row['z'])
        for k,(d,fade) in enumerate(clocks):
            if a>=lo+2*d+fade or (k and a>=p.q(rel['end'])):continue
            t,_,_=stop(a,b,lo,d)
            active|=(br[:-1]<=float(t.h))&(end[1:]>=float(t.l))
    if not np.any(active):raise ArithmeticError("No requested physical donor heights remain")
    return active

def main(cfg,src,out):
    ctx.prec=120;start=time.perf_counter();op=cfg['native_clock'];check_third_derivatives()
    with np.load(src/'tighter-native-physical-height-and-normal-angle-support-boxes.npz') as z:
        previous=[Q(int(a),int(b)) for a,b in z['height_fractions']]
        old_lo=z['lower'];old_hi=z['upper'];old_na=int(z['angles'])
    nz=(len(previous)-1)*op['new_z_parts'];na=old_na*op['new_angle_parts']
    Z0,Z1=previous[0],previous[-1]
    if any(v!=Z0+(Z1-Z0)*i/(len(previous)-1) for i,v in enumerate(previous)):
        raise ArithmeticError("The parent physical heights are not equally spaced")
    levels=[Z0+(Z1-Z0)*j/nz for j in range(nz+1)]
    low=np.array([float(p.bound(z).l) for z in levels]);high=np.array([float(p.bound(z).h) for z in levels])
    needed=wanted_height_bins(cfg,src,levels)
    trig=[2*arb.pi()*k/na for k in range(na)];mid=[(2*k+1)*arb.pi()/na for k in range(na)]
    cs=p.join([p.arf(x.cos()) for x in trig]);sn=p.join([p.arf(x.sin()) for x in trig])
    cm=p.join([p.arf(x.cos()) for x in mid]);sm=p.join([p.arf(x.sin()) for x in mid])
    half=p.arf((arb.pi()/na).tan());half=I(-half.h,half.h)
    with np.load(src/op['data']) as z:
        table=np.moveaxis(z['native_nodes'],3,2)
        w=SimpleNamespace(table=table,grid=z['native_rad'],angle=z['native_grid'],count=table.shape[1])
    L=np.full((6,nz*na),np.inf);H=np.full_like(L,-np.inf)
    DL=np.full((4,nz*na),np.inf);DH=np.full_like(DL,-np.inf)
    C0=np.full((6,nz*na),np.inf);C1=np.full_like(C0,-np.inf)
    mz=[p.bound((a+b)/2) for a,b in zip(levels,levels[1:])]
    midz=p.join(mz);zero=I(0);halfphi=p.arf(arb.pi()/na)
    rowcount=discarded=hits=0;maxzwidth=maxuwidth=0.;minjac=np.inf
    for ring in range(len(w.grid)-1):
        for st in range(0,w.count,op['batch']):
            js=np.arange(st,min(st+op['batch'],w.count))
            C,ref,ds,du=B.controls2(w,ring,js)
            coarse=(B.hull(C)+ref)[:,2]
            use=(coarse.l<=high[-1])&(coarse.h>=low[0])
            if not np.any(use):continue
            parts=[C[:,:,use]];rref=ref[use];ddu=du[use]
            for _ in range(op['radial_bisections']):parts=[child for C0 in parts for child in B.halfway(C0)]
            span=ds/(2**op['radial_bisections'])
            for cell in parts:
                Z=(B.hull(cell)+rref)[:,2]
                zz0=np.maximum(0,np.searchsorted(high[1:],Z.l,side='left'))
                zz1=np.minimum(nz-1,np.searchsorted(low[:-1],Z.h,side='right')-1)
                eligible=np.array([np.any(needed[max(0,i):j+1]) if i<=j else False for i,j in zip(zz0,zz1)])
                ids=np.flatnonzero(eligible)
                if not len(ids):continue
                means,vals,js0,ju0=data(cell[:,:,ids],rref[ids],span,ddu[ids])
                m=normal(vals);az=plane.midpoint_arc(m[:,0],m[:,1],cs,sn)
                left=zz0[ids];right=zz1[ids]
                for dk in range(int(np.max(right-left))+1):
                    zindex=left+dk;valid=(zindex<=right)&needed[np.minimum(zindex,nz-1)]
                    for ak in range(az.shape[1]):
                        # midpoint_arc pads to a rectangle by repeating the final covered angular bin.
                        keep=np.flatnonzero(valid&((az[:,ak]!=az[:,ak-1]) if ak else True))
                        if not len(keep):continue
                        Z=I(low[zindex[keep]],high[zindex[keep]+1]);angles=az[keep,ak]
                        subset=lambda rows:[a[keep] for a in rows]
                        found,jet,zw,uw=contract(subset(means),subset(vals),subset(js0),subset(ju0),span,ddu[ids][keep],
                                                  cm[angles],sm[angles],half,Z)
                        hits+=len(keep);discarded+=len(keep)-len(found)
                        if not len(found):continue
                        m=keep[found]
                        ddu0=ddu[ids][m]
                        third=[js0[3][m]/span,ju0[3][m]/ddu0,js0[5][m]/span,ju0[5][m]/ddu0]
                        support,derivative=third_envelope(jet,third)
                        _,_,_,jac=old.entries(jet)
                        target=zindex[keep][found]*na+angles[found]
                        for i,v in enumerate(support):
                            np.minimum.at(L[i],target,v.l);np.maximum.at(H[i],target,v.h)
                        for k,v in enumerate(derivative):
                            np.minimum.at(DL[k],target,v.l);np.maximum.at(DH[k],target,v.h)
                        # Only a true root of the midpoint equations can contribute to the center.
                        found0,J0,_,_=contract(subset(means),subset(vals),subset(js0),subset(ju0),span,ddu[ids][keep],
                            cm[angles],sm[angles],zero,midz[zindex[keep]])
                        if len(found0):
                            tar0=zindex[keep][found0]*na+angles[found0]
                            for k,v in enumerate(old.entries(J0)[0]):
                                np.minimum.at(C0[k],tar0,v.l);np.maximum.at(C1[k],tar0,v.h)
                        maxzwidth=max(maxzwidth,float(zw.max()));maxuwidth=max(maxuwidth,float(uw.max()))
                        minjac=min(minjac,float(jac.l.min()))
                rowcount+=len(ids)
        if ring%12==0:print('REGISTERED_NATIVE_INVERSE_PACKET',ring,rowcount,hits,discarded,flush=True)
    mask=np.repeat(needed,na);holes=int(np.sum(mask&~np.isfinite(L[0])))
    if holes or not minjac>0:raise ArithmeticError(('Invalid target chamber coverage',holes,float(minjac)))
    priorL=np.repeat(np.repeat(old_lo,op['new_z_parts'],axis=1),op['new_angle_parts'],axis=2).reshape(6,-1)
    priorH=np.repeat(np.repeat(old_hi,op['new_z_parts'],axis=1),op['new_angle_parts'],axis=2).reshape(6,-1)
    L[:,~mask]=priorL[:,~mask];H[:,~mask]=priorH[:,~mask]
    np.maximum(L,priorL,out=L);np.minimum(H,priorH,out=H)
    if np.any(H<L):raise ArithmeticError("Two true native covers disagree")
    if np.any(~np.isfinite(C0[:,mask])) or np.any(~np.isfinite(DL[:,mask])):raise ArithmeticError('Missing center or third derivative coverage')
    ii=np.flatnonzero(mask)
    R=[I(l[ii],h[ii]) for l,h in zip(L,H)];D=[I(l[ii],h[ii]) for l,h in zip(DL,DH)]
    derivatives=[(R[1],R[3]),(R[2],R[4]),(D[0],D[1]),(R[4],R[5]-R[0]),(D[1],D[2]),(R[1]+D[2],R[3]+D[3])]
    dz=p.bound(-(levels[1]-levels[0])/2,(levels[1]-levels[0])/2);du=I(-halfphi.h,halfphi.h)
    for k,(d1,d2) in enumerate(derivatives):
        ml=I(C0[k,ii],C1[k,ii])+d1*dz+d2*du
        L[k,ii]=np.maximum(L[k,ii],ml.l);H[k,ii]=np.minimum(H[k,ii],ml.h)
    if np.any(H<L):raise ArithmeticError('Physical midpoint envelopes disagree')
    relative=[]
    for lo,hi,l,h in zip(priorL,priorH,L,H):
        width=(hi-lo)[mask];current=(h-l)[mask];active=width>1e-14
        relative.append(np.quantile(current[active]/width[active],[.1,.5,.9,1.]).tolist())
    labels=np.array([[str(v.numerator),str(v.denominator)] for v in levels])
    np.savez_compressed(out/'centered-third-order-native-physical-support-and-derivative-boxes.npz',
                        lower=L.reshape(6,nz,na),upper=H.reshape(6,nz,na),height_fractions=labels,angles=na,refined_height=needed,
                        center_lower=C0.reshape(6,nz,na),center_upper=C1.reshape(6,nz,na),
                        third_lower=DL.reshape(4,nz,na),third_upper=DH.reshape(4,nz,na))
    result=dict(seconds=time.perf_counter()-start,original_native_subcells=rowcount,considered_target_incidences=hits,
                excluded_by_inverse=discarded,covered_target_cells=int(mask.sum()),inherited_target_cells=int((~mask).sum()),
                unresolved_required_cells=holes,relative_width_quantiles=relative,minimum_native_jacobian=minjac,
                maximum_source_fraction_after_restriction=[maxzwidth,maxuwidth])
    print('REGISTERED_NATIVE_INVERSE_ATLAS',json.dumps(result,allow_nan=False),flush=True)
    (out/'summary.json').write_text(json.dumps(result,allow_nan=False))

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
