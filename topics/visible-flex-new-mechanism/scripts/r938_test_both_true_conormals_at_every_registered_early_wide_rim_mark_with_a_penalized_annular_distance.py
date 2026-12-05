"""Use a free boundary geodesic near each prescribed mark, with both true conormals and certified angular uncertainty."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
import r938_compare_every_shift_of_the_two_registered_wide_rims_with_a_globally_calibrated_new_radial_lapse as phases
import r938_certify_the_new_gauss_mean_and_every_hard_phase_after_independent_signed_radial_and_circumferential_changes as clocks
import r938_fit_the_full_earlier_wide_world_after_matching_its_donors_on_common_spatial_rays_and_releasing_its_horizontal_centers as earlier
gate=phases.gate
a=gate.a;dot=gate.dot;norm=gate.norm;unit=gate.unit

def lower_rims(native,index,count):
    src,_=gate.base.build.trace_table(native,1,index,1/512)
    c,t,_=[k[0] for k in src.coefficients(np.array([1/512]))]
    u2=phases.field_bound(c,2);t1=phases.field_bound(t,1)
    table=[gate.folds(c,count,0),gate.folds(t,count,0),gate.folds(c,count,1)]
    angle=[2*arb.pi()*i/count for i in range(count)]
    trig=[(z.cos(),z.sin()) for z in angle];out=[]
    for j in range(count):
        X,T,U=[[sum((v*trig[(j*i)%count][0]-w*trig[(j*i)%count][1] for i,(v,w) in enumerate(row)),arb(0))
                for row in layers] for layers in table]
        e=unit(U);tang=dot(T,e);V=[x-tang*d for x,d in zip(T,e)]
        out.append((X,unit(V),norm(U),norm(T),norm(V)))
    return out,u2,t1

def lower_box(g,d,u2,t1):
    X,T,s,t,p=g
    # The projector difference has operator norm equal to the sine of the angle.
    if not d*u2<s:raise ValueError('Lower angular interval too wide for its azimuthal tangent')
    err=(t1*d+t*d*u2/s)/p
    if not err<1:raise ValueError('Lower angular interval too wide for the radial conormal')
    r=d*s+d*d*u2/2
    return X,T,r,err.asin()

def cap_box(u,cap,shift,pose):
    S,H,cut,h,axis,_=cap;S,H,th,h=map(a,(S,H,cut,h))
    co,si=th.cos(),th.sin();cu,su=u.cos(),u.sin()
    if int(axis):cu,su=su,-cu
    x,y=si*cu,si*su;xt,yt=co*cu,co*su
    w=(x/co).atan()/h;b=(1-y*y).sqrt();d=(1-h*h*y*y).sqrt()
    wt=(co*xt+si*x)/(h*(co*co+x*x));bt=-y*yt/b
    sw,cw=w.sin(),w.cos()
    X=[S*h*b*sw,S*gate.ell_integral(y,h),H-S*h+S*h*b*cw]
    # Increasing annular s runs toward the pole, hence minus the outward theta derivative.
    T=[-h*(bt*sw+b*cw*wt),-d*yt/b,-h*(bt*cw-b*sw*wt)]
    if int(axis):X=[-X[1],X[0],X[2]];T=[-T[1],T[0],T[2]]
    co,si=a(float(pose[0])).cos(),a(float(pose[0])).sin()
    def rotated(v):return [co*v[0]-si*v[1],si*v[0]+co*v[1],v[2]]
    X=rotated([v+a(float(s)) for v,s in zip(X,shift)])
    X=[v+a(float(s)) for v,s in zip(X,pose[1:4])]
    return X,rotated(T)

def cap_enclosure(u,d,cap,shift,pose):
    X,T=cap_box(u,cap,shift,pose)
    Y,V=cap_box(u+(-d).union(d),cap,shift,pose)
    # Spherical arclength of the true polar circle bounds every displacement.
    dx=a(float(cap[0]))*a(float(cap[2])).sin()*d
    dv=sum((abs(w-z).upper()**2 for w,z in zip(V,T)),arb(0)).sqrt().upper()
    if not dv<2:raise ValueError('Cannot enclose the polar conormal on this interval')
    return X,T,dx,2*(dv/2).asin()

def angle(a0,b):
    # Point end data and candidate unit vector have interval arithmetic roundoff.
    # acos is decreasing, so use a safe upper endpoint of the cosine.
    x=dot(a0,b).upper()
    if x>=1:return arb(0)
    return max(x,arb(-1)).acos().lower()

def loss(theta,d,B):
    t=max(arb(0),theta.lower())
    leg=min(d.lower(),(t/B).lower())
    if leg<=0:return arb(0)
    return (leg-(t.sin()-(t-B*leg).sin())/B).lower()

def candidates(D,T,U,B,d):
    def mid(v):return np.array([float(z.mid()) for z in v])
    p,first,last=map(mid,(D,T,U))
    B=float(B);d=float(d)
    def val(w):
        w=w/max(1e-15,np.linalg.norm(w))
        t=np.arccos(np.clip([w@first,w@last],-1,1));l=np.minimum(d,t/B)
        return p@w+(l-(np.sin(t)-np.sin(t-B*l))/B).sum()
    golden=(1+5**.5)/2
    z=1-2*(np.arange(64)+.5)/64;ax=np.sqrt(1-z*z)
    us=np.arange(64)*2*np.pi/golden
    dirs=np.vstack((np.column_stack((ax*np.cos(us),ax*np.sin(us),z)),p,-first,-last))
    vals=[val(v) for v in dirs];j=np.argsort(vals)[-2:]
    out=[dirs[i] for i in j]
    for i in j:
        ans=minimize(lambda w:-val(w),dirs[i],method='BFGS',options={'gtol':2e-6,'maxiter':19})
        if np.isfinite(ans.x).all() and np.linalg.norm(ans.x)>1e-10:out.append(ans.x)
    return out

def run_rims(lower,cap,shift,pose,beta,tab,knots,sigma,nu,L0,eps,etas):
    low,u2,t1=lower;M=len(low);sc=clocks.RationalScale(knots,sigma,False);lp=clocks.RationalScale(knots,nu,False)
    L=arb(0);pmin=None;t=Q(0)
    # Profile subdivision uses the exact dyadic breaks used in the reference certificate.
    for dt,cell in tab:
        ww=sc.interval(t,t+dt)[0];vv=lp.interval(t,t+dt)[0];_,al,p=cell[:3]
        L+=a(dt)*(ww+vv).exp()/al.sqrt();pv=(ww.exp()*p).lower()
        pmin=pv if pmin is None else min(pmin,pv);t+=dt
    if t!=1 or not pmin>0:raise ValueError('The whole positive radial reference is required')
    A=(1-eps).sqrt();C=(1+eps).sqrt();leg=(A*L/2).lower();full=(C*L).upper()
    B=(arb(5)/(a(float(cap[1]))+a(float(pose[3])))).upper()
    drift=(L.upper()*((C/A)**2-1).sqrt()/pmin).upper()
    byside=[None,None];count=0
    for j,g in enumerate(low):
        u=2*arb.pi()*j/M;v=u+beta
        for side in (0,1):
            for tr in etas:
                eta=a(Q(tr));err=((C-A)*L/(eta*A*pmin)).upper()
                lwin=err+(drift if side else 0);hwin=err+(0 if side else drift)
                X,T,xr,te=lower_box(g,lwin,u2,t1)
                Y,U,yr,ue=cap_enclosure(v,hwin,cap,shift,pose)
                if side:ue+=eta.asin()
                else:te+=eta.asin()
                D=[y-x for x,y in zip(X,Y)]
                rays=candidates(D,T,U,B,leg)
                for ray in rays:
                    w=unit([a(float(t)) for t in ray])
                    t0=(angle(w,T)-te).lower();t1a=(angle(w,U)-ue).lower()
                    chord=(dot(w,D)-xr-yr).lower()
                    charge=(loss(t0,leg,B)+loss(t1a,leg,B)).lower()
                    margin=(chord+charge-full).lower();count+=1
                    if byside[side] is None or margin>byside[side][0]:
                        byside[side]=(margin,dict(mark=[j,M],penalized='upper' if side else 'lower',eta=tr,
                          margin_lower=str(margin),chord_projection_lower=str(chord),turn_charge_lower=str(charge),
                          angle_windows=[str(lwin),str(hwin)],angles_lower=[str(t0),str(t1a)],ray=ray.tolist(),
                          strict_exclusion=bool(margin>0)))
    return dict(length=str(L),P_lower=str(pmin),curvature_bound=str(B),angular_drift=str(drift),length_upper=str(full),
                trials=count,both=[w for v,w in byside],strict_exclusion=any(v>0 for v,w in byside))

def main():
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,type=Path,required=True)
    ar=ap.parse_args();cfg=json.loads(ar.config.read_bytes());out=ar.out;out.mkdir(exist_ok=True);ctx.prec=152
    def read(slot,key):
        g=cfg[slot][key];p=ar.input/slot/g['name'];v=p.read_bytes()
        if len(v)!=g['bytes'] or hashlib.sha256(v).hexdigest()!=g['sha256']:raise ValueError('Input identity differs')
        if p.suffix=='.json':return json.loads(v)
        with np.load(p,allow_pickle=False) as data:return {k:data[k] for k in data.files}
    start=time.perf_counter_ns();doc=dict(status='reading two true hard rim registers',bodies=[],old_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    save()
    try:
        n=read('native','samples');df=read('native','definition');ring=cfg['shifted']['ring']
        raw=lower_rims(n,ring,cfg['free_mark']['marks'])
        prev=read('new_return','summary')
        for i,prior in enumerate(prev['bodies']):
            pref=str(i)+'_';p=read('pose_return',pref+'state');cap=p['cap'].tolist();z=read('new_return',pref+'world')
            pose=z['pose'];phase=read('pose_return',pref+'envelope'+str(prior['phase_index']))['phase']
            beta=2*arb.pi()*int(phase[0])/int(phase[1])
            if abs(float(beta.mid())-float(z['beta']))>1e-12:raise ValueError('Phase is different')
            beta=beta.union(a(float(z['beta'])))
            if float(p['shift'][2])!=0:raise ValueError('The lower reflection plane and polar height must use the same origin')
            profile=earlier.previous.ref.build.Profiles(earlier.previous.ref.build.Edges(df['controls'],Q(float(n['t'][ring])),
                  float(p['L']),cap[0],cap[2]),p['knots'],10.42)
            depth=5
            intervals=phases.cells(profile,p['metric'],depth,Q(1,5))
            edges=[Q(float(x)) for x in profile.x]; widths=[(u-t)/2**depth for t,u in zip(edges,edges[1:]) for _ in range(2**depth)]
            r=run_rims(raw,cap,p['shift'],pose,beta,list(zip(widths,intervals)),z['knots'],z['sigma'],z['nu'],
                 float(z['L']),a(Q(1,10**6)),cfg['free_mark']['etas'])
            doc['bodies'].append(dict(cap=cap,pose=pose.tolist(),phase=phase.tolist(),**r));save()
        doc['status']='complete';save()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));save();raise
if __name__=='__main__':main()
