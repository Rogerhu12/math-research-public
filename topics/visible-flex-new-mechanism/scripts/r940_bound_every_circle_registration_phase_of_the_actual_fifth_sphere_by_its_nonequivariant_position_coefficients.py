"""An all-material all-phase O(3) upper bound on the fifth closed sphere, independent of its actual comparison metric."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=128
def q(x):
    a,b=float(x).as_integer_ratio();return arb(a)/b
def upper(x):
    v=float(x.upper())
    while q(v)<x.upper():v=np.nextafter(v,np.inf)
    return v
def lower(x):
    v=float(x.lower())
    while q(v)>x.lower():v=np.nextafter(v,-np.inf)
    return v
def cap_bounds(a,h):
    u=[arb(0) for _ in range(6)]
    for k in range(a.shape[-1]):
        v,d,t=[q(x) for x in a[0,:,k]];w,e,f=[q(x) for x in a[1,:,k]]
        beta=[v,v+h*d/5,v+2*h*d/5+h*h*t/20,w-2*h*e/5+h*h*f/20,w-h*e/5,w]
        for j in range(6):u[j]+=abs(beta[j])
    return max(t.upper() for t in u)
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);p,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('world coefficient mismatch')
    z=np.load(p);H=z['H'];Z=z['Z'];m=z['horizontal_modes'];n=len(H)-1;h=arb(1)/n
    # The two genuine opposite waist sites theta=0,pi have horizontal separation 2|1+sum Hk|.
    if np.any((m%2)!=1):raise ValueError('antipodal odd horizontal spectrum needed')
    D=2*abs(1+sum(q(v) for v in H[0,0]));A=H[:,:,(m!=1)];B=Z[:,:,1:]
    rows=[]
    for j in range(n):
        lo=arb(j)/n;hi=arb(j+1)/n;s=1-lo**4
        x=s.sqrt()*cap_bounds(A[j:j+2],h);y=hi**7*s*cap_bounds(B[j:j+2],h)
        rows.append(upper(2*(x*x+y*y).sqrt()))
    # The vertical cylinder shares the upper boundary's horizontal coefficients and its vertical coordinate is invariant.
    v=max(rows);gap=arb(3)*D/10-q(v)
    data=dict(world='6294025b',certified_cells=n,all_material_circle_phases_upper=v,initial_diameter_lower=lower(D),all_phase_ratio_upper=upper(q(v)/D),additional_uniform_displacement_required_lower=lower(gap),max_cell=int(np.argmax(rows)))
    (out/'whole-circle-phase-upper.json').write_text(json.dumps(dict(summary=data,cell_bounds=rows),separators=(',',':')))
    print('ENTIRE MATERIAL PHASE UPPER',json.dumps(data,separators=(',',':')),flush=True)
if __name__=='__main__':main()
