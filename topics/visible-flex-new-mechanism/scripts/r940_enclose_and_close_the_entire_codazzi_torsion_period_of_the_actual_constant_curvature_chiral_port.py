"""Compute the periodic mixed-curvature obstruction and isolate a genuine height adjustment on the same marked curve."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_certify_the_fixed_eighth_order_thermal_support_of_the_actual_chiral_rolling_centers_on_its_entire_cap import add,sub,mul,inv,rt,dot,cross,deriv

def bounds(z):return [np.nextafter(float(z.lower()),-np.inf),np.nextafter(float(z.upper()),np.inf)]
def coeff(rec,t):
    mid,C=rec;v=t-mid
    a=[[arb(0)]*12 for _ in range(4)]
    for cs in reversed(C):
        for k,b in enumerate(a):
            for l in range(11,0,-1):b[l]=b[l]*v+b[l-1]
            b[0]=b[0]*v+cs[k]
    return [deriv(z) for z in a]
def invariants(a,lam):
    x,y,z,b=a;v=[x,y,add(z,[lam*q for q in b])];acc=list(map(deriv,v));xy=add(mul(x,x),mul(y,y))
    omega=sub(mul(x,acc[1]),mul(y,acc[0]));speed=rt(dot(v,v));recip=inv(speed)
    gain=mul(mul(b,omega),mul(recip,mul(recip,recip)))
    flux=mul(mul(v[2],recip),mul(omega,inv(xy)))
    AX=cross(v,acc);jerk=list(map(deriv,acc));det=dot(AX,jerk);g2=dot(AX,AX)
    torsion=mul(mul(det,speed),inv(g2))
    return flux,gain,torsion,omega[0],(rt(g2)[0]/speed[0]**3)
def integral(rec,kn,lam,mult,with_torsion=True):
    ans=[arb(0) for _ in range(3)];width=arb(1)/(1024*mult);h=width/2;minimum=arb(1000);turn=arb(1000)
    for k,row in rec.items():
        for j in range(mult):
            left=kn[k]+j*width;t=left+h
            mid=invariants(coeff(row,t),lam);whole=invariants(coeff(row,box(left,left+width)),lam)
            minimum=min(minimum,whole[4].lower());turn=min(turn,whole[3].lower())
            for ix in range(3 if with_torsion else 2):
                q=mid[ix];Q=whole[ix];degree=min(8,len(Q)-1)
                exact=sum(q[l]*h**l/(l+1) for l in range(0,degree,2))
                rem=abs(Q[degree]).upper()*h**degree/(degree+1)
                ans[ix]+=width*(exact+arb(0,rem.upper()))
    return ans,minimum,turn
def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    path=next(root.rglob('exact-rational-knot-chiral-rim-with-the-frenet-orbit-normal.npz'));assert hashlib.sha256(path.read_bytes()).hexdigest()==cfg['input']
    g=np.load(path);x=BSpline(g['knots'],g['position_controls'],9,extrapolate='periodic')
    tp=np.arange(32768)/32768;t0=np.arange(1024)/1024;V=x(tp,1);A=x(tp,2);v=np.linalg.norm(V,axis=1);omega=V[:,0]*A[:,1]-V[:,1]*A[:,0];cand=[]
    for k in range(1,7):
        for label,f in [('sin',np.sin),('cos',np.cos)]:
            raw=f(2*np.pi*k*t0);d=np.vstack((raw[:,None],raw[:9,None]));b=BSpline(x.t,d,9,extrapolate='periodic')
            cand.append((abs(np.mean(b(tp,1)[:,0]*omega/v**3)),k,label,b))
    _,k,label,b=max(cand,key=lambda z:z[0]);_,kn,rec,_=diff_table(SimpleNamespace(X=x,raw=b))
    a,klo,turn=integral(rec,kn,arb(0),cfg['sub']);flux,gain,torsion=a
    assert abs(flux-torsion)<arb('.01') and klo>abs(ar(g['c']))
    answer=dict(input=cfg['input'],mode=k,function=label,coordinate_flux=bounds(flux),geodesic_torsion_total=bounds(-torsion),height_derivative=bounds(gain),curvature_lower=bounds(klo)[0],horizontal_turn_lower=bounds(turn)[0])
    print(json.dumps(answer),flush=True)
    (out/'unadjusted-codazzi-period.json').write_text(json.dumps(answer))
    if not (gain>0 or gain<0):return
    length=float(2*abs(flux/gain).upper())+2**-42;I=box(-ar(length),ar(length));a,kmin,_=integral(rec,kn,I,cfg['sub'],False);der=a[1]
    assert (der>0 or der<0) and kmin>abs(ar(g['c']))
    candidate=-flux/der
    assert candidate> -ar(length) and candidate<ar(length)
    answer.update(all_parameter_derivative=bounds(der),all_parameter_curvature_lower=bounds(kmin)[0],height_parameter_unique_root=bounds(candidate),search_box=[-length,length])
    p=out/'constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz'
    np.savez_compressed(p,knots=x.t,position_controls=x.c,height_direction_controls=b.c,root_interval=bounds(candidate),c=g['c'],r=g['r'],parent=cfg['input'])
    answer['sha']=hashlib.sha256(p.read_bytes()).hexdigest();print(json.dumps(answer),flush=True);(out/'codazzi-period.json').write_text(json.dumps(answer))
if __name__=='__main__':main()
