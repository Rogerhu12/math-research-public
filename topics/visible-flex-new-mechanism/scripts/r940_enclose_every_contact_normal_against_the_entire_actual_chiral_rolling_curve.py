"""Check whether every prescribed parabolic normal exposes its own rolling center on the entire periodic curve."""
import hashlib,json,sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,dot,diff_table,ContactSupport

def norm(v): return dot(v,v).sqrt()
def vect(rec,I,rho):
    mid,C=rec;z=I-mid;v=C[-1][:];v1=[arb(0)]*6;v2=[arb(0)]*6
    for c in reversed(C[:-1]):
        v2=[a*z+2*b for a,b in zip(v2,v1)];v1=[a*z+b for a,b in zip(v1,v)]
        v=[a*z+b for a,b in zip(v,c)]
    rp=v[3:];sp=norm(v1[:3])
    if not sp>0:return None
    T=[a/sp for a in v1[:3]];sigma=dot(v2[:3],T)
    Tp=[(a-sigma*b)/sp for a,b in zip(v2[:3],T)]
    a=dot(T,rp);ap=dot(Tp,rp)+dot(T,v1[3:]);Z=[a0-a*b for a0,b in zip(rp,T)]
    h=norm(Z)
    if not h>0:return None
    N=[a/h for a in Z];Zp=[raw-ap*t-a*tp for raw,t,tp in zip(v1[3:],T,Tp)];na=dot(N,Zp)
    Np=[(a-na*b)/h for a,b in zip(Zp,N)]
    Y=[a-rho*b for a,b in zip(v[:3],N)];Yp=[a-rho*b for a,b in zip(v1[:3],Np)]
    return [Y,N,Yp,Np]
def inf(x):return np.nextafter(x,-np.inf)
def sup(x):return np.nextafter(x,np.inf)
def bounds(values):
    return np.array([[[inf(float(x.lower())),sup(float(x.upper()))] for x in row] for row in values])
def valdotlo(x,y):
    v=np.minimum(np.minimum(x[...,0]*y[...,0],x[...,1]*y[...,1]),np.minimum(x[...,1]*y[...,0],x[...,0]*y[...,1]))
    v=inf(v);return inf(inf(v[...,0]+v[...,1])+v[...,2])
def sub(x,y):return np.stack([inf(x[...,0]-y[...,1]),sup(x[...,1]-y[...,0])],axis=-1)
def absdot(x,y):
    a=sup(np.maximum(abs(x[...,0]),abs(x[...,1]))*np.maximum(abs(y[...,0]),abs(y[...,1])))
    return sup(sup(a[...,0]+a[...,1])+a[...,2])
def flow_gate(mid,ent,rho,dd,score_slack=0.):
    # For each actual unit normal, any rolling center attaining its maximum must
    # beat the sampled comparison centers. Enclose all such possible owners.
    # The optional azimuth test only excludes normals below the actual rim.
    def bound(z):return np.array([inf(float(z.lower())),sup(float(z.upper()))])
    def times(x,y):
        allv=np.stack([x[...,0]*y[...,0],x[...,0]*y[...,1],x[...,1]*y[...,0],x[...,1]*y[...,1]],axis=-1)
        return np.stack([inf(allv.min(axis=-1)),sup(allv.max(axis=-1))],axis=-1)
    W=ent[:,0];rim=ent[:,1];Y=mid[::12,0];t=arb.pi()
    lowangle=arb(min(inf(float(x)) for x in rim[:,2,0])).asin()
    zlo=arb(0);stack=[(i,32,j,12,0) for i in range(32) for j in range(12)]
    visited=0;accepted=0;excluded=0;worst=np.inf;unresolved=[]
    while stack:
        i,n,j,m,depth=stack.pop();visited+=1
        a=box(2*t*i/n,2*t*(i+1)/n);v=lowangle+(t/2-lowangle)*box(arb(j)/m,arb(j+1)/m)
        cs=bound(a.cos());sn=bound(a.sin());cv=bound(v.cos());sv=bound(v.sin())
        cross=sub(times(rim[:,0],sn),times(rim[:,1],cs))
        rr=(cross[:,0]<=0)&(cross[:,1]>=0)
        if rr.any() and sv[1]<rim[rr,2,0].min():excluded+=1;continue
        normal=np.stack([times(cv,cs),times(cv,sn),sv]);q=valdotlo(Y,normal).max()
        active=(-valdotlo(W,-normal[...,::-1])>=inf(q-score_slack))
        if not active.any():raise ArithmeticError('comparison directions lost all centers')
        pn=normal.copy();pn[2]=times(sv,bound(arb(1)/100))
        ratio=(arb(1)-arb(99)/100*box(arb(sv[0]),arb(sv[1]))**2)
        pad=inf(float(((rho-dd)*ratio).lower()))
        reserve=inf(valdotlo(W[active],pn).min()+pad)
        if reserve>0:worst=min(worst,float(reserve));accepted+=1;continue
        if depth>=16:
            unresolved.append([i,n,j,m,float(reserve)])
            if len(unresolved)>=12:break
            continue
        if 4*m>=n:stack.extend((2*i+k,2*n,j,m,depth+1) for k in (0,1))
        else:stack.extend((i,n,2*j+k,2*m,depth+1) for k in (0,1))
    return dict(rational_required_radius='143/500',P='diag(1,1,1/100)',visited=visited,accepted=accepted,
        below_rim=excluded,certified_minimum=worst,remaining=len(stack),unresolved=unresolved)

