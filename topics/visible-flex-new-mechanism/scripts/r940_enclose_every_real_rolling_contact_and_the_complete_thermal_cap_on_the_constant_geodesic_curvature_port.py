"""Rerun every geometric gate on the exact new Frenet-normal curve, without transferring the old position or exposure."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_enclose_every_contact_normal_against_the_entire_actual_chiral_rolling_curve import work,bounds
from r940_certify_the_fixed_eighth_order_thermal_support_of_the_actual_chiral_rolling_centers_on_its_entire_cap import cap,mul,sub,add,dot,cross,inv,rt,unit,deriv,angular

class Orbit:
    def __init__(self,c):self.c=c
    def data(self,rc,I):
        mid,co=rc;z=I-mid;X=[[arb(0)]*7 for i in range(3)]
        for row in reversed(co):
            for p,a in zip(X,row[:3]):
                for j in range(6,0,-1):p[j]=p[j]*z+p[j-1]
                p[0]=p[0]*z+a
        P=[deriv(a) for a in X];D=[deriv(a) for a in P];T=unit(P);U=cross(P,D);B=unit(U);F=cross(B,T)
        speed=rt(dot(P,P));curv=mul(rt(dot(U,U)),inv(mul(speed,mul(speed,speed))))
        b=[self.c*a for a in inv(curv)];one=[arb(1)]+[arb(0)]*(len(b)-1)
        a=[-z for z in rt(sub(one,mul(b,b)))]
        N=[add(mul(a,i),mul(b,j)) for i,j in zip(F,B)];V=cross(N,T)
        return X,T,N,V,P,speed
    def packed(self,rc,I,r):
        X,T,N,V,P,speed=self.data(rc,I);Y=[sub(x,[r*n for n in y]) for x,y in zip(X,N)]
        return [Y,N,[deriv(v) for v in Y],[deriv(v) for v in N]]
    def vector(self,rc,I,r):
        V=self.packed(rc,I,r);m=I.mid();off=I-m
        if off.is_zero():return [[z[0] for z in a] for a in V]
        C=self.packed(rc,m,r)
        return [[p[0]+off*(p[1]+off*z[2]) for p,z in zip(a,b)] for a,b in zip(C,V)]
    def jets(self,rc,I,r,kp):
        try:return self.region(rc,I,r,kp)
        except ArithmeticError:
            center=I.mid();lo=I.lower();hi=I.upper()
            if not hi-lo>arb(2)**-36:raise
            a,aa=self.jets(rc,box(lo,center),r,kp);b,bb=self.jets(rc,box(center,hi),r,kp)
            return np.stack([np.minimum(a[...,0],b[...,0]),np.maximum(a[...,1],b[...,1])],axis=-1),[u.union(v) for u,v in zip(aa,bb)]
    def region(self,rc,I,r,kp):
        X,T,N,V,P,sp=self.data(rc,I)
        if not (I-I.mid()).is_zero():
            mid=I.mid();off=I-mid;xm,tm,nm,vm,pm,sm=self.data(rc,mid)
            def sharpen(z,m):
                v=z[:]
                for j in range(len(v)-2,-1,-1):v[j]=m[j]+(j+1)*off*v[j+1]
                return v
            X=[sharpen(z,m) for z,m in zip(X,xm)];T=[sharpen(z,m) for z,m in zip(T,tm)];N=[sharpen(z,m) for z,m in zip(N,nm)];V=[sharpen(z,m) for z,m in zip(V,vm)];sp=sharpen(sp,sm)
        nu=[deriv(n) for n in N];z=N[2];one=[arb(1)]+[arb(0)]*(len(z)-1)
        co=rt(sub(one,mul(z,z)));invco=inv(co);uv=mul(sub(mul(N[0],nu[1]),mul(N[1],nu[0])),mul(invco,invco))
        k=mul(dot(nu,T),inv(sp));m=mul(dot(nu,V),inv(sp));q=mul(m,inv(k));M=add(one,mul(q,q))
        slope=mul(rt(dot(nu,nu)),inv(mul(uv,co)));C0=mul(rt([8*t/(9*kp) for t in mul(k,mul(M,rt(M)))]),inv(mul(slope,rt(slope))))
        C1=angular(C0,uv);C2=angular(C1,uv);b1=mul(mul(nu[2],invco),inv(uv));b2=angular(b1,uv)
        Y=[sub(x,[r*n for n in y]) for x,y in zip(X,N)];yp=[deriv(z) for z in Y]
        return bounds([[z[0] for z in a] for a in (Y,N,yp,nu)]),[b1[0],b2[0],C0[0],C1[0],C2[0],rt(dot(yp,yp))[0]]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    f=next(root.rglob('exact-rational-knot-chiral-rim-with-the-frenet-orbit-normal.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['input_sha']
    source=np.load(f);t=source['knots'];coeff=source['position_controls'];S=SimpleNamespace(X=BSpline(t,coeff,9,extrapolate='periodic'),raw=BSpline(t,coeff,9,extrapolate='periodic'),r0=float(source['r']))
    assert np.array_equal(t,np.arange(-9,1024+10)/1024) and np.array_equal(coeff[-9:],coeff[:9])
    O=Orbit(ar(source['c']));stored=next(root.rglob('directed-global-exposure-of-the-constant-geodesic-curvature-port.json'));r=json.loads(stored.read_text());assert r['input_sha']==cfg['input_sha'] and r['original_cells']==1024 and r['diagonal_fine_cells']==16384 and r['coarse_far_certified']==1035264
    (out/'directed-global-exposure-of-the-constant-geodesic-curvature-port.json').write_text(json.dumps(r));print(json.dumps(r),flush=True)
    if r.get('remaining',1) or r.get('unresolved_saved',[0]) or r.get('negative_witness') or r.get('local_gate_unresolved') or r['winding_polygon']!=1 or r['azimuth_numerator_lower']<=0:
        return
    true=cap(cfg,S,ar(cfg['Kprime']),ar(cfg['cusp_width']),O.jets,ar(r['centered_outer_ball_radius_upper'])+arb('1e-12'))
    (out/'directed-thermal-world-on-the-exact-constant-orbit-rim.json').write_text(json.dumps(true));print(json.dumps(true),flush=True)
if __name__=='__main__':main()
