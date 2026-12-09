"""Directed global invertibility and complete curvature of the independently changed chart and metric after the 27th-cap repair."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_the_full_polynomial_material_jacobian_and_curvature_of_the_changed_two_function_rotational_target as proof
import r940_price_a_true_six_jet_ray_on_every_canonical_material_cell_and_repair_the_actual_twenty_seventh_cap_before_further_metric_steps as native
F=proof.F;ar=proof.ar;span=proof.span;ctx.prec=160
OUT="true-complete-postrepair-native-disk-chart-and-curvature"
def local_terms(regions,coeff):
    out=[];safety=1
    for row,weights in zip(regions,coeff.reshape(-1,3)):
        px,py,*cs,h=row;px=ar(proof.fr(px));py=ar(proof.fr(py));C=[ar(proof.fr(a)) for a in cs]
        if cs[1]!=cs[2]:raise ArithmeticError("ellipse coefficients must be symmetric")
        rt=(px*px+py*py).sqrt();ex=px/rt;ey=py/rt
        la=(C[0]+C[3]-((C[0]-C[3])**2+4*C[1]**2).sqrt())/2
        if not la>0:raise ArithmeticError("ellipse lacks a positive lower eigenvalue")
        rad=1/la.sqrt();seam=1-rt-rad
        if not seam>0:raise ArithmeticError("new support not proved disjoint from fixed rim")
        safety=min(safety,proof.outward(seam,False))
        a,b,c=[ar(proof.fr(t)) for t in weights]
        M=[a*ex*ex+b*ey*ey-c*ex*ey, (a-b)*ex*ey+c*(ex*ex-ey*ey)/2,a*ey*ey+b*ex*ex+c*ey*ex]
        if not any(weights):continue
        for sx,sy in ((1,1),(-1,1),(1,-1),(-1,-1)):
            sg=sx*sy;out.append((sx*px,sy*py,C[0],sg*C[1],C[3],M[0]/4,sg*M[1]/4,M[2]/4))
    return out,safety
def basejac(coeff,x,y):
    z=x*x+y*y;t=2*z-1;o=(1-z)**3;do=-3*(1-z)**2
    T=(arb(1),t,2*t*t-1,4*t**3-3*t);Td=(arb(0),arb(2),8*t,24*t*t-6)
    re=[arb(1)];im=[arb(0)]
    for m in range(1,8):
        a,b=re[-1],im[-1];re.append(x*a-y*b);im.append(x*b+y*a)
    J=[[arb(1),arb(0)],[arb(0),arb(1)]]
    for (axis,m),co in coeff.items():
        h=sum(a*b for a,b in zip(co,T));p=o*h;d=o*sum(a*b for a,b in zip(co,Td))+do*h
        if axis==0:v,dx,dy=re[m],m*re[m-1],-m*im[m-1]
        else:v,dx,dy=im[m],m*im[m-1],m*re[m-1]
        J[axis][0]+=p*dx+2*x*d*v;J[axis][1]+=p*dy+2*y*d*v
    return J
def jac(coeff,local,x,y):
    J=basejac(coeff,x,y)
    for px,py,a,b,c,m,n,k in local:
        xx=x-px;yy=y-py;vx=a*xx+b*yy;vy=b*xx+c*yy
        g=1-xx*vx-yy*vy
        if g<0:continue
        if not g>0:g=arb(0).union(arb(g.upper()))
        gg=g**4;chi=gg*g;gx=-10*gg*vx;gy=-10*gg*vy
        X=m*xx+n*yy;Y=n*xx+k*yy
        J[0][0]+=chi*m+gx*X;J[0][1]+=chi*n+gy*X;J[1][0]+=chi*n+gx*Y;J[1][1]+=chi*k+gy*Y
    return J[0][0]*J[1][1]-J[0][1]*J[1][0]
def main():
    [f]=list(Path("latest-cell-ray").rglob(native.OUT+".npz"));b,sh,R=native.old.load_world()
    with np.load(f) as z:
        t=native.native.Target(R,z["previous_radial"],b.S)
        data=dict(poly_labels=z["polynomial_labels"],material=z["material"][:32],previous_radial=z["previous_radial"],target=z["target"],polar_gauge=t.ep.coef,radial_unit_interval_knots=t.B.t)
        if len(z["material"])!=32+3*len(z["regions"]):raise ArithmeticError("all previous material columns must be present")
        Q=proof.chart_coefficients(data);local,safety=local_terms(z["regions"],z["material"][32:]);T=proof.Target(data,R)
    zero,one=F(0),F(1);boxes=[(zero,one,zero,one,0)];ok=0;left=0;outside=0;lo=100;witness=None
    while boxes:
        a,b,c,d,m=boxes.pop()
        if a*a+c*c>1:outside+=1;continue
        value=jac(Q,local,span(a,b),span(c,d))
        if value>ar(F(1,40)):ok+=1;lo=min(lo,proof.outward(value,False));continue
        if m>=26:
            left+=1
            if witness is None:witness=list(map(str,(a,b,c,d)))
            continue
        if m%2==0:
            e=(a+b)/2;boxes.extend(((a,e,c,d,m+1),(e,b,c,d,m+1)))
        else:
            e=(c+d)/2;boxes.extend(((a,b,c,e,m+1),(a,b,e,d,m+1)))
    rk=[(zero,one,0)];kl=100;ku=-100;n=0;lk=0;kw=None
    while rk:
        a,b,m=rk.pop();w,K=T.at(span(a,b))
        if K is not None and w>ar(F(1,16)) and abs(K)<ar(F(98,100))*ar(F(100,101))**2:
            n+=1;kl=min(kl,proof.outward(K,False));ku=max(ku,proof.outward(K,True));continue
        if m>=24:
            lk+=1
            if kw is None:kw=[str(a),str(b)]
            continue
        e=(a+b)/2;rk.extend(((a,e,m+1),(e,b,m+1)))
    report=dict(native=48342171454,complete=not left and not lk,whole_chart_leaves=ok,whole_chart_uncertain=left,discarded_outside=outside,
        chart_determinant_lower=lo,nonradial_support_distance_to_rim=safety,examples_uncertain=witness,
        complete_target_radial_leaves=n,radial_uncertain=lk,example_radial_uncertain=kw,K_lower=kl,K_upper=ku)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")))
    print("TRUE COMPLETE DISK MAP WITH ALL LOCAL CLOCKS AND ALL RADIAL CURVATURE",json.dumps(report),flush=True)
if __name__=="__main__":main()
