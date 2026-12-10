"""Test the orbit's intrinsic geodesic curvature on its exact frozen spline, and price an exact constant-curvature Frenet correction."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_certify_the_fixed_eighth_order_thermal_support_of_the_actual_chiral_rolling_centers_on_its_entire_cap import mul,add,sub,inv,rt,dot,deriv,unit,cross

def field(rc,I):
    mid,C=rc;z=I-mid;B=[[arb(0)]*6 for _ in range(6)]
    for cs in reversed(C):
        for coef,p in zip(cs,B):
            for j in range(5,0,-1):p[j]=p[j]*z+p[j-1]
            p[0]=p[0]*z+coef
    X=B[:3];P=[deriv(x) for x in X];Q=[deriv(x) for x in P];speed=rt(dot(P,P));T=unit(P)
    raw=B[3:];q=dot(raw,T);N=unit([sub(b,mul(q,t)) for b,t in zip(raw,T)]);V=cross(N,T)
    d=inv(mul(speed,speed));g=mul(dot(Q,V),d);k=[-v for v in mul(dot(Q,N),d)]
    return g,k,speed,N,V
def wide(z):return [float(z.lower()),float(z.upper())]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=224
    fn=next(root.rglob('true-horizontal-maximum-test-binary-spline-input.npz'));assert hashlib.sha256(fn.read_bytes()).hexdigest()==cfg['input']
    z=np.load(fn);t=z['knots'];k=int(z['degree']);S=SimpleNamespace(X=BSpline(t,z['position_controls'],k,extrapolate='periodic'),raw=BSpline(t,z['raw_normal_controls'],k,extrapolate='periodic'),r0=.3)
    _,t,rec,_=diff_table(S);keys=list(rec);k0=keys[0];c=field(rec[k0],t[k0])[0][0]
    P=[];Ml=[arb(0)]*3;Nr=arb(0);Vp=arb(0)
    for k in keys:
        x0=t[k];x1=t[k+1];g,kp,speed,N,V=field(rec[k],(x0+x1)/2)
        P.append(dict(cell=int(k),parameter=wide((x0+x1)/2),geodesic_curvature=wide(g[0]),circumference_speed=wide(speed[0])))
    ming=arb(10);maxg=arb(-10);minK=arb(100);minGap=arb(100);gain=arb(0);maxspeed=arb(0);minspeed=arb(100);pieces=0
    for kidx in keys:
        a=t[kidx];step=(t[kidx+1]-a)/cfg['sub']
        for j in range(cfg['sub']):
            lo=a+step*j;mid=lo+step/2;I=box(lo,lo+step)
            A=field(rec[kidx],I);M=field(rec[kidx],mid)
            # Centered Taylor bounds avoid treating first and second derivatives as independently varying coefficients.
            g,k,sp,N,V=A
            def sharpen(w,m):
                v=w[:]
                if len(w)>3:v[2]=m[2]+3*(I-mid)*w[3]
                if len(w)>2:v[1]=m[1]+2*(I-mid)*v[2]
                if len(w)>1:v[0]=m[0]+(I-mid)*v[1]
                return v
            g=sharpen(g,M[0]);k=sharpen(k,M[1]);sp=sharpen(sp,M[2])
            ming=min(ming,g[0].lower());maxg=max(maxg,g[0].upper());minK=min(minK,k[0].lower());minspeed=min(minspeed,sp[0].lower());maxspeed=max(maxspeed,sp[0].upper())
            h2=add(mul(k,k),mul(g,g));G=g[:];G[0]-=c;plus=g[:];plus[0]+=c
            kt=rt(add(mul(k,k),mul(G,plus)));minGap=min(minGap,kt[0].lower())
            si=mul([-x for x in G],mul(add(k,mul(mul(g,plus),inv(add(k,kt)))),inv(h2)))
            ci=rt([1-si[0]**2]+[-v for v in mul(si,si)[1:]])
            den=ci[:];den[0]+=1;cm=[-v for v in mul(mul(si,si),inv(den))]
            for k2 in range(3):
                delta=add(mul(cm,N[k2]),mul(si,V[k2]))
                for jj in range(3):Ml[jj]=max(Ml[jj],(arb(2 if jj==2 else 1)*abs(delta[jj])).upper())
            Nr=max(Nr,max(abs(n[1]).upper() for n in N));Vp=max(Vp,max(abs(v[1]).upper() for v in V));pieces+=1
    low=min(P,key=lambda r:r['geodesic_curvature'][1]);high=max(P,key=lambda r:r['geodesic_curvature'][0])
    sep=arb(high['geodesic_curvature'][0])-arb(low['geodesic_curvature'][1]);speedlo=min(P,key=lambda r:r['circumference_speed'][1]);speedhi=max(P,key=lambda r:r['circumference_speed'][0])
    result=dict(input=cfg['input'],reference_parameter=wide(t[k0]),c=wide(c),boxes=pieces,
        g_range=[float(ming.lower()),float(maxg.upper())],point_low=low,point_high=high,point_separation=float(sep.lower()),
        speed_point_low=speedlo,speed_point_high=speedhi,global_speed=[float(minspeed.lower()),float(maxspeed.upper())],
        original_normal_curvature_lower=float(minK.lower()),corrected_normal_curvature_lower=float(minGap.lower()),
        normal_delta_euclidean_derivatives=[float((arb(3).sqrt()*v).upper()) for v in Ml],
        original_Nprime_norm_upper=float((arb(3).sqrt()*Nr).upper()))
    print(json.dumps(result),flush=True);(out/'actual-curvature-of-the-parabolic-orbit-and-its-corrected-normal.json').write_text(json.dumps(result))
if __name__=='__main__':main()
