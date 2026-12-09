"""A directed reference path and real initial chord for the two actual macroscopic expansion landmarks."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_check_every_analytic_fifth_cap_cell_for_a_nonflat_point_before_spatially_bending_its_only_open_flat_waist import q,low,weights
ctx.prec=150
def up(x):
    f=float(x.upper())
    while q(f)<x.upper():f=np.nextafter(f,np.inf)
    return f
def prim(c,t):
    u=[arb(1),t]
    for j in range(len(c)):u.append(2*t*u[-1]-u[-2])
    v=c[0]*(t+1)+c[1]*(t*t-1)/2
    for i in range(2,len(c)):
        v+=c[i]*((u[i+1]-(-1)**(i+1))/(2*(i+1))-(u[i-1]-(-1)**(i-1))/(2*(i-1)))
    return v
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('wrong state')
    z=np.load(p);M=z['mass'];H=z['H'];Z=z['Z'];modes=z['horizontal_modes'];n=len(M);em=q(json.loads((p.parent/'certified-frozen-mass.json').read_text())['complete_mass_absolute_error'])
    Y=q(.8961204819277109);angles=[q(1.5392629575429766),q(.012507649256348148)];dth=abs(angles[0]-angles[1])
    end=int(float(Y)*n);h=arb(1)/n;full=arb(0);ell=arb(0)
    for j in range(end+1):
        y0=arb(j)/n;y1=Y if j==end else arb(j+1)/n;dt=y1-y0;c=[q(v) for v in M[j]]
        x=2*dt/h-1;full+=prim(c,x)*h/2
        mmax=abs(c[0])+sum(abs(b) for b in c[1:])+em
        ell+=2*dt*(mmax**2+y1**6/(1-y1**4)).sqrt()
    hh=arb(1)/40+2*(full+arb(0,(em*Y).upper()))
    s=1-Y**4;r=s.sqrt();j=end;W=weights(Y*n-j,h,0)
    def ev(v,k):
        x0,x1=v[j,:,k],v[j+1,:,k];return sum(a*q(b) for a,b in zip(W,(x0[0],x1[0],x0[1],x1[1],x0[2],x1[2])))
    X=[]
    for sg,th in enumerate(angles):
        xx=th.cos();yy=th.sin();vz=ev(Z,0)
        for k,f in enumerate(modes):
            a=ev(H,k);xx+=a*(int(f)*th).cos();yy+=a*(int(f)*th).sin()
        for k in range(1,Z.shape[-1]):vz+=s*ev(Z,k)*(2*k*th).cos()
        X.append([r*xx,r*yy,(-1)**sg*(hh+Y**7*vz)])
    initial=sum((v-w)**2 for v,w in zip(*X)).sqrt()
    D=2*abs(1+sum(q(x) for x in H[0,0]))
    # On both equal caps angular speed is distributed uniformly in meridional arclength. The .05 cylinder is included. r<=1 on the whole route.
    total=2*ell+arb(1)/20;U=(total**2+dth**2).sqrt()
    required=initial+arb(3)*D/5;report=dict(meridian_upper=up(ell),material_route_upper=up(U),actual_initial_pair=[low(initial),up(initial)],actual_initial_diameter_lower=low(D),macroscopic_expansion_requires=low(required),ordinary_fixed_metric_relative_error_necessary=max(0,low((required/U)**2-1)),relative_error_for_terminal_distance_2_82=max(0,low((arb(282)/100/U)**2-1)))
    print('TRUE REFERENCE ROUTE OF BOTH MARKS',json.dumps(report,separators=(',',':')))
    (out/'reference-expansion-route.json').write_text(json.dumps(report,separators=(',',':')))
if __name__=='__main__':main()