def work(S, eval_field=None):
    evaluate=vect if eval_field is None else eval_field
    tt,T,rec,_=diff_table(S);keys=list(rec);period=len(keys);rho=ar(S.r0)
    @lru_cache(maxsize=30000)
    def data(i,h,j):
        k=keys[i];a=T[k];d=(T[k+1]-a)/(2**h);lo=a+j*d;hi=lo+d;m=(lo+hi)/2
        mid=evaluate(rec[k],m,rho);v=evaluate(rec[k],box(lo,hi),rho)
        if mid is None or v is None:raise ArithmeticError('unresolved local normalization')
        return bounds(mid),bounds(v),sup(float((d/2).upper()))
    refine=16
    full=[data(i,0,0) for i in range(period)]
    mid=np.array([a[0] for a in full]);width=np.array([a[2] for a in full])
    fine=np.array([[data(i,4,j)[1] for j in range(refine)] for i in range(period)])
    ent=np.stack([fine[...,0].min(axis=1),fine[...,1].max(axis=1)],axis=-1)
    fine=fine.reshape(-1,4,3,2)
    rot=ent[:,1].copy();rot[:,0]=-ent[:,1,1,::-1];rot[:,1]=ent[:,1,0];rot[:,2]=0
    planar_deriv=float(valdotlo(rot,ent[:,3]).min())
    # Enclose each arc and both its represented polygon endpoints in one convex box avoiding the origin.
    polygon=[]
    for k in keys:
        z=evaluate(rec[k],T[k],rho)[1][:2];polygon.append([float(v.mid()) for v in z])
    polygon=np.array(polygon);nextp=np.roll(polygon,-1,axis=0)
    lo=np.minimum(ent[:,1,:2,0],np.minimum(polygon,nextp))
    hi=np.maximum(ent[:,1,:2,1],np.maximum(polygon,nextp))
    avoids_origin=bool(np.all(np.any((lo>0)|(hi<0),axis=1)))
    from fractions import Fraction
    winding=0
    for a,b in zip(polygon,nextp):
        if (a[1]<=0<b[1]) or (b[1]<=0<a[1]):
            x,y=map(Fraction.from_float,a);z,w=map(Fraction.from_float,b);cross=x*w-y*z
            if a[1]<=0<b[1] and cross>0:winding+=1
            if b[1]<=0<a[1] and cross<0:winding-=1
    result=dict(azimuth_numerator_lower=planar_deriv,upper_rim_vertical_normal=float(ent[:,1,2,1].max()),
        winding_polygon=winding,all_arc_boxes_avoid_origin=avoids_origin)
    for count in (128,64,32,16,8,4,2,1,0):
        low=min(valdotlo(fine[:,2],np.roll(fine[:,3],j,axis=0)).min() for j in range(-count,count+1))
        if low>0:break
    if low<=0:
        actual=valdotlo(mid[:,2],mid[:,3]);upper=-valdotlo(mid[:,2],-mid[:,3,:,::-1]);i=int(np.argmin(upper))
        return dict(local_gate_unresolved=True,coarse_lower=float(low),midpoint_lower_min=float(actual.min()),midpoint_upper_min=float(upper[i]),actual_signed_cell=i,original_cells=period)
    mag=sup(np.maximum(abs(ent[:,0,:,0]),abs(ent[:,0,:,1]))**2)
    rr=sup(np.sqrt(sup(sup(mag[:,0]+mag[:,1])+mag[:,2])))
    result.update(centered_outer_ball_radius_upper=float(sup(float(S.r0)+rr.max())),diagonal_fine_cells=refine*period,diagonal_neighbours=count,all_intermediate_derivative_products_lower=float(low),original_cells=period)
    def margin(m1,e1,w1,m2,e2,w2):
        dm=sub(m1[...,0,:,:],m2[...,0,:,:]);de=sub(e1[...,0,:,:],e2[...,0,:,:]);dn=sub(e1[...,1,:,:],e2[...,1,:,:])
        h=valdotlo(dm,m1[...,1,:,:]);uu=absdot(de,e1[...,3,:,:]);vv=absdot(e2[...,2,:,:],dn)
        return np.maximum(valdotlo(de,e1[...,1,:,:]),inf(inf(h-sup(w1*uu))-sup(w2*vv)))
    tails=[];marg=np.inf;far=0
    for i in range(period):
        a=np.arange(period);d=np.abs(a-i);a=a[(np.minimum(d,period-d)+1)*refine+1>count]
        lower=margin(mid[i],ent[i],width[i],mid[a],ent[a],width[a])
        ok=lower>0;far+=int(ok.sum())
        if ok.any():marg=min(marg,float(lower[ok].min()))
        tails.extend((i,0,0,int(j),0,0) for j in a[~ok])
    result.update(coarse_far_certified=far,coarse_far_adaptive=len(tails))
    extra=0;deep=0;uncertain=[];counterexample=None
    while tails:
        i,h,j,k,t,l=tails.pop()
        if min(h,t)>=4:
            di=i*refine+j*refine//2**h;dk=k*refine+l*refine//2**t;mu=abs(di-dk)
            if min(mu,period*refine-mu)<=count:continue
        dist=abs(i+(j+.5)/(2**h)-k-(l+.5)/(2**t))
        if (min(dist,period-dist)+.5*(2.**-h+2.**-t))*refine+1<=count:continue
        u,ue,uw=data(i,h,j);v,ve,vw=data(k,t,l)
        z=float(margin(u,ue,uw,v,ve,vw))
        if z>0:
            marg=min(marg,z);extra+=1;deep=max(deep,h+t);continue
        diff=sub(u[0],v[0]);upper=-valdotlo(diff,-u[1][...,::-1])
        if upper<0:
            counterexample=dict(cells=[i,h,j,k,t,l],gap_upper=float(upper));break
        if h+t>=30:
            uncertain.append([i,h,j,k,t,l])
            if len(uncertain)>=20:break
            continue
        if uw>=vw:tails.extend([(i,h+1,2*j+b,k,t,l) for b in (0,1)])
        else:tails.extend([(i,h,j,k,t+1,2*l+b) for b in (0,1)])
    result.update(certified_far_lower=marg,extra_certified=extra,depth=deep,unresolved_saved=uncertain,
        remaining=len(tails),negative_witness=counterexample)
    if not tails and not uncertain and counterexample is None:
        result['flow']=flow_gate(mid,ent,rho,arb(143)/500)
    return result
