"""Directed curvature, radius and support budgets for one fixed continuum-thermal cap, including its exact parabolic contact."""
import hashlib,json,sys,math
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_enclose_every_contact_normal_against_the_entire_actual_chiral_rolling_curve import bounds,flow_gate

def mul(a,b):return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(min(len(a),len(b)))]
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def inv(a):
    if not a[0]>0:raise ArithmeticError('positive jet denominator unresolved')
    b=[1/a[0]]
    for i in range(1,len(a)):b.append(-sum(a[j]*b[i-j] for j in range(1,i+1))*b[0])
    return b
def rt(a):
    if not a[0]>0:raise ArithmeticError('positive jet root unresolved')
    b=[a[0].sqrt()]
    for i in range(1,len(a)):b.append((a[i]-sum(b[j]*b[i-j] for j in range(1,i)))/(2*b[0]))
    return b
def dot(a,b):return [sum(q) for q in zip(*(mul(x,y) for x,y in zip(a,b)))]
def deriv(a):return [(j+1)*v for j,v in enumerate(a[1:])]
def unit(a):return [mul(x,inv(rt(dot(a,a)))) for x in a]
def cross(a,b):return [sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def angular(a,speed):return mul(deriv(a),inv(speed))
def jets(rec,I,rho,kp):
    mid,C=rec;z=I-mid
    B=[[arb(0)]*5 for i in range(6)]
    for cs in reversed(C):
        for c,p in zip(cs,B):
            for j in range(4,0,-1):p[j]=p[j]*z+p[j-1]
            p[0]=p[0]*z+c
    X=B[:3];raw=[p[:4] for p in B[3:]];Xp=[deriv(p) for p in X];T=unit(Xp)
    q=dot(raw,T);N=unit([sub(b,mul(q,a)) for a,b in zip(T,raw)])
    V=cross(N,T);nu=[deriv(p) for p in N];z=N[2];one=[arb(1)]+[arb(0)]*3;co=rt(sub(one,mul(z,z)))
    invco=inv(co);uv=mul(sub(mul(N[0],nu[1]),mul(N[1],nu[0])),mul(invco,invco))
    k=mul(dot(nu,T),inv(rt(dot(Xp,Xp))));m=mul(dot(nu,V),inv(rt(dot(Xp,Xp))));q=mul(m,inv(k));M=add(one,mul(q,q))
    slope=mul(rt(dot(nu,nu)),inv(mul(uv,co)))
    C0=mul(rt([8*t/(9*kp) for t in mul(k,mul(M,rt(M)))]),inv(mul(slope,rt(slope))))
    C1=angular(C0,uv);C2=angular(C1,uv)
    b1=mul(mul(nu[2],invco),inv(uv));b2=angular(b1,uv)
    Y=[sub(x,[rho*v for v in n]) for x,n in zip(X,N)];Yp=[deriv(x) for x in Y]
    v=bounds([[p[0] for p in Z] for Z in (Y,N,Yp,nu)])
    return v,[b1[0],b2[0],C0[0],C1[0],C2[0],rt(dot(Yp,Yp))[0]]
def cap(cfg,S,kp,cut,field=None,radius_bound=None):
    evaluate=jets if field is None else field
    _,kn,rec,_=diff_table(S);ms=[];es=[];B=[0.]*6;minC=1e10
    for k,rc in rec.items():
        mid=(kn[k]+kn[k+1])/2;p,_=evaluate(rc,mid,ar(S.r0),kp);ms.append(p)
        parts=[]
        for j in range(16):
            h=(kn[k+1]-kn[k])/16;lo=kn[k]+j*h
            v,a=evaluate(rc,box(lo,lo+h),ar(S.r0),kp);parts.append(v)
            for n,y in enumerate(a):B[n]=max(B[n],np.nextafter(float(abs(y).upper()),np.inf))
            minC=min(minC,np.nextafter(float(a[2].lower()),-np.inf))
        parts=np.array(parts);es.append(np.stack([parts[...,0].min(axis=0),parts[...,1].max(axis=0)],axis=-1))
    mid=np.array(ms);ent=np.array(es)
    zlo=arb(float(ent[:,1,2,0].min())).asin();zhi=arb(float(ent[:,1,2,1].max())).asin()
    b1,b2,C,C1,C2,speed=map(arb,B)
    W=ar(cfg['thermal_width']);T=ar(cfg['thermal_peak']);delta=ar(cfg['delta']);rho=ar(S.r0)
    top=zhi+max(float(W.upper()),float(cut.upper()))+arb('1e-12')
    if not top<arb.pi()/2 or minC<=0:raise ArithmeticError('contact/taper leaves its regular spherical region')
    ang=box(zlo,top);co=ang.cos().lower();tv=(1/co)
    G=(1+(b1/co)**2).sqrt();H=b2/co**2+tv+b1*tv/co
    # For s=I_x(8,8), s>=x^8/8 by integrating from 0 to x/2. Uniform circle density gives KL below L.
    A=1+(4*ar(2*np.pi)*speed/T).log()
    if not A>1:raise ArithmeticError('entropy majorant too small')
    beta_inv=arb(math.factorial(15))/(math.factorial(7)**2)
    tiny=arb(2)**-48; loss=arb(0);pos=arb(0);maxs=arb(0)
    for level in range(48):
        for k in range(16):
            start=arb(2)**(-level-1);x=box(start*(1+arb(k)/16),start*(1+arb(k+1)/16))
            s0=min(arb(1).upper(),(beta_inv*x**8/8).upper())
            d1=beta_inv*x**7*(1-x)**7
            d2=7*beta_inv*x**6*(1-x)**6*(1-2*x)
            L=A-8*x.log()
            loss=max(loss,(L*T*(s0+d1*H/W+abs(d2)*G**2/W**2)).upper())
            pos=max(pos,(L*T*(s0+d1*G/W)).upper())
            maxs=max(maxs,(L*T*s0).upper())
    # On x in (0,2^-48), L<=A+8/x so all singular weights retain at least the fifth power.
    small=T*beta_inv*(A*tiny+8)*tiny**5
    loss=max(loss,(small*(1+H/W+7*G**2/W**2)).upper(),(A*T).upper())
    pos=max(pos,(small*(1+G/W)).upper(),(A*T).upper())
    h0=arb(3)/2*delta.sqrt(); cp=h0*(C*cut+C*arb('3.5')*G+C1*cut/co)
    cr=h0*(45*C*G**2/cut+arb('3.5')*C*H+7*C1*G/co+cut*(C2/co**2+C1*tv/co))
    slack=arb(1)/50000
    fg=flow_gate(mid,ent,rho,arb(143)/500,score_slack=float(slack.upper())+1e-16)
    mag=np.maximum(abs(ent[:,0,:,0]),abs(ent[:,0,:,1]));radius=arb('1.409548141') if radius_bound is None else radius_bound
    # The explicitly restored spline hash is the same input as the 1.409548141 global radius certificate.
    logp=1+(ar(2*np.pi)*speed/(2*T)).log()-slack/T;prob=logp.exp()
    minflow=arb(float(fg['certified_minimum'])) if not fg['unresolved'] and not fg['remaining'] else arb(-2)
    clr=minflow-(minflow+2)*prob-pos-cp
    return dict(absolute_boundary_bounds=B,C_lower=minC,z_min=float(zlo.lower()),z_max=float(zhi.upper()),
        quantitative_near_support=fg,KL_radius_tensor_loss=float(loss.upper()),KL_position_distance=float(pos.upper()),
        cusp_tensor_loss=float(cr.upper()),cusp_position_distance=float(cp.upper()),log_off_max_probability_upper=float(logp.upper()),
        complete_regular_radius_lower=float((rho-loss-cr).lower()),centered_radius_upper=float((radius+pos+cp).upper()),
        true_flow_lower=float(clr.lower()),true_temperature=float(T),true_width=float(W),true_delta=float(delta))
def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    file=f('true-horizontal-maximum-test-binary-spline-input.npz');sig=hashlib.sha256(file.read_bytes()).hexdigest()
    assert sig=='0975d1ef696d58a6f07664f08fea363ef5600ac3f6b801fb48c97207f50a73f1'
    z=np.load(file);kn=z['knots'];k=int(z['degree']);S=SimpleNamespace(X=BSpline(kn,z['position_controls'],k,extrapolate='periodic'),raw=BSpline(kn,z['raw_normal_controls'],k,extrapolate='periodic'),r0=float(np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz'))['r0']))
    cut=ar(np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz'))['width'])
    r=cap(cfg,S,ar(cfg['Kprime']),cut);r['input_sha']=sig
    print(json.dumps(r),flush=True);(out/'actual-directed-continuum-thermal-cap-budget.json').write_text(json.dumps(r))
if __name__=='__main__':main()
