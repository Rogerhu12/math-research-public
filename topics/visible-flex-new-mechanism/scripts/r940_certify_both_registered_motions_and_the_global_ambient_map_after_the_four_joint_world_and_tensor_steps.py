"""Use the actual dyadic world controls to propagate the endpoint proof and
certify an ambient diffeomorphism for all times. Evaluate the changed
comparison tensor on one actual disk independently of the previous target."""
from pathlib import Path
import numpy as np
from fractions import Fraction
from flint import arb,ctx
from directed_intrinsic_disk_area_obstruction import Metric,a,Bezier
from canonical_joint_normal import report

def main():
    ctx.prec=160;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    f=np.load(p/'bounded_ambient_world_and_the_complete_common_tensor_after_registered_material_elimination.npz')
    C=np.array([[a(q) for q in row] for row in f['world']],object);V=[];D=[]
    for kind,n,axis,h in zip(f['kind'],f['direction'],f['quadratic_axis'],f['width']):
        h=a(h);norm=sum(a(x)**2 for x in n).sqrt();u=sum(a(x)**2 for x in axis).sqrt()
        if kind==0:V.append(norm);D.append(norm)
        elif kind==1:V.append(norm);D.append(arb(2)*norm/h)
        else:
            if kind!=2:raise ArithmeticError('unknown ambient world kernel')
            V.append(norm*u*u*h*h/2)
            # On |z|<=h, |u dot z|<=|u|h. The cutoff K=(1-|z|^2/h^2)^4
            # has |dK|<2/h, so |d((u dot z)^2 K/2)|<=2|u|^2 h.
            D.append(2*norm*u*u*h)
    upper=max(sum(abs(c)*b for c,b in zip(row,D)).upper() for row in C)
    disp=sum(abs(c)*b for c,b in zip(C[-1],V)).upper()
    if not(all(v.is_zero() for v in C[0]) and upper<1):raise ArithmeticError('initial identity or global map')
    old=arb(2634433801231)/10**12;cap=arb(2632816509409)/10**12
    signs=[(arb(q)/10**11*old-disp)/cap for q in (30309097986,46576701503)]
    chord=arb(277679354361644)/10**14-2*disp
    # The center-point matrix inequality is independent of the ambient map.
    m=Metric(p);P=f['common'].reshape(*f['target_shape'],3);m.P=P;m.M=Bezier(P,3)
    v=m.patch_bound((Fraction(224,251),Fraction(115,251)),Fraction(1,128),4)
    m0,k,n=v;r=arb(263131654)/10**9;s=m0.sqrt()/128*999/1000
    geo=1/r**2
    def excludes(e):return (1-e)*(k.sqrt()*s/2).sinh()**2/k>((geo*(1+e)).sqrt()*s/2).sinh()**2/geo
    low=0;high=300000
    if m0>0 and k>geo:
        while high-low>1:
            j=(low+high)//2
            if excludes(arb(j)/10**9):low=j
            else:high=j
    res=dict(all_time_ambient_lipschitz_upper=str(upper),terminal_global_displacement_upper=str(disp),initial_step_is_identity=True,
      strict_both_material_lower=[str(z.lower()) for z in signs],strict_unmarked_absolute_lower=str(((chord-cap)/2).lower()),
      true_diameter_cap=str(cap),actual_target_square_cells=n,metric_component_floor=str(m0),minus_K_floor=str(k),fixed_target_error_lower_ppb=low)
    report(out,'directed_four_world_updates_motion_and_the_changed_registered_tensor_disk.json',res)
    print('entire four-step ambient map, endpoint material projection, exact target disk',res,flush=True)
if __name__=='__main__':main()
