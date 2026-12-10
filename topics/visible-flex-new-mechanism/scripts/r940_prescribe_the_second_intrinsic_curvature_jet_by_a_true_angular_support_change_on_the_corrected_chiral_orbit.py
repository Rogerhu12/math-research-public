"""Enclose the actual second intrinsic curvature load and an exact compact spherical repair on the new physical parabolic port."""
import hashlib,json,sys,math
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_enclose_every_real_rolling_contact_and_the_complete_thermal_cap_on_the_constant_geodesic_curvature_port import Orbit
from r940_certify_the_fixed_eighth_order_thermal_support_of_the_actual_chiral_rolling_centers_on_its_entire_cap import mul,sub,add,inv,rt,dot,deriv,cross,angular
def scale(c,p):return [c*z for z in p]
def jet(orb,rc,I,r,gamma):
    M=I.mid();X,T,N,V,P,sp=orb.data(rc,I)
    if not (I-M).is_zero():
        x,t,n,v,_,s=orb.data(rc,M)
        def sharp(z,a):
            w=z[:]
            for i in range(len(w)-2,-1,-1):w[i]=a[i]+(i+1)*(I-M)*w[i+1]
            return w
        X=[sharp(z,j) for z,j in zip(X,x)];T=[sharp(z,j) for z,j in zip(T,t)];N=[sharp(z,j) for z,j in zip(N,n)]
        V=[sharp(z,j) for z,j in zip(V,v)];sp=sharp(sp,s)
    nu=[deriv(z) for z in N];n2=[deriv(z) for z in nu];su=rt(dot(nu,nu));tau=[mul(z,inv(su)) for z in nu];ns=cross(N,tau)
    k=mul(dot(nu,T),inv(sp));m=mul(dot(nu,V),inv(sp));q=mul(m,inv(k));q2=mul(q,q);one=[arb(1)]+[arb(0)]*(len(q2)-1)
    mm=add(one,q2);A=inv(mul(k,mm));e=mul(A,rt(mm));chi=scale(-1,mul(dot(n2,ns),inv(mul(su,su))))
    z=N[2];co=rt(sub([arb(1)]+[arb(0)]*(len(z)-1),mul(z,z)));uv=mul(sub(mul(N[0],nu[1]),mul(N[1],nu[0])),inv(mul(co,co)))
    G2=mul(su,su);G2=mul(G2,inv(mul(mul(uv,co),mul(uv,co))))
    yp=[sub(deriv(x),scale(r,v)) for x,v in zip(X,nu)];det=scale(r,mul(dot(yp,yp),inv(dot(yp,nu))));det[0]+=r*r
    qx=mul(deriv(q),inv(su));term=sub(mul(sub(one,scale(3,mm)),chi),mul(mul(q2,inv(mm)),qx))
    value=add(scale(-6*gamma**2,det),scale(2*gamma,mul(inv(e),term)))
    # Unit sphere distance t from the normal circle satisfies y=|dy| t+O(t^2).
    B=scale(1/(12*gamma**2),mul(value,inv(mul(A,G2))))
    bp=angular(B,uv);bpp=angular(bp,uv);return value[0],B[0],bp[0],bpp[0]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    fn=next(root.rglob('exact-rational-knot-chiral-rim-with-the-frenet-orbit-normal.npz'));assert hashlib.sha256(fn.read_bytes()).hexdigest()==cfg['input_sha']
    z=np.load(fn);X=BSpline(z['knots'],z['position_controls'],9,extrapolate='periodic');r=ar(z['r']);S=SimpleNamespace(X=X,raw=X,r0=float(z['r']));o=Orbit(ar(z['c']))
    _,t,rec,_=diff_table(S);g=ar(cfg['Kprime']);lo=arb('1e30');hi=-lo;a=[arb(0)]*3;cnt=0;fail=[];bests=[None,None]
    for k,rc in rec.items():
        mid=(t[k]+t[k+1])/2;v=jet(o,rc,mid,r,g)[0]
        for i,f in enumerate((lambda x,y:x<y,lambda x,y:x>y)):
            if bests[i] is None or f(v.mid(),bests[i][1].mid()):bests[i]=(k,v)
        step=(t[k+1]-t[k])/16;stack=[(t[k]+i*step,t[k]+(i+1)*step,0) for i in range(16)]
        while stack:
            s,h,d=stack.pop()
            try:v,b,bp,bpp=jet(o,rc,box(s,h),r,g)
            except ArithmeticError:
                if d>=14:fail.append((k,float(s),float(h)));break
                m=(s+h)/2;stack.extend(((s,m,d+1),(m,h,d+1)));continue
            lo=min(lo,v.lower());hi=max(hi,v.upper());a=[max(x,abs(y).upper()) for x,y in zip(a,(b,bp,bpp))];cnt+=1
    rep=dict(input_sha=cfg['input_sha'],cells=cnt,unresolved=fail,zeta=[float(lo.lower()),float(hi.upper())],
        extremal_midpoints=[dict(k=k,value=[float(v.lower()),float(v.upper())]) for k,v in bests],B_bounds=[float(v.upper()) for v in a],
        physical_target_zeta=0)
    (out/'exact-second-curvature-jet-on-the-constant-orbit-port.json').write_text(json.dumps(rep));print(json.dumps(rep),flush=True)
    if fail:raise ArithmeticError('coefficient jet boxes unresolved')
if __name__=='__main__':main()