def main():
    ctx.prec=180;cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    fn=f('actual-chiral-parabolic-port-for-the-positive-disk.npz')
    from scipy.interpolate import BSpline
    from types import SimpleNamespace
    rawfile=f('true-horizontal-maximum-test-binary-spline-input.npz')
    assert hashlib.sha256(rawfile.read_bytes()).hexdigest()=='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1'
    raw=np.load(rawfile);kn=raw['knots'];d=int(raw['degree'])
    S=SimpleNamespace(X=BSpline(kn,raw['position_controls'],d,extrapolate='periodic'),raw=BSpline(kn,raw['raw_normal_controls'],d,extrapolate='periodic'),r0=float(np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz'))['r0']))
    import io
    bb=io.BytesIO();np.savez_compressed(bb,knots=S.X.t,position_controls=S.X.c,raw_normal_controls=S.raw.c,degree=9)
    spline_sha=hashlib.sha256(bb.getvalue()).hexdigest()
    print(json.dumps(dict(spline_sha=spline_sha,owned_input=(spline_sha=='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1'))),flush=True)
    r=work(S);r['port_sha']=hashlib.sha256(fn.read_bytes()).hexdigest()
    print(json.dumps(r),flush=True);(out/'whole-contact-normal-exposure.json').write_text(json.dumps(r))
if __name__=='__main__':main()
