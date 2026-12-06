"""Certify the remaining positive focal determinant after projecting each physical support Hessian onto one Schur direction."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
import r940_propagate_query_centered_physical_native_jets_through_the_remaining_lower_spindle_focal_cells as prior

q=prior.parent
p,phys,one,I=q.p,q.phys,q.one,q.I
signed=q.signed
inner,cross,mul,length,hull=signed.inner,signed.cross,signed.mul,signed.length,signed.hull
intersection=signed.intersection
original_margins=q.rank.determinant_margins
original_whole=q.whole
ctx=None
counts={}


def capture(*args):
    global ctx
    H,M=original_whole(*args)
    ctx=(args,M)
    return H,M


def triplet(H,y):
    return [H[0],y*H[3]-H[1],-H[2]+2*y*H[4]-y.sq()*H[5]]


def product(w,a):
    # The last two entries are y*h_phi-h_z and -(D_z-y D_phi)^2 h-y^2 h.
    return [w[0]*a[0],w[0]*a[1]-w[1]*a[0],w[0]*a[2]+2*w[1]*a[1]-w[2]*a[0]]


def geometry(ax,ay,tr,y):
    c,s=tr[1]
    A,Az,Azz=ax;B,Bz,Bzz=ay
    v=[A*c,B*s];vz=[Az*c,Bz*s];vu=[-A*s,B*c]
    zd=[a-y*b for a,b in zip(vz,vu)]
    acc=[-2*y*Az*s-Azz*c,2*y*Bz*c-Bzz*s]
    d=c*s*(A*Bz-B*Az)-y*A*B
    return v,zd,acc,d


def fixed(frame,curve,tr,y):
    frozen=isinstance(curve,p.Frozen)
    ax,ay=curve.axes if frozen else (one,one)
    v,zd,acc,d=geometry([a/ax for a in frame[0]],[b/ay for b in frame[1]],tr,y)
    x,z=v
    if frozen:
        h,hu,rho=curve.read(*v);n=length(v)
        grad=[(h*x-hu*z)/n,(h*z+hu*x)/n]
        val=n*h;hess=rho/(n*n.sq())
    else:
        m00,m01,m11=curve
        val=(m00*x.sq()+2*m01*x*z+m11*z.sq()).sqrt()
        grad=[(m00*x+m01*z)/val,(m01*x+m11*z)/val]
        hess=(m00*m11-m01.sq())/(val*val.sq())
    return [val,-inner(grad,zd),inner(grad,acc)-hess*d.sq()]


def native_quadratic(table,z,x,y,c,s):
    ids=phys.midpoint_arc(x,y,table.c,table.s)
    n=(x.sq()+y.sq()).sqrt();dphi=(table.cm[ids]*y[...,None]-table.sm[ids]*x[...,None])/n[...,None]*table.arc_ratio
    dphi=I(np.maximum(-table.half,dphi.l),np.minimum(table.half,dphi.h))
    valid=dphi.l<=dphi.h
    dphi=I(np.where(valid,dphi.l,0.),np.where(valid,dphi.h,0.))
    lo=max(0,min(len(table.z)-2,int(np.searchsorted(table.H[1:],z.l,side='left'))))
    hi=max(lo+1,min(len(table.z)-1,int(np.searchsorted(table.L[:-1],z.h,side='right'))))
    C=c[...,None];S=s[...,None];cc=C.sq();ss=S.sq();cs=2*C*S
    lower=[];upper=[]
    for i in range(lo,hi):
        a=max(float(z.l),table.L[i]);b=min(float(z.h),table.H[i+1])
        if a>b:continue
        R=[I(l[i,ids],u[i,ids]) for l,u in zip(table.lower,table.upper)]
        raw=cc*R[2]+cs*R[4]+ss*R[5]
        if table.refined[i]:
            A=[I(l[i,ids],u[i,ids]) for l,u in zip(table.low0,table.high0)]
            T=[I(l[i,ids],u[i,ids]) for l,u in zip(table.low3,table.high3)]
            center=cc*A[2]+cs*A[4]+ss*A[5]
            rz=cc*T[0]+cs*T[1]+ss*(R[1]+T[2])
            ru=cc*T[1]+cs*T[2]+ss*(R[3]+T[3])
            other=center+rz*(I(a,b)-table.mid[i])+ru*dphi
            low=np.maximum(raw.l,other.l);high=np.minimum(raw.h,other.h)
        else:low,high=raw.l,raw.h
        ok=valid&(low<=high)
        lower.append(np.where(ok,low,np.inf).min(axis=1));upper.append(np.where(ok,high,-np.inf).max(axis=1))
    if not lower:raise ArithmeticError("The normal-angle quadratic has no height chamber")
    res=I(np.min(lower,axis=0),np.max(upper,axis=0))
    if np.any(res.l>res.h):raise ArithmeticError("The normal-angle quadratic lost a genuine direction")
    return res


def moving(frame,table,tr,station,y,literal):
    z,c,dc=station
    if literal:
        H=table.direction(z,*tr[1])
        return [H[0],y*H[3]-H[1],-native_quadratic(table,z,*tr[1],one,-y)]
    ax,ay=[prior.ratio(frame[k],table.axis(z,k),c,dc) for k in (0,1)]
    v,zd,acc,d=geometry(ax,ay,tr,y);n=length(v);xi=d/n.sq()
    h,pz,k,hu,b,rho=table.direction(z,*v)
    x,t=v;grad=[(h*x-hu*t)/n,(h*t+hu*x)/n]
    quad=native_quadratic(table,z,*v,c,xi)
    return [n*h,-inner(grad,zd)-n*pz*c,
            inner(grad,acc)-2*c*pz*inner(v,zd)/n-n*(quad+pz*dc)]


def fade_difference(D,curve,frame,tr,y):
    fixed=curve.axes
    live_axes=[a+b for a,b in zip(fixed,D['axes'])]
    inv=[one/a for a in live_axes];finv=[one/a for a in fixed]
    diff=[-d/(a*f) for d,a,f in zip(D['axes'],live_axes,fixed)]
    c,s=tr[1]
    X=[frame[0][0]*c,frame[1][0]*s];Xz=[frame[0][1]*c,frame[1][1]*s]
    Xzz=[frame[0][2]*c,frame[1][2]*s];Xu=[-frame[0][0]*s,frame[1][0]*c]
    Xzu=[-frame[0][1]*s,frame[1][1]*c]
    Y=mul(inv,X);Z=mul(finv,X);dy=mul(diff,X);S=[hull(a,b) for a,b in zip(Y,Z)]
    ny,nz,ns=length(Y),length(Z),length(S)
    if min(ny.l.min(),nz.l.min(),ns.l.min())<=0:
        raise ValueError("The segment of the positive diagonal transformations crossed the origin")
    def geometry(V,n):
        return [q/n for q in V],[-V[1]/n,V[0]/n]
    ey,ty=geometry(Y,ny);ez,tz=geometry(Z,nz);es,ts=geometry(S,ns)
    hz,dz,rz=curve.read(*Z);hs,ds,rs=curve.read(*S);hy,dyh,ry=curve.read(*Y)
    err,derr,rr=D['signed'].read(*Y)
    g0=[hz*e+dz*t for e,t in zip(ez,tz)]
    gseg=[hs*e+ds*t for e,t in zip(es,ts)]
    dgmid=rs*inner(ts,dy)/ns
    dg=[err*e+derr*t+dgmid*st for e,t,st in zip(ey,ty,ts)]
    dv=ny*err+inner(gseg,dy)
    def led(w):
        return inner(dg,mul(inv,w))+inner(g0,mul(diff,w))
    # The curvature of the fixed curve at the two argument angles differs by at most L times
    # the length of their normalized connecting segment. The native-minus-frozen forcing
    # itself is enclosed on precisely the intersected cells, including across the angular seam.
    shift=D['signed'].lipschitz*length(dy)/ns
    dr=intersection(ry-rz,I(-shift.h,shift.h))
    detf=finv[0]*finv[1];deta=diff[0]*inv[1]+finv[0]*diff[1]
    delta_a=deta/detf;ratio_a=one+delta_a
    # nz/ny - 1 from the difference of squares; dy = Y-Z.
    drad=-inner([a+b for a,b in zip(Y,Z)],dy)/((nz+ny)*ny)
    nr=one+drad
    dscale=delta_a*(one+ratio_a)*nr*nr.sq()+drad*(nr.sq()+nr+one)
    scale=one+dscale
    curvature=(detf.sq()/(nz*nz.sq()))*(scale*(rr+dr)+dscale*rz)
    zz=cross(X,Xz);uu=cross(X,Xu)
    slope=[y*u-z for u,z in zip(Xu,Xz)]
    acc=[2*y*u-z for u,z in zip(Xzu,Xzz)]
    return [dv,led(slope),led(acc)-curvature*(zz-y*uu).sq()]


def group_sum(rows,W,extra,y):
    # Simultaneously retain the direct signed sum and the nearly exact saved partition of unity.
    m=len(rows)
    def sum_slot(j,d):
        a=[v[j] for v in rows];w=[v[d] for v in W[:m+1]]
        direct=sum((x*s for x,s in zip(a,w)),I(0))
        return intersection(direct,p.lookup_sum(a,w))
    result=sum_slot(2,0)+2*sum_slot(1,1)-sum_slot(0,2)
    for w,g in zip(W[m+1:],extra):
        result+=-w[2]*g[0]+2*y*w[1]*g[1]-y.sq()*w[0]*g[2]
    return result


def full_projection(context,y,ids):
    args,frame=context
    l,u,fr,terms,weights,tr0,_,_,arms,release,end,clocks,table,lo,_,_=args
    z=p.bound(l,u);tr={m:(co[ids],si[ids]) for m,(co,si) in tr0.items()}
    extra=p.angular_corrections(tr)
    curves=[fr[0],*fr[2:]]
    live=[];tags=[]
    for i,((d,fade),curve) in enumerate(zip(clocks,curves)):
        if l>=lo+2*d+fade:
            row=fixed(frame,curve,tr,y);tag=('frozen',i)
        elif u<=lo+2*d:
            station=prior.stop(l,u,lo,d);lit=u<=lo+d and u<=table.first
            row=moving(frame,table,tr,station,y,lit);tag=('live',0 if u<=lo+d else i+1)
        else:
            F=fixed(frame,curve,tr,y)
            delta=fade_difference(table.signed[i],curve,frame,tr,y)
            a,b,c=prior.switch(z,lo+2*d,lo+2*d+fade)
            err=product((one-a,-b,-c),delta);row=[x+v for x,v in zip(F,err)];tag=('fade',i)
        live.append(row);tags.append(tag)
    keep=[i for i in range(1,5) if tags[i]!=tags[0]] if l<end else []
    if u<=release:tau=(one,I(0),I(0))
    elif l>=end:tau=(I(0),I(0),I(0))
    else:
        a,b,c=prior.switch(z,release,end);tau=(one-a,-b,-c)
    frac=phys.mul(weights[0],tau);scale=sum((arms[i-1] for i in keep),I(0))
    first=[v-s*scale for v,s in zip(weights[0],frac)]
    W=[first,weights[1],*[[s*arms[i-1] for s in frac] for i in keep],*weights[2:]]
    rows=[live[0],fixed(frame,fr[1],tr,y),*[live[i] for i in keep]]
    for parts in terms:
        contributions=[(fixed(frame,mat,tr,y),scale) for mat,scale in parts]
        rows.append([sum((v[j]/scale for v,scale in contributions),I(0)) for j in range(3)])
    return group_sum(rows,W,extra,y)


def tightened(state,gram,alpha,H,r,theta):
    old=original_margins(state,gram,alpha,H,r,theta)
    E,F,G=[v+r*s for v,s in zip(gram,state[3])]
    t=r*alpha;a=(one+H[1].sq()).sqrt();rho=H[5]
    ids=np.flatnonzero((old[3].l<=0)&(E.l>0)&(t.l>0))
    if not len(ids):return old
    es,fs,gs,ts,aa,rr,bb,kk=[x[ids] for x in (E,F,G,t,a,rho,H[4],H[2])]
    shift=aa*fs/es;den=rr+ts/(es*aa)
    y=I((bb.mid()+shift.mid())/den.mid())
    bound=full_projection(ctx,y,ids)
    bound=intersection(bound,-kk+2*y*bb-y.sq()*rr)
    left=(gs-fs.sq()/es)*aa*aa.sq()/ts+bound+2*y*shift-y.sq()*ts/(es*aa)
    left+=(bb+shift-y*den).sq()/den
    det=(es+ts/(aa*rr))*(ts/(aa*aa.sq()))*left
    L=old[3].l.copy()
    L[ids]=np.maximum(L[ids],det.l)
    if np.any(L>old[3].h):raise ArithmeticError("The two independently evaluated enclosures of the final positive determinant are disjoint")
    counts['original_remaining_rechecked']+=len(ids)
    counts['new_strict_determinants']+=int(np.count_nonzero(L[ids]>0))
    counts['narrower_determinants']+=int(np.count_nonzero(L[ids]>old[3].l[ids]))
    old[3]=I(L,old[3].h)
    return old


def main(cfg,src,out):
    counts.update(original_remaining_rechecked=0,new_strict_determinants=0,narrower_determinants=0)
    q.whole=capture;q.rank.determinant_margins=tightened
    prior.main(cfg,src,out)
    record=json.loads((out/'summary.json').read_text())
    record.update(counts)
    (out/'summary.json').write_text(json.dumps(record,allow_nan=False))
    print('REGISTERED_COMMON_DIRECTION_SCHUR',json.dumps(record,allow_nan=False),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
