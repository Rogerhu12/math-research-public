"""Bind a finite shared Cartesian shoulder to actual nonproportional Dirichlet data and bound all its point radii."""
import argparse,hashlib,json,math,sys
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp
import numpy as np

HERE=Path(__file__).resolve().parent
SCRIPTS=HERE.parents[1]
sys.path.insert(0,str(SCRIPTS));sys.path.insert(0,str(HERE.parent/'twofold'))
from prepare_stage import prepare
from physical_port import install_recorded
from bounded_development import mean
from shoulder_dirichlet import R,digest
import tensor_interval_geometry as iv
from tensor_interval_center import CoreLiftIntervals,lift_weights

def absupper(v):
    return np.maximum(abs(v[0]),abs(v[1]))

def outward(v):
    return float(np.nextafter(float(v),np.inf))

def upper_sqrt(value):
    x=float(np.nextafter(math.sqrt(float(value)),np.inf))
    while F(x)**2<value:x=float(np.nextafter(x,np.inf))
    return F(x)

def build(packet,source,out,N,freq,splits):
    meta=json.loads((packet/'summary.json').read_text())
    assert meta['solver_success'] and meta['fixed'] and meta['terminal_kind']=='prescribed-physical-Dirichlet-height' and meta['modes'] in (32,40,42,48)
    assert digest(packet/'state.npz')==meta['raw_sha256'] and digest(packet/'physical.npz')==meta['quintic_sha256']
    install_recorded(packet.parent/'regular-port-48.json',meta['port_file_sha256'])
    _,obj,flow,sol=prepare.read_field(source.resolve(),packet)
    obj.initial(sol.p);assert np.array_equal(obj._core.coefficients,np.asarray(meta['central_support']))
    sol.sol=prepare.SharedJetQuintic.from_ppoly(sol.sol);knots=sol.x.copy()
    for k in np.unique(np.r_[flow.breaks,flow.spline.x*flow.end,.75*flow.end,.04]):
        if knots[0]<k<knots[-1] and np.min(abs(knots-k))>=1e-10:knots=np.sort(np.r_[knots,k])
    extra=knots[:-1,None]+np.diff(knots)[:,None]*np.arange(1,splits)/splits
    sol.x=np.sort(np.r_[knots,extra.ravel()]);sol.y=sol.sol(sol.x)
    sol.mean_spline=mean(flow,sol,N,8)
    lifted=prepare.CenterLift(obj,flow,sol,.04)
    tensor=prepare.CartesianTensor(lifted,prepare.SharedJetQuintic,freq)
    data=dict(knots=tensor.rep.x,jets=tensor.rep.jets,odd=tensor.odd,even=tensor.even,core_frequencies=tensor.core.frequencies,core_coefficients=tensor.core.coefficients,chart_E0=tensor.E0,chart_Epp=tensor.Epp,lift_width=tensor.width,primary_q=meta['actual_primary'],radius_jets=np.asarray(flow.profile(tensor.rep.x))[:,None],chart_warp=flow.warp_e,physical_end=flow.end,physical_peak=meta['peak'],turn_caps=np.asarray(meta['turn_caps']))
    dest=out/'tensor.npz'
    with dest.open('xb') as handle:np.savez_compressed(handle,**data)
    bound=dict(source_raw_sha256=meta['raw_sha256'],source_physical_sha256=meta['quintic_sha256'],source_metric=meta['annular_metric'],source_H_sha256=hashlib.sha256(np.asarray(meta['imposed_height'],dtype='<f8').tobytes()).hexdigest(),tensor_sha256=digest(dest),quadrature_angles=N,quadrature_order=8,splits=splits,frequencies=freq,knots=len(tensor.rep.x),raw_outer_height_offsets=meta['imposed_height'])
    (out/'tensor-binding.json').write_text(json.dumps(bound,indent=2)+'\n')
    return data,bound

def node_table(N):
    mp.iv.dps=60;table=np.empty((2,2,4*N))
    for i in range(4*N):
        angle=mp.iv.pi*i/(2*N)
        for k,fn in enumerate((mp.iv.cos,mp.iv.sin)):
            z=fn(angle);table[k,0,i]=iv.dn(float(z.a));table[k,1,i]=iv.up(float(z.b))
    return table

