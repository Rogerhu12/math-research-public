"""Enclose all Cartesian two-jets on an actual finite cap/shoulder seam after one rigid placement."""
import argparse
from fractions import Fraction as F
from functools import cache
import hashlib
import json
import math
from pathlib import Path
import sys

import mpmath as mp
import numpy as np

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
sys.path.extend([str(SCRIPTS),str(SCRIPTS/'resume_a1252693/geometry')])
from affine_macro_cartan import field_data
import tensor_interval_geometry as iv


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()


def number(x):
    f=float(x)
    if F(f)==x:return iv.exact(f)
    return iv.dn(f),iv.up(f)


def vmax(x):return float(np.max(np.maximum(abs(x[0]),abs(x[1]))))
def abs_lower(x):return np.maximum(0.,np.maximum(x[0],-x[1]))
def mag(v):
    s=iv.square(v[0])
    for a in v[1:]:s=iv.add(s,iv.square(a))
    return iv.sqrt((np.maximum(0.,s[0]),s[1]))


def table(boxes):
    mp.iv.dps=60
    n=4*boxes
    v=np.empty((2,2,n))
    for j in range(n):
        x=mp.iv.pi*j/(2*boxes)
        for a,f in enumerate((mp.iv.cos,mp.iv.sin)):
            q=f(x);v[a,:,j]=iv.dn(float(q.a)),iv.up(float(q.b))
    j=np.arange(boxes)
    @cache
    def values(k,kind):
        L=np.minimum(k*j,k*(j+1));U=np.maximum(k*j,k*(j+1))
        p=v[kind,:,L%n].T;q=v[kind,:,U%n].T
        high=0 if kind==0 else boxes
        low=2*boxes if kind==0 else 3*boxes
        contains=lambda t: (L+(t-L)%n)<=U
        return np.where(contains(low),-1.,np.minimum(p[0],q[0])),np.where(contains(high),1.,np.maximum(p[1],q[1]))
    return values


def trigsum(co,sin,freq,values):
    out=iv.exact(0.)
    for k,c,s in zip(freq,co,sin,strict=True):
        for kind,coef in enumerate((c,s)):
            if np.any(coef[0]) or np.any(coef[1]):out=iv.add(out,iv.mul(coef,values(int(k),kind)))
    return out


