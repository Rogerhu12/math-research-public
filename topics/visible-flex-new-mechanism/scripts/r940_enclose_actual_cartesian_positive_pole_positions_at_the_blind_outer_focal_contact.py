"""Interval position tests on the actual outer-pole material that failed the blind geometry guard."""
import itertools
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb,acb
from side_chord_intervals import O,Z,exact,positive,smooth,pint,sign,decimal_endpoint,box,radius,choose_feet
from all_soft_release import FREQ,MODES
from complete_frozen_world import CompoundedCarrier,read
from arclength_eighteenth import ArcAtlas
from curved_material_quadratic import ReciprocalDerivatives
from open_orbit_green import OrbitFields
from joined_material import member

H,R,A,C,M,D,E=map(exact,(1.081,.940,.12,.12*.12/3,.32,.003,.00012))
def horizontal(x,z):
    sq=x*x+z*z
    g=2*R*A/(1+A*A*sq);c=-2*A*A*g/(1+A*A*sq)
    return ([x*(1+g-C*(x*x-3*z*z)),z*(1-g+C*(3*x*x-z*z))],
            [[1+g+c*x*x-3*C*(x*x-z*z),c*x*z+6*C*x*z],
             [-c*x*z+6*C*x*z,1-g-c*z*z+3*C*(x*x-z*z)]])

def original_top(x,z,L):
    uv,J=horizontal(x,z);ht=H+L+exact(.03);rad=(x*x+z*z).sqrt()
    if not rad>exact(.0951):raise ValueError('these witnesses use the exact constant-k interval')
    # Outside the convex planar rim along the flattened material ray there would be no true cap point.
    # All atoms contain the disk of radius .34 and each row of the convex mixture sums to one.
    # At t=1 all signed controls vanish, and only the outer plateau growth survives.
    def expansion(t):
        b=exact(.04);B=exact(.530)
        if not t>b:raise ValueError('top expansion segment')
        v=t-b;return B*(b*b/7+b*v/2+v*v/2)
    lower_rim=exact(.339)*(expansion(L)+(L-exact(.04))**4/50)
    radial_extent=rad*(1+2*R*A)+C*rad**3
    if not radial_extent<lower_rim:raise ArithmeticError(('uncertified polar material segment',radial_extent,lower_rim))
    urb=(uv[0]**2+uv[1]**2).sqrt()
    if urb>exact(.351):return [uv[0],ht+R,uv[1]]
    if not urb<exact(.351):raise ValueError('unresolved outer cutoff')
    k=exact(.08)+exact(.015)/2
    nx=x/rad;nz=z/rad;kx=k*nx;kz=k*nz
    q,Q=horizontal(kx,kz);v=[uv[i]-q[i] for i in range(2)]
    dk=[[k*(1-nx*nx)/rad,-k*nx*nz/rad],[-k*nx*nz/rad,k*(1-nz*nz)/rad]]
    dv=[[J[i][j]-Q[i][0]*dk[0][j]-Q[i][1]*dk[1][j] for j in range(2)] for i in range(2)]
    b=-D+A*(kx*kx-kz*kz)+2*R*A*A*k*k/(1+A*A*k*k)
    b+=2*A*(kx*v[0]-kz*v[1])/(1-A*A*k*k)+M*(v[0]**2+v[1]**2)/2
    d=[]
    for j in range(2):
        a=2*A*(kx*dk[0][j]-kz*dk[1][j])
        a+=2*A*(dk[0][j]*v[0]+kx*dv[0][j]-dk[1][j]*v[1]-kz*dv[1][j])/(1-A*A*k*k)
        d.append(a+M*(v[0]*dv[0][j]+v[1]*dv[1][j]))
    arg=(b+E)/(2*E);h=b-2*E*pint(arg);d=[(1-smooth(arg))*a for a in d]
    det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
    g=[(d[0]*J[1][1]-J[1][0]*d[1])/det,(J[0][0]*d[1]-d[0]*J[0][1])/det]
    w=1/(1+g[0]**2+g[1]**2).sqrt()
    return [uv[0]-R*w*g[0],ht+h+R*w,uv[1]-R*w*g[1]]

def world_gate(X,L,orbit):
    x,y,z=X
    wall=smooth((abs(y)-H)/exact(.6))
    r=(x*x+z*z).sqrt()
    if r>exact(.80):return wall
    if not r<exact(.80):raise ArithmeticError('mask branch')
    w=acb(x,z);a=w
    for _ in range(12):a=w+C*a.conjugate()**3
    h=abs(y)-(H+L+exact(.03)+R-exact(.003))-A*(a.real**2-a.imag**2)
    gain=1-(-(h/exact(.7))**2).exp()
    left,width=(.07,.63) if orbit else (.08,.62)
    p=smooth((abs(a)-exact(left))/exact(width))
    return wall*(p+(1-p)*gain)

