"""Read the physical M2 polar height and momentum from the actual whole Cartesian q120 disk."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
from mpmath import iv
from regular_flat_poles import I
from regular_cap_darboux import R,W,digest,write
from regular_tensor_cap import polynomials
from regular_tensor_certificate import hi,lo

def bounds(t):
    return [lo(t),hi(t)]

def values(row,x):
    h=hp=Q(0)
    for v in reversed(row):
        hp=hp*x+h
        h=h*x+v
    return -h,-hp

def rim(poly,r):
    radius=Q(R);w0=Q(W);x=r/radius
    w=w0*x*(15-10*x*x+3*x**4)/8
    E=1+w*w;u=w*w
    rows={}
    for (axis,m),row in poly.items():
        if axis!=2 or not row:continue
        H,Hx=values(row,x)
        if not m:H+=row[0]
        Hn=H/(r*w);B=Hx/(radius*w);P=-m*Hn;V=m*P
        rows[m]=(Hn,B,P,V,B+E*V)
    B0=rows[0][1]
    Ainf=B0-sum(abs(q[4]) for m,q in rows.items() if m)
    Bmax=abs(B0)+sum(abs(q[1]) for m,q in rows.items() if m)
    Pmax=sum(abs(q[2]) for m,q in rows.items())
    Vmax=sum(abs(q[3]) for m,q in rows.items())
    Smax=Pmax**2+Bmax**2/E
    Dmin=1-u*Smax;cmin=1-u*Pmax**2
    # The scaled total-turn equation against the true target metric. Integrate
    # its constant and first powers of u=w^2 by exact Fourier orthogonality.
    vbar=sum(q[1]*q[3]/2 for m,q in rows.items() if m)
    sbar=B0**2/E+sum((q[2]**2+q[1]**2/E)/2 for m,q in rows.items() if m)
    rootE=iv.sqrt(I(E));e=1/rootE;rootD=iv.sqrt(I(Dmin))
    center=-e/(1+rootE)+e*I(vbar+sbar/2)
    error=e*I(u)*(3*I(Smax**2)/(8*rootD**5)+I(Bmax*Vmax)*(
        I(Pmax**2/cmin)/rootD+I(Smax)/(rootD*(1+rootD))))
    residual=center+iv.mpf([-1,1])*error
    # R139: d[(<turn>-1)/w^2]/d B0 = <A/D^(3/2)> / E^(3/2).
    # Bracket on both sides inside |delta B0|<=1e-6. D<=1.
    room=Q(1,10**6)
    slope=I(Ainf-room)/rootE**3
    domain=1-u*(Pmax**2+(Bmax+room)**2/E)
    shift=abs(residual)/slope
    assert lo(I(domain))>.99 and lo(slope)>.8 and hi(shift)<float(room)
    U,B,P,V,A=rows[2]
    # Other frequencies are accounted for in all-domain, turn and derivative quantities.
    output={str(m):dict(physical_U=bounds(I(q[0])),physical_B=bounds(I(q[1])),
        L=bounds(I(q[1]-m*m*q[0])/iv.sqrt(2))) for m,q in rows.items() if m}
    return dict(r=str(r),w=bounds(I(w)),modes=len(output),U2=bounds(I(U)),L2=output['2']['L'],
        exact_Cartesian_nonconstant_modes=output,mean_L=bounds(I(B0-1)),
        all_polar_height_modes_above_2_l1=hi(I(sum(abs(q[0]) for m,q in rows.items() if m>2))),
        native_A_before_correcting_mean=lo(I(Ainf)),native_D_before_correcting_mean=lo(I(Dmin)),
        native_horizontal_squared_tangent=lo(I(cmin)),
        nonlinear_turn_defect_divided_by_w_squared=bounds(residual),
        bound_change_of_normalized_mean_for_exact_same_nonzero_H_Hr=hi(shift),
        native_A_after_correcting_mean=lo(I(Ainf)-shift),
        native_D_after_correcting_mean=lo(I(domain)),angular_integration="Exact first-order Fourier moments in w^2, validated analytic all-order remainder; both mean-root signs bracketed.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("tensor","field","basis","out"):p.add_argument("--"+k,type=Path,required=True)
    args=p.parse_args();iv.dps=72
    poly,definition=polynomials(args.tensor,args.field,args.basis)
    assert definition["exact_common_cartesian_twojet"]
    Rs=Q(R);k=15*Q(W)/(8*Rs);z2=poly[2,2][2]/Rs**2;z0=poly[2,0][2]/Rs**2
    U=-z2/k;B0=-2*z0/k
    ret=dict(tensor_sha=digest(args.tensor),field_sha=digest(args.field),basis_sha=digest(args.basis),
        physical_sign="f is minus upper Cartesian Z (constant irrelevant)",cutoff_outer_radius="1/100000",
        actual_positive_unflattened_cap=[rim(poly,Q(1,10**j)) for j in (5,7,9)],
        exact_limit_at_regular_pole=dict(U2=bounds(I(U)),L2=bounds(-iv.sqrt(2)*I(U)),mean_L=bounds(I(B0-1)),
            minA=bounds(I(B0-2*abs(U))),D=1,limiting_turn_defect=bounds(I((B0*B0-1-4*U*U)/2))),
        scope="Only the radius 1e-5 is the common proposed flat-patch exterior input. Smaller rings and the limit describe the original R141 positive regular disk. At most a pointwise exact scalar mean corrector for its height/slope. No finite-width shooting, inner flat compatibility, full canonical solve, or fixed-g refinement follows.")
    write(args.out,ret)
    for q in ret["actual_positive_unflattened_cap"]:
        print(json.dumps({k:v for k,v in q.items() if k!="exact_Cartesian_nonconstant_modes"}),flush=True)
    print(json.dumps(ret["exact_limit_at_regular_pole"]),flush=True)

if __name__=="__main__":main()
