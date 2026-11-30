"""Apply the published R938 rank-one obstruction to the actual retained projected field."""
import argparse
import json
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,hull,PI,wave
from r938_two_curvature_buffers_and_the_fixed_three_shoulder_metric import Bridge,DEN,E,T,EXTENSION,L1,RM,SCALE
from r917_tilted_annulus_and_exact_three_connector_material import COS,SIN


def actual(q):
    q=Q(q);f=Q.from_float(float(q))
    return hull(min(q,f),max(q,f))


def report(x):return [str(x.lo),str(x.hi)]


def spectral(v,w):
    E=v[0].sq()+v[1].sq();F=v[0]*w[0]+v[1]*w[1];G=w[0].sq()+w[1].sq()
    top=(E+G+((E-G).sq()+4*F.sq()).sqrt())/2
    lower=max(Q(0),top.lo-1,1-top.hi)
    return dict(horizontal_E=report(E),horizontal_F=report(F),horizontal_G=report(G),
                largest_eigenvalue=report(top),vertical_only_error_lower=str(lower),
                above_one_part_per_million=lower>Q(1,10**6))


def saved_mark(r):
    m=interval(tuple(map(Q,r['radial_target_interval'])));D=interval(tuple(map(Q,r['angular_target_interval'])))
    T,C=r['physical_six'][1:3]
    v=[interval(Q(x))/m for x in T[:2]];w=[interval(Q(x))/D for x in C[:2]]
    return dict(model=r['model'],t=r['t'],phase=r['phase'],azimuth=r['unrotated_material_azimuth'],
                sample_indices=r['sample_indices'],**spectral(v,w))


def radius(rhs):
    a,b=Q(0),Q(2)
    def root(target):
        lo,hi=a,b
        if not lo+lo**3/3<=target<=hi+hi**3/3:raise ValueError('different Enneper continuation')
        for _ in range(90):
            mid=(lo+hi)/2
            if mid+mid**3/3<target:lo=mid
            else:hi=mid
        return lo,hi
    return hull(root(rhs.lo)[0],root(rhs.hi)[1])


def azimuth_root(a,ad,norm,normv,T0,side):
    # phi=alpha+2pi*t. The physical source sign at alpha=0 or pi determines
    # the opposite horizontal axis. The theta derivative of the lift is >=1/norm.
    base=Q(side,2)
    def data(x):
        p=x+base
        c1,s1=wave(p.lo,p.hi,1);c2,s2=wave(p.lo,p.hi,2)
        vals=[c1,s1,c2,s2];ders=[-s1,c1,-2*s2,2*c2]
        v=sum((u*v for u,v in zip(a[1:],vals,strict=True)),interval(0))
        dv=sum((u*v for u,v in zip(ad[1:],vals,strict=True)),interval(0))
        dphi=sum((u*v for u,v in zip(a[1:],ders,strict=True)),interval(0))
        return a[0]+v/norm,ad[0]+dv/norm-v*normv/norm.sq(),dphi/norm
    def residual(t):return 2*PI*t+T0*data(interval(t))[0]
    l,r=Q(-2),Q(2)
    for _ in range(10):
        if residual(l).hi<0 and residual(r).lo>0:break
        l*=2;r*=2
    else:raise ValueError('the angular root is not bracketed')
    for _ in range(58):
        m=(l+r)/2;err=residual(m)
        if err.hi<0:l=m
        elif err.lo>0:r=m
        else:
            speed=(2*PI/norm).lo
            if speed<=0:raise ValueError('unresolved angular derivative')
            l,r=max(l,m-err.hi/speed),min(r,m-err.lo/speed)
            break
    cut=hull(l,r)
    return cut,data(cut)


def primitive(v,c,d=None):
    if d is None:return v/4+sum((c[i]*c[j]*power(v,i+j+1)/(i+j+1) for i in range(3) for j in range(3)),interval(0))
    return sum((2*c[i]*d[j]*power(v,i+j+1)/(i+j+1) for i in range(3) for j in range(3)),interval(0))


def power(v,n):
    p=interval(1)
    for _ in range(n):p=p*v
    return p


