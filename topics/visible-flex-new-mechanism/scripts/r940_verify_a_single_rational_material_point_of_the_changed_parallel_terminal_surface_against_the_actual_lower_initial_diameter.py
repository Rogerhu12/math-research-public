"""Independently re-evaluate one isolated focal witness at a rational
material station using exact quintic basis coefficients and Arb. Compare
with the strict lower bound on the true initial diameter."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from flint import arb,ctx
from certify_complete_areas_and_material_motion import values,fr
from true_changed_terminal_and_parallel_motion import qa,cp
def column(C,den,x,y,dx,dy):
    n,m=C.shape[:2];p=x*n;q=y*m
    i=p.numerator//p.denominator;j=q.numerator//q.denominator
    a=values(p-i,n,dx);b=values(q-j,m,dy)
    return np.array([fr(sum(u*v*int(C[(i+h-2)%n,(j+k-2)%m,z]) for h,u in enumerate(a) for k,v in enumerate(b))/den) for z in range(3)],object)
def main():
 ctx.prec=220;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
 a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz');K=a['controls'][-1];den=int(a['denominator']);n,m=K.shape[:2]
 fields=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz');v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz');c=v['reference_controls'][-1]
 row=(p/'precise-scale-terminal-point-failures.txt').read_text().splitlines()
 if len(row)!=1:raise ArithmeticError('single isolated original witness')
 id0,dep,code,path,added,*old=row[0].split(' ');i,j=divmod(int(id0),m);bits=(format(int(code),'0'+str(int(dep))+'b') if int(dep) else '')+path+added
 if set(bits)-{'0','1'}:raise ArithmeticError(row[0])
 coord=[]
 for h,ij,sz in ((0,i,n),(1,j,m)):
    seq=bits[h::2];z=int(seq,2) if seq else 0
    coord.append((ij+F(2*z+1,2**(1+len(seq))))/sz)
 u,w=coord;X,Tx,Ty,Hxx,Hxy,Hyy=[column(K,den,u,w,dx,dy) for dx,dy in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
 T=np.array([Tx,Ty],object);H=np.array([Hxx,Hxy,Hyy],object);T0=T.copy();H0=H.copy();active=0
 for i in np.flatnonzero(c):
    cen,ax,di=[np.array([qa(t) for t in fields[key][i]],object) for key in ('center','axis','direction')];h=qa(fields['width'][i]);coef=qa(c[i]);x=X-cen;e=1-x@x/h**2
    if e<0:continue
    if not e>0:raise ArithmeticError('unresolved bump seam at this point')
    active+=1;z=x@ax;gradz=ax.copy();hc=arb(0)
    if fields['kind'][i]:gradz=ax*(z/h);z=z*z/(2*h);hc=1/h
    grad=e**4*gradz-(8*e**3*z/h**2)*x;T+=np.outer(T0@grad,coef*di)
    for j,(k,l) in enumerate(((0,0),(0,1),(1,1))):
       pe=x@T0[k];pf=x@T0[l];gk=gradz@T0[k];gl=gradz@T0[l]
       b=48*e**2*pe*pf/h**4-8*e**3*(T0[k]@T0[l])/h**2
       hs=z*b-8*e**3*(pe*gl+pf*gk)/h**2+e**4*hc*(ax@T0[k])*(ax@T0[l])+grad@H0[j]
       H[j]+=di*(coef*hs)
 N=cp(*T);D=N@N;N=N/D.sqrt();E,F0,G=T[0]@T[0],T[0]@T[1],T[1]@T[1];b=H@N;tr=(E*b[2]+G*b[0]-2*F0*b[1])/D;K0=(b[0]*b[2]-b[1]**2)/D
 dif=(tr**2-4*K0).sqrt();ks=[(tr-dif)/2,(tr+dif)/2]
 f=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text());A0=arb(f['initial_area'][0]).union(arb(f['initial_area'][1]));z=(p/'terminal-full-physical-gauss-energy-integrals.txt').read_text().split();iv=lambda l,h:qa(float(l)).union(qa(float(h)))
 A=iv(*z[:2]);M=iv(*z[2:4]);s=(A0/A).sqrt();d=qa(v['offset'][-1]);hm=M/(s*A)
 if not all((s-d*k)>0 for k in ks):raise ArithmeticError('parallel orientation')
 principal=[(1-2*d*hm).sqrt()*k/(s-d*k) for k in ks]
 rlo=fr(F('2.63241980616203')/10);rates=[abs(k)*rlo for k in principal];peak=max(z.lower() for z in rates)
 ans=dict(cell=int(id0),rational_material=[str(u),str(w)],binary_subdivision=bits,active_bumps=active,raw_principal=[str(t) for t in ks],parallel_principal=[str(t) for t in principal],true_diameter_lower='2.63241980616203',strict_target_ratio_lower=str(peak),strict_physical_reach_upper=str((rlo/peak).upper()),strict_conflict=bool(peak>1))
 (o/'single-exact-rational-station-terminal-focal-test.json').write_text(json.dumps(ans));print('actual-terminal-rational-point-obstruction',ans,flush=True)
if __name__=='__main__':main()