def cosine(co,k,order,values):
    z=[iv.exact(0.)]*len(co)
    v=[iv.scale(c,(-1)**((order+1)//2)*int(f)**order) for c,f in zip(co,k,strict=True)]
    return trigsum(z,v,k,values) if order%2 else trigsum(v,z,k,values)


def polar_shoulder(jets,odd,radial,order,factor,values):
    # Algebraically factor e^{i theta} before boxing. The rotating circular background becomes constant.
    real=iv.exact(0.);imag=iv.exact(0.);size=len(odd)
    for j,k in enumerate(odd):
        x,y=F(jets[radial,j]),F(jets[radial,j+size]);k=int(k)
        for h,c in ((k,(x+y)/2),(-k,(x-y)/2)):
            if not c:continue
            w=iv.mul(number(c*h**order),factor)
            co,si=values(h-1,0),values(h-1,1)
            for _ in range(order):co,si=iv.neg(si),co
            real=iv.add(real,iv.mul(w,co));imag=iv.add(imag,iv.mul(w,si))
    return real,imag


def frame_errors(cartan,cur,restart,r):
    # The inhomogeneous initial terms come from the actual common first span (R176),
    # in the same units as the R161 estimates V/r², chi/r and their angle derivatives.
    ini=restart['actual_initial_normalized'];r1=F(restart['outer_restart_radius'])
    D=F(cartan['lower_D']);W=F(cartan['max_abs_background_slope']);A=1+W**2/2
    chi=F(cur['chi_over_r'])+F(ini['chi_over_r']);chit=F(cur['dtheta_chi_over_r'])+F(ini['chi_theta_over_r'])
    H=max(map(F,cur['micro_and_regular_hessian']));wp=max(map(F,cur['max_abs_wprime']))
    fr=W+r*F(cur['fr_correction_over_r']);q=r*F(cur['ftheta_over_r2']);b=fr*q/D
    ar=(W*wp+fr*H)/D;br=(H*q+fr*H+b*ar)/D;cr=(q*H+b*br)/D
    omr=q*A*(H+W*wp*fr)/D**3;omt=(1+r*cr+r*b*omr)/D
    aet=fr*(q+r*H)/D+A*(omt+r*chi)
    V=r*(F(cartan['eta_upper'])+r1*(F(ini['V_over_r2'])+A*F(ini['chi_over_r'])))
    Vt=r*r*(F(ini['V_theta_over_r2'])+(aet*chi+A*chit)/2)
    return [float(iv.up(float(v))) for v in (r*chi,V,Vt)]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','cap','shoulder','tensor','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--boxes',type=int,default=1024)
    a=p.parse_args();assert a.boxes>=32
    cap=read(a.cap/'cap.json');files={'cartan':'cartan.json','curvature':'curvature.json','registered':'registered-cap.json','splice':'repaired-first-span.json','deep':'continuous.json'}
    assert all(sha(a.cap/name)==cap[key] for key,name in files.items())
    cart,cur,reg=[read(a.cap/files[k]) for k in ('cartan','curvature','registered')]
    assert cap['field']==sha(a.field) and cap['geometry']==sha(a.geometry)
    field,_,_,r,jets,means,hsha=field_data(a.field,a.geometry)
    assert field['geometry'].item()==cap['metric'] and hsha==cart['physical_radius_height_jets_sha256']==cur['physical_radius_height_jets_sha256']
    meta=read(a.shoulder/'summary.json');bind=read(a.tensor.with_name('tensor-binding.json'))
    assert meta['solver_success'] and meta['fixed'] and meta['annular_metric']==cap['metric']==bind['source_metric']
    assert meta['quintic_sha256']==bind['source_physical_sha256']==sha(a.shoulder/'physical.npz')
    assert meta['raw_sha256']==bind['source_raw_sha256']==sha(a.shoulder/'state.npz') and bind['tensor_sha256']==sha(a.tensor)
    assert np.array_equal(field['Hphysical'],meta['imposed_height'])
    with np.load(a.tensor) as ds:
        sj=ds['jets'][:,:,-1];odd=ds['odd'];even=ds['even'];radius=ds['radius_jets'][:,0,-1]
        assert ds['knots'][-1]==ds['physical_end'] and ds['knots'][-1]>ds['lift_width']
    R=F(float(field['R']));W=F(float(field['W']));M=len(even);iz=2*len(odd)
    assert np.array_equal(even,2*np.arange(1,M+1)) and np.all(odd%2==1) and R==F(r[-1])
    assert abs(float(radius[0])-float(R))<1e-14 and radius[1]<0 and abs(radius[2])<1e-14
    # The exact material reparametrization on the joined profile has s_r=-sqrt(E), s_rr=0 at the rim.
    E=number(1+W*W);sr=iv.neg(iv.sqrt(E));fac=(iv.exact(1.),sr,E);values=table(a.boxes)
    H=[list(map(F,x[-1])) for x in jets];mean=(F(0),W+F(means[0][-1]),F(means[1][-1]));k=[0,*even]
    def height(rad,theta):return cosine([number(x) for x in [mean[rad],*H[rad]]],k,theta,values)
    def signed_vertical_gap(rad,theta):
        # Cap is placed with height -f. A single vertical translation aligns mean heights at the rim.
        raw=[sj[rad,iz],*sj[rad,iz+1:]]
        coeff=[iv.neg(iv.add(number(x),iv.mul(fac[rad],number(F(y))))) for x,y in zip([mean[rad],*H[rad]],raw,strict=True)]
        if rad==0:coeff[0]=iv.exact(0.)
        return cosine(coeff,k,theta,values)
    first,angle,second,mixed,tt=[height(i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    A=iv.sqrt(iv.sub(E,iv.square(first))); b=iv.div(iv.neg(iv.mul(first,angle)),A)
    c=iv.sqrt(iv.sub(iv.sub(number(R**2),iv.square(angle)),iv.square(b)))
    Ar=iv.div(iv.neg(iv.mul(first,second)),A);At=iv.div(iv.neg(iv.mul(first,mixed)),A)
    def bd(pd,td,ad):return iv.div(iv.neg(iv.add(iv.add(iv.mul(pd,angle),iv.mul(first,td)),iv.mul(b,ad))),A)
    br=bd(second,mixed,Ar);bt=bd(mixed,tt,At)
    cr=iv.div(iv.sub(iv.sub(number(R),iv.mul(angle,mixed)),iv.mul(b,br)),c)
    ct=iv.div(iv.neg(iv.add(iv.mul(angle,tt),iv.mul(b,bt))),c)
    wr=iv.div(iv.sub(br,At),c);wt=iv.div(iv.add(cr,iv.mul(b,wr)),A)
    chi,V,Vt=frame_errors(cart,cur,reg,R)
    pert=lambda bound:(-bound,bound)
    actual_wt=iv.add(wt,pert(chi))
    formal={'r':(A,iv.exact(0.)), 'theta':(b,c), 'rr':(Ar,iv.mul(A,wr)),
            'rtheta':(At,iv.mul(A,actual_wt)),
            'thetatheta':(iv.sub(bt,iv.mul(c,actual_wt)),iv.add(ct,iv.mul(b,actual_wt)))}
    orders={'r':(1,0),'theta':(0,1),'rr':(2,0),'rtheta':(1,1),'thetatheta':(0,2)}
    sh={key:polar_shoulder(sj,odd,i,j,fac[i],values) for key,(i,j) in orders.items()}
    speed=mag(sh['r']);assert np.min(speed[0])>0
    unit=tuple(iv.div(v,speed) for v in sh['r'])
    def toframe(v):
        return iv.add(iv.mul(unit[0],v[0]),iv.mul(unit[1],v[1])),iv.sub(iv.mul(unit[0],v[1]),iv.mul(unit[1],v[0]))
    sh={key:toframe(v) for key,v in sh.items()};sh['r']=(speed,iv.exact(0.))
    swt=iv.div(sh['rtheta'][1],speed)
    # Radial directions align at both coordinate axes by reflection and the positive axis signs.
    # Use half-turn symmetry only: distance to one of the two registered opposite rays is <= pi/2.
    delta=iv.sub(actual_wt,swt);phase=vmax(iv.scale(number(F(1,2)),float(iv.up(math.pi))))
    phase=vmax(iv.scale(pert(vmax(delta)),phase))
    out={};hor={};zgap={}
    for key,(i,j) in orders.items():
        z=signed_vertical_gap(i,j);zgap[key]=[float(np.max(abs_lower(z))),vmax(z)]
        d=mag(tuple(iv.sub(x,y) for x,y in zip(formal[key],sh[key])))
        err=V if key=='theta' else Vt if key=='thetatheta' else 0.
        loss=iv.add(iv.add(d,iv.scale(mag(sh[key]),phase)),iv.exact(err))
        hor[key]=vmax(loss);out[key]=vmax(mag((loss,z)))
    z=signed_vertical_gap(0,0);zgap['X']=[float(np.max(abs_lower(z))),vmax(z)]
    # Half-turn anti-periodicity of each horizontal rim cancels its center; both centers are on the common axis.
    dx=iv.scale(number(F(1,2)),float(iv.up(math.pi)));dx=iv.scale(dx,hor['theta']);out['X']=vmax(mag((dx,z)))
    # The normalized cross product difference is at most 2 times the cross difference / min(area).
    # A tighter bound comes from taking both cross products in the radial horizontal frames first.
    def normal(A,B,p,t,defect):
        bx,by=B
        if defect:bx=iv.add(bx,pert(defect));by=iv.add(by,pert(defect))
        cr=(iv.neg(iv.mul(p,by)),iv.sub(iv.mul(p,bx),iv.mul(A,t)),iv.mul(A,by));norm=mag(cr)
        assert np.min(norm[0])>0 and np.min(cr[2][0])>0
        return [iv.div(v,norm) for v in cr]
    def shoulder_z(i,j):return cosine([iv.mul(fac[i],number(F(v))) for v in sj[i,iz:]],k,j,values)
    ncap=normal(A,formal['theta'],iv.neg(first),iv.neg(angle),V)
    nsh=normal(speed,sh['theta'],shoulder_z(1,0),shoulder_z(0,1),0.)
    nlocal=mag(tuple(iv.sub(x,y) for x,y in zip(ncap,nsh)));nu=vmax(iv.add(nlocal,iv.scale(mag(ncap[:2]),phase)))
    record=dict(field=cap['field'],geometry=cap['geometry'],metric=cap['metric'],physical_height_jets=hsha,
        cap=sha(a.cap/'cap.json'),registered=cap['registered'],shoulder=meta['quintic_sha256'],tensor=bind['tensor_sha256'],
        source=sha(Path(__file__)),quadrant_boxes=a.boxes,cartan_rim_errors={'chi':chi,'V':V,'V_theta':Vt},
        actual_minus_shoulder_phase_derivative_upper=vmax(delta),maximum_aligned_phase_angle=phase,
        full_cartesian_sup_upper=out,full_unit_normal_sup_upper=nu,vertical_difference_sup_lower_upper=zgap,
        convention='Use the actual finite shoulder in increasing material radius; embed the cap with height -f, center both horizontal half-turn axes, align one horizontal radial direction, and translate the rim mean vertically.',
        scope='A finite full-circle upper bound and physical vertical lower bounds for these two actual Cartesian traces. Positive gaps remain.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n');print(json.dumps(record))


if __name__=='__main__':main()