def audit(data,N,center_boxes):
    s=data['knots'];jets=data['jets'];odd=data['odd'];even=data['even'];m=len(odd)
    assert jets.shape==(3,2*m+1+len(even),len(s)) and np.all(np.diff(s)>0)
    table=node_table(N);angle=np.arange(N+1)
    def basis(kind,freq):
        ids=np.multiply.outer(freq,angle)%(4*N)
        return table[kind,0,ids],table[kind,1,ids]
    blocks=[basis(0,odd),basis(1,odd),basis(0,even)]
    node=[];rim=None
    for i in range(0,len(s),8):
        cc=jets[0,:,i:i+8]
        x,y,z=[iv.linear_field(iv.exact(c),b) for c,b in zip((cc[:m],cc[m:2*m],cc[2*m+1:]),blocks)]
        z=iv.add(z,iv.exact(cc[2*m,:,None]));xy=iv.add(iv.square(x),iv.square(y))
        rss=iv.add(xy,iv.square(z));node.extend(iv.up(np.sqrt(rss[1].max(axis=1))))
        if i+8>=len(s):rim=(iv.up(np.sqrt(xy[1][-1].max())),absupper(z)[-1].max())
    freq=np.r_[odd,odd,0,even];weights=iv.scale(iv.square(iv.exact(freq[:,None])),1.)
    c=iv.mul(iv.exact(abs(jets[0])),weights);angular_second=iv.interval_sum_terms(c,0)[1]
    # The gap between angle knots is pi/(2N) < 1.571/N.
    angular=iv.up(angular_second*(1.571/N)**2*.125000000001)
    node=iv.up(np.array(node)+angular);rim=[iv.up(v+angular[-1]) for v in rim]
    h=iv.up(np.diff(s));M=[]
    for i in range(0,len(s)-1,24):
        j=min(len(s)-1,i+24)
        bs=iv.hermite_bernstein(s[i:j+1],jets[:,:,i:j+1],2)
        cb=np.max(absupper(bs),axis=0)
        M.extend(iv.interval_sum_terms(iv.exact(cb),0)[1])
    radial=iv.up(np.asarray(M)*iv.up(h*h)*.125000000001)
    span=iv.up(np.maximum(node[:-1],node[1:])+radial)
    correction,proof=CoreLiftIntervals(data,center_boxes).all_boxes()
    delta=np.max(absupper(correction)[0],axis=(1,2))
    w=float(data['lift_width']);weights=absupper(lift_weights(np.array([0.]),np.array([w]),w,0))[0]
    center=iv.up(1.733*iv.interval_sum_terms(iv.mul(iv.exact(delta),iv.exact(weights)),0)[1])
    span=iv.up(span+np.where(s[:-1]<w,center,0));i=int(np.argmax(span))
    # The true support core has h=1+sum c*cos(k*phi). Arclength and chart inverses
    # fix psi=0,pi/2 by the even-frequency symmetry; both h derivatives vanish there.
    gap=abs(sum(F(float(c))*(1-(-1)**(int(k)//2)) for k,c in zip(data['core_frequencies'],data['core_coefficients'],strict=True)))
    assert all(int(k)%2==0 for k in data['core_frequencies'])
    return dict(shoulder_diameter_upper=outward(2*span[i]),radial_span=i,span_ends=s[i:i+2].tolist(),rim_xy_upper=outward(rim[0]),rim_abs_z_upper=outward(rim[1]),max_radial_interpolation_error=outward(max(radial)),max_angular_interpolation_error=outward(max(angular)),center_lift_vector_upper=outward(center),analytic_core_axis_gap_exact=str(gap),analytic_core_axis_gap_lower=float(np.nextafter(float(gap),-np.inf)),angular_quadrant_subintervals=N,center_quadrant_boxes=center_boxes,center_proof=proof)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('packet','source','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--mean-angles',type=int,default=1024);p.add_argument('--spectrum',type=int,default=175)
    p.add_argument('--splits',type=int,default=1);p.add_argument('--angular',type=int,default=768)
    p.add_argument('--center-boxes',type=int,default=64);p.add_argument('--cartan',type=Path);p.add_argument('--annulus',type=Path)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    assert args.mean_angles>=512 and 1<=args.splits<=8 and args.angular>=128 and args.center_boxes>=16
    data,binding=build(args.packet,args.source,args.out,args.mean_angles,args.spectrum,args.splits)
    result=audit(data,args.angular,args.center_boxes);result.update(binding)
    result['scope']='Strict bound for this finite shared Cartesian two-jet shoulder, including its exact support lift and its defined shared mean-height spline. The Gauss-computed mean knots define this finite field. The bound does not identify them with an exact antiderivative of the original unprojected Frenet equations.'
    assert (args.cartan is None)==(args.annulus is None)
    if args.cartan is not None:
        f=np.load(args.annulus);c=json.loads(args.cartan.read_text())
        assert c['field_sha256']==digest(args.annulus) and c['geometry_sha256']==f['geometry'].item()==binding['source_metric']
        assert hashlib.sha256(f['Hphysical'].astype('<f8').tobytes()).hexdigest()==binding['source_H_sha256']
        w=F(c['max_abs_background_slope']);D=F(c['lower_D']);sq=1+w*w
        e=F(1)+w*w/2
        # For z or horizontal radial speed use the full metric identity Xr.Xr=E.
        fq=upper_sqrt(sq*(1-D))
        hxy=F(result['rim_xy_upper'])+F(R)*e;hz=F(result['rim_abs_z_upper'])+F(R)*fq
        rr=upper_sqrt(hxy*hxy+hz*hz)
        G=F(result['analytic_core_axis_gap_exact'])
        result.update(cartan_sha256=digest(args.cartan),annulus_field_sha256=digest(args.annulus),positive_annulus_radius_if_common_rim=outward(rr),remaining_inner_radial_length_for_G_over_D_point_one=float(np.nextafter(float(5*G-rr),-np.inf)),
                      cap_scope='Assumes the actual annular outer circle has been registered to this shoulder in the common vertical frame. For a maintained cut mismatch add its C0 error; for the true inner cap add its separately bounded maximum meridional length to the radius.')
    dest=args.out/'diameter.json';dest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main()