class Pole:
    def __init__(self,base,maps):
        self.L=exact(base['L']);self.params=list(map(exact,base['patch_params']))
        self.amount=exact(base['patch_amplitude'])
        if np.min(base['mixture'])<0 or np.max(abs(base['mixture'].sum(axis=1)-1))>2e-12:
            raise ArithmeticError('convex mixture registration')
        # Truly enclosed lower bound also accounts for all archived binary rounding of the row sums.
        rows=[sum(map(exact,row),Z) for row in base['mixture']]
        if min(float(a.lower()) for a in rows)<.999999:raise ArithmeticError('mixture weights')
        poly=base['polynomial_supports']
        if np.min(poly)<.34:raise ArithmeticError('polynomial support lower bound')
        self.f=[[(axis,i,j,k,exact(c)) for (axis,i,j,k),c in zip(MODES,base[f'fourier_{l:02d}']) if c] for l in range(7)]
        self.o=[]
        for bank,coef in maps:
            one=[]
            for r,ax,c,orb in zip(bank.radii,bank.components,coef,bank.orbits):
                if c:one.extend(([exact(u) for u in cp],exact(r),int(ax),exact(c)*exact(sg)) for cp,sg in orb)
            self.o.append(one)
    def __call__(self,x,z):
        X=original_top(exact(x),exact(z),self.L)
        rr,angle,width=self.params;ch=sign(X[1])*smooth(abs(X[1])-exact(2.1))
        patch=Z
        for sx,sz in itertools.product((-1,1),repeat=2):
            d=(X[0]-sx*rr*angle.cos())**2+(X[2]-sz*rr*angle.sin())**2
            patch+=positive(1-d/width**2)**4
        X[1]+=self.amount*ch*patch
        for f in self.f:
            gate=world_gate(X,self.L,False);cs=[];sn=[]
            for y in X:
                cs.append([(exact(FREQ)*j*y).cos() for j in range(8)])
                sn.append([(exact(FREQ)*j*y).sin() for j in range(8)])
            dv=[Z,Z,Z]
            for axis,i,j,k,c in f:
                dv[axis]+=c*(sn if axis==0 else cs)[0][i]*(sn if axis==1 else cs)[1][j]*(sn if axis==2 else cs)[2][k]
            X=[p+gate*q for p,q in zip(X,dv)]
        for cells in self.o:
            g=world_gate(X,self.L,True);dv=[Z,Z,Z]
            for center,rr,axis,c in cells:
                v=positive(1-sum(((p-q)**2 for p,q in zip(X,center)),Z)/rr**2)
                dv[axis]+=c*v**6
            X=[p+g*q for p,q in zip(X,dv)]
        return X

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f:base={k:f[k] for k in f.files}
    old=CompoundedCarrier(base,base);old.base.waist.inverse_k=ReciprocalDerivatives(old.base.waist)
    for j in range(1,5):
        v=read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')
        old.orbits.append((OrbitFields(v['centers'],v['radii'],v['components']),v['c']))
    pole=Pole(base,old.orbits)
    rec=json.loads(member(root/str(cfg['extrema_archive']),'single-material-curved-hierarchical-Green-flux-verification.json').read_text())
    bound,hit=rec['blind_geometry']['d_max_focal']
    if hit['block']!='outer_top':raise ArithmeticError('wrong physical region')
    a=ArcAtlas(old,cfg['speed_coefficients'],None)
    x=np.array([hit['u_or_index']]);t=hit['second_parameter'];rho,phi,ds,dp=a.rim(x)
    rr=(1-t)*rho+t*a.rstar
    foot=np.stack([rr*np.cos(phi),rr*np.sin(phi)],axis=1)[0]
    W=old.move(old.base.polar_patch(foot[:1],foot[1:]))[0]
    if np.max(abs(W[0]-hit['world']))>1.5e-10:raise ArithmeticError(('registration',foot,W[0],hit))
    X=pole(*foot);err=max(abs(float(z)-q) for z,q in zip(X,W[0]))
    if err>3e-9:raise ArithmeticError(('polar world comparison',foot,W[0],box(X),err))
    report=dict(binary64_material_foot=foot.tolist(),enclosed_world_times_1e15=box(X),separate_float_comparison=err,tests=[])
    path=out/'directed-outer-polar-position-only-radius-window.json'
    path.write_text(json.dumps(report,indent=2))
    print('INTERVAL_OUTER_POLE_POSITION',foot,W[0],box(X),err,flush=True)
    for h in (.001,.0005,.00025,.0001,.00005,.00002):
        uv=choose_feet(foot,W,h)
        pp=[pole(*row) for row in uv]
        r=radius(X,pp)
        report['tests'].append(dict(free_geodesic_step=h,exact_binary64_material=uv.tolist(),world_times_1e15=list(map(box,pp)),
                                    r_upper_times_1e12=r))
        path.write_text(json.dumps(report,indent=2));print('DIRECTED_OUTER_POLAR_FIVE_POINT_BOUND',h,r,flush=True)
    d=exact(float(rec['blind_geometry']['existing_d']))
    best=min(row['r_upper_times_1e12'] for row in report['tests'])
    report.update(r_upper_times_1e12=best,old_selected_d_times_1e12_lower=decimal_endpoint(d,False),
                  old_selected_epigraph_excluded=bool(arb(10*best)/10**12<d))
    path.write_text(json.dumps(report,indent=2));print('OUTER_CAP_CERTIFICATE_RESULT',report['old_selected_epigraph_excluded'],best,flush=True)
if __name__=='__main__':main()