def axis(mark,side,c,law):
    width=Q(1,8);delta=E+width/2
    if not E+width<mark<L1-E-width:raise ValueError('axis test requires both continuations frozen')
    # enclose mathematical rational constants and their nearest binary source spellings
    local=interval(mark+EXTENSION)-actual(EXTENSION);length=actual(L1)
    v=(local-delta)/(length-2*delta);vs=interval(1)/(length-2*delta)
    a=[c[10+j]+(2*v-1)*c[15+j] for j in range(5)];ad=[2*c[15+j] for j in range(5)]
    n=interval(1);nd=interval(0);reg=actual(Q(1,10**12))
    for freq,x,dx in zip((1,1,2,2),a[1:],ad[1:],strict=True):
        mag=(x.sq()+reg).sqrt();n+=freq*mag;nd+=freq*x*dx/mag
    taper=64*power(v,3)*power(1-v,3);td=192*power(v,2)*power(1-v,2)*(1-2*v)
    if taper.hi>1 and not (0<v.lo and v.hi<1):raise ValueError('outside the positive azimuth chart')
    phi,(W,Wv,Wp)=azimuth_root(a,ad,n,nd,taper,side)
    alphas=(td*W+taper*Wv)*vs;alphap=1+taper*Wp
    # At both physical axes the source azimuth is alpha, each radius has zero
    # angular derivative, and the azimuth speed is the signed y derivative / x.
    r=radius(interval(T+T**3/3)+actual(EXTENSION)+delta)
    h=radius(interval(RM+RM**3/3)-interval(delta)/actual(SCALE))
    left=r-power(r,3)/3;sg=(-1)**side
    right=actual(SCALE)*(actual(COS)*(h-power(h,3)/3)+sg*actual(SIN)*h.sq())
    ls=(r+power(r,3))/left;rs=actual(SCALE)*(h+power(h,3))/right
    rate=(1-v)*ls+v*rs;theta_s=rate*alphas;theta_phi=rate*alphap
    def controls(off):
        return c[off]+sg*c[off+1]+c[off+3],sg*c[off+2]+2*c[off+4]
    A,Ap=controls(0);B,Bp=controls(5)
    b=[1-A+B,2*A-6*B,6*B];db=[-Ap+Bp,2*Ap-6*Bp,6*Bp]
    I0=primitive(interval(1),b);It=primitive(v,b);sigma=It/I0
    sigma_v=(interval(Q(1,4))+(b[0]+v*(b[1]+v*b[2])).sq())/I0
    sigma_p=(primitive(v,b,db)-sigma*primitive(interval(1),b,db))/I0
    rxy=left+(right-left)*sigma
    rv=(right-left)*sigma_v;rp=(right-left)*sigma_p
    d=law.jet(mark)[0];D=hull(Q(d.lo,DEN),Q(d.hi,DEN))
    radial=[rv*vs+rp*theta_s,rxy*theta_s];angle=[rp*theta_phi/D,rxy*theta_phi/D]
    return dict(bridge=1,material_arclength_from_left=str(mark),projected_azimuth_turns=str(Q(side,2)),
                normalized_source_angle_turns=report(phi+Q(side,2)),D=report(D),**spectral(radial,angle))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--state',type=Path,required=True)
    parser.add_argument('--settings',type=Path,required=True);args=parser.parse_args()
    config=json.loads(args.settings.read_bytes());blob=args.state.read_bytes()
    if len(blob)!=config['archive_bytes'] or sha256(blob).hexdigest()!=config['archive_sha256']:
        raise ValueError('different actual first projected-shell state')
    with ZipFile(BytesIO(blob)) as z:
        names=z.namelist()
        def read(name):
            paths=[x for x in names if x.rsplit('/',1)[-1]==name]
            if len(paths)!=1:raise ValueError('missing '+name)
            return json.loads(z.read(paths[0]))
        saved=read('vertical-section-shell-state.json')
        if saved['working_updates'] or saved['fixed_material']!=config['fixed_material']:
            raise ValueError('unexpected vertical update or different target')
        peaks=[x for x in names if 'whole-worst-' in x and 'base' in x.split('/')]
        if len(peaks)!=1:raise ValueError('missing retained original baseline jets')
        original=[saved_mark(x) for x in json.loads(z.read(peaks[0]))]
    coord=[interval(Q(x)) for x in saved['polar']]
    if len(coord)!=31:raise ValueError('wrong projected field')
    law=Bridge(1)
    truth=[axis(L1*Q(a,16),s,coord,law) for a in range(2,15) for s in (0,1)]
    best=max(truth,key=lambda v:Q(v['vertical_only_error_lower']))
    out=dict(actual_source=config['source_run'],actual_artifact=config['archive_id'],saved_binary_jet_results=original,
             all_real_registered_axis_roots=truth,best_analytic_witness=best,entire_fixed_XY_vertical_family_excluded_at_eta_1e_6=best['above_one_part_per_million'],
             changes_to_the_horizontal_map_excluded=False,whole_flexible_shell_solved=False)
    target=Path('horizontal-rank-one-report.json');target.write_text(json.dumps(out,sort_keys=True)+'\n')
    print('R938_EXACT_FIXED_HORIZONTAL_RANK_ONE_WITNESS',json.dumps(best),flush=True)
    print('R938_ACTUAL_RETAINED_HEIGHT_FAMILY',json.dumps({k:v for k,v in out.items() if isinstance(v,bool)}),flush=True)


if __name__=='__main__':main()
