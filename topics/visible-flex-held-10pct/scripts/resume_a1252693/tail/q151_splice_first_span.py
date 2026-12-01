"""Replace the first annular height span by the C2 join from the true registered nonlinear core."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np
from q151_core_hull import fup,read,sha,up

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'geometry'))
from affine_macro_cartan import field_data
from annulus_lobatto import fl
from cut_transport import Interval,as_interval,casteljau,fixed_cut_interval,jets as jet_values
from height_hessian_exact import log_bounds,sub


def slope_controls(dd,p0,p1,q0,q1):
    return [p0,p0+dd*q0/3,p1-dd*q1/3,p1]


def controls(dd,h0,h1,p0,p1,q0,q1):
    return [h0,h0+dd*p0/5,h0+2*dd*p0/5+dd*dd*q0/20,
            h1-2*dd*p1/5+dd*dd*q1/20,h1-dd*p1/5,h1]


def diff(c,dd):
    return [(len(c)-1)*(y-x)/dd for x,y in zip(c,c[1:])]


def peak(c):
    return max(v.upper_abs() for v in c)


def radial_product(lo,hi,d,j):
    n=len(d)
    val=as_interval(0)
    if j<n:val+=(n-j)*lo*d[j]
    if j:val+=j*hi*d[j-1]
    return val/n


def bounds(lo,hi,d,coeffs,mu):
    L=lo.lo
    mean=peak(mu);U=mean;Urr=peak(diff(mu,d));P=F(0);H=F(0);rr=Urr;rt=F(0);tt=mean/L;hrr=Urr;sl=mean
    for n,c in enumerate(coeffs,1):
        m=2*n;wt=(1+m)**2;v=diff(c,d);dv=diff(v,d)
        h,p,q=peak(c),peak(v),peak(dv)
        U+=wt*p;Urr+=wt*q;P+=wt*m*h/L;H+=h;sl+=p;hrr+=q
        rho=[radial_product(lo,hi,v,j) for j in range(6)]
        rr+=q;rt+=m*peak([a-b for a,b in zip(rho,c)])/L**2
        tt+=peak([a-m*m*b for a,b in zip(rho,c)])/L**2
    return {k:up(v) for k,v in dict(U=U,Urr=Urr,P=P,H=H,mean=mean,vertical=max(rr+rt,tt+rt),slope0=sl,rr0=hrr,rt0=rt,tt0=tt).items()}


def bg_bounds(ri,lo,hi,cells):
    # Exact log metric in the first microscopic spans. A mesh extension cannot enter below the true cut.
    a=max(F(0),log_bounds(lo.lo/ri.hi)[0]);b=log_bounds(hi.hi/ri.lo)[1]
    assert 0<=a<=b<=cells[-1][1]
    amps=[];slopes=[]
    for l,u,c in cells:
        if b<l or a>u:continue
        left=max(l,a);right=min(u,b);v=(left-l)/(u-l);w=(right-l)/(u-l)
        if v==1:
            amps.append(abs(c[-1]));slopes.append(abs(c[-1]+fl.derivative(c,u-l)[-1]))
            continue
        am=sub(c,v,w)
        wp=[x+y for x,y in zip(c,fl.lift(fl.derivative(c,u-l)),strict=True)]
        amps.append(max(map(abs,am)));slopes.append(max(map(abs,sub(wp,v,w))))
    return up(max(amps)),up(max(slopes))


def main():
    pa=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','deep-frame','circles','cut-jets','work','out'):
        pa.add_argument('--'+key,type=Path,required=True)
    pa.add_argument('--sub',type=int,default=12)
    pa.add_argument('--compare',type=Path)
    a=pa.parse_args();assert 1<=a.sub<=192
    deep=read(a.deep_frame);pkt=read(a.circles/'return.json');npz=a.circles/'computational-circles.npz'
    z,cells,_,r,jets,means,hsha=field_data(a.field,a.geometry)
    m=len(z['Hphysical']);native=read(a.cut_jets)['jets'];jr=read(a.cut_jets.with_name('return.json'))
    assert deep['source_state']==jr['saved_root']==pkt['input']['state'] and jr['verified'] and max(jr['root_blocks'].values())<1e-9
    assert deep['field']==jr['field']==pkt['field']==sha(a.field)
    assert deep['metric']==jr['metric']==pkt['metric']==z['geometry'].item()
    assert deep['scientific_inputs']['full_metric']==sha(a.geometry)
    assert deep['scientific_inputs']['circles']==pkt['all_circles_sha256']==sha(npz)
    assert pkt['input']['cut_jets']==sha(a.cut_jets) and pkt['modes']==m
    bind=read(a.work/'binding.json');cfg=read(a.work/'runtime.json')
    assert sha(a.work/'binding.json')==deep['scientific_inputs']['binding']==pkt['input']['binding']
    assert bind['template']==cfg['microParent']=='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'
    assert cfg['rCut']==.295 and cfg['wCut']==.06395095586840946 and cfg['physicalSlopeFactor']==1.1*bind['h']
    src=a.work/'factory/scripts';base=src/'held10-605683e0-cone-base.mjs';weight=src/'held10-605683e0-cone-weighted.mjs'
    assert sha(base)=='70f307aae197bc0e2892ab0915093a6281311f8f04a519667c4d84545001a67f'
    assert sha(weight)=='03e86290902b80c0325fe7f21987159e7a10714bb73e43033ad67783f5721f2c'
    assert 'if(x>=.5)g={...g,logw:logCut,dlogwdx:0}' in base.read_text()
    R=F(cfg['rCut']);W=F(cfg['wCut']);AA=F(float(1.1))*W/R
    gl,gu,gc=cells[0];da=fl.derivative(gc,gu-gl);dda=fl.derivative(da,gu-gl)
    assert gl==0 and gc[0]==AA==fl.AA and da[0]==-AA and dda[0]==AA
    B=F(cells[-1][1]);assert F(deep['exact_cut_B'])==B
    lb,ub=fixed_cut_interval(B);nbit=1<<320;ri=Interval(F(math.floor(lb*nbit),nbit),F(math.ceil(ub*nbit),nbit))
    f=deep['outer_common_frame'];assert F(f['ri_lower'])==ri.lo and F(f['ri_upper'])==ri.hi
    with np.load(npz) as q:
        n0=q['nodes'][0];assert q['source_state'].item()==deep['source_state']
    raw=list(map(lambda v:F(float(v)),n0[1:]))
    assert len(raw)==3*m+3 and raw[0]==F(native['radius'])==F(deep['root_work_radius'])
    assert raw[1:]==list(map(F,[*native['height'],*native['slope'],*native['second'],native['meanSlopeCorrection'],native['meanSecondCorrection']]))
    sigma=ri/raw[0];r0=F(r[0]);r1=F(r[1]);assert 0<ri.hi<r0<r1<fl.RO
    oldd=r1-r0;newd=as_interval(r1)-ri;tleft=(ri-r0)/oldd
    assert tleft.upper_abs()<F(1,10**7)
    right=[np.asarray(k[1],dtype='<f8') for k in jets]
    right_sha=hashlib.sha256(np.asarray([r[1],*right[0],*right[1],*right[2],means[0][1],means[1][1]],dtype='<f8').tobytes()).hexdigest()
    hL=[sigma*v for v in raw[1:m+1]];pL=list(map(as_interval,raw[m+1:2*m+1]))
    qL=[as_interval(v)/sigma for v in raw[2*m+1:3*m+1]]
    p0=as_interval(raw[-2]);q0=as_interval(raw[-1])/sigma
    ph,pq=as_interval(F(means[0][1])),as_interval(F(means[1][1]))
    mean=slope_controls(newd,p0,ph,q0,pq)
    oldmean=slope_controls(oldd,*map(F,(means[0][0],means[0][1],means[1][0],means[1][1])))
    oldp,oldq=jet_values(oldmean,tleft,oldd,2)
    zero=as_interval(0);dm=slope_controls(newd,p0-oldp,zero,q0-oldq,zero)
    coeffs=[];delta=[];delta_left=[[],[],[]]
    for j in range(m):
        h0,s0,d0=[F(k[0,j]) for k in jets];h1,s1,d1=[F(k[1,j]) for k in jets]
        co=controls(newd,hL[j],as_interval(h1),pL[j],as_interval(s1),qL[j],as_interval(d1))
        prev=controls(oldd,h0,h1,s0,s1,d0,d1)
        oh,op,oq=jet_values(prev,tleft,oldd)
        shift=[hL[j]-oh,pL[j]-op,qL[j]-oq]
        for v,arr in zip(shift,delta_left):arr.append(v.upper_abs())
        delta.append(controls(newd,shift[0],zero,shift[1],zero,shift[2],zero));coeffs.append(co)
    phi=F(f['phi_W2']);C=F(f['C_W2']);meanZ=F(f['vertical_translation_relative_to_rotation'])
    zmean_absolute=F(deep['maxima']['absolute_Z_support']['upper'])
    maxMet=maxK=maxZ=maxR=maxGrad=F(0);Dmin=F(1);dj0=dj1=dj2=darboux=F(0)
    for j in range(a.sub):
        tl=F(j,a.sub);tr=F(j+1,a.sub);lo=ri+tl*newd;hi=ri+tr*newd;d=newd/a.sub
        restrict=lambda b:sub(b,tl,tr)
        zeta=bounds(lo,hi,d,[restrict(c) for c in coeffs],restrict(mean))
        corr=bounds(lo,hi,d,[restrict(c) for c in delta],restrict(dm))
        U,Urr,P=[zeta[k] for k in ('U','Urr','P')]
        alpha,wp=bg_bounds(ri,lo,hi,cells);W=alpha*hi.hi;E=1+W**2
        G=(2*W+U)*U;e=G+E*P**2;assert max(G,e)<F(1,4)
        phi1=up(4*P*(wp*(1+W*U)+E*Urr));phi=up(phi+d.hi*phi1);assert phi<F(1,2)
        V=up(2*(G+phi));C=up(C+d.hi*V);meanZ=up(meanZ+d.hi*zeta['mean'])
        V1=up(4*(W*Urr+U*(wp+Urr)+phi1));angular=up(2*C/lo.lo)
        off=V+(1+V)*angular+(W+U)*P;metric=up(off+2*angular+angular**2+P**2)
        assert metric<1
        horiz=up(V1+4*(V/lo.lo+C/lo.lo**2)+V/lo.lo+4*C/lo.lo**2)
        K=up((max(wp,alpha)+horiz+zeta['vertical'])/(1-metric))
        maxK=max(maxK,K);maxMet=max(maxMet,metric);maxR=max(maxR,hi.hi+C);maxGrad=max(maxGrad,V+angular)
        zmean_absolute=up(zmean_absolute+d.hi*(W+zeta['mean']))
        maxZ=max(maxZ,zmean_absolute+zeta['H'])
        # For a difference polynomial the unknown additive mean height is removed once by vertical translation.
        # Its mean-height difference across this first span is at most full_width * sup|delta_mu|.
        dj0=max(dj0,up((corr['H']+newd.hi*peak(dm))/lo.lo**2))
        dj1=max(dj1,up((corr['slope0']+corr['P'])/lo.lo))
        dj2=max(dj2,corr['vertical'])
        Dmin=min(Dmin,(1-(W+U)**2-P**2))
        # R160's unprojected residual majorant over a micro interval, without cancellation of genuine perturbations.
        pr=zeta['rr0'];pa=zeta['slope0'];T=P;Bcross=zeta['rt0']
        # rt0 and tt0 use cancellation in r H'_m - H_m and r H'_m-m^2 H_m.
        # The mean contributes mu/r to tt0; the rr covariant factor contains the connection correction.
        La=pr+W*wp*pa
        Ca=zeta['tt0']+W**2*pa/lo.lo
        gb=wp*Ca+alpha*La+La*Ca+Bcross**2+alpha*wp*(2*W*pa+pa**2+T**2)
        darboux=max(darboux,up(gb))
    # Core and outer knots use one scalar height and the same true background.
    # The two finite corrections share all right-hand jets. All phases are developed in place.
    germ=cells[0][2];aprime=fl.derivative(germ,cells[0][1]-cells[0][0])[0]
    assert F(germ[0])==fl.AA and germ[0]+aprime==0
    raw_mean_slope_gap=(ri*F(germ[0])+p0-as_interval(F(native['meanSlope']))).upper_abs()
    raw_mean_second_gap=(q0-as_interval(F(native['meanSecond']))/sigma).upper_abs()
    outer=dict(phi_W2=phi,C_W2=C,V_W2=V,radial_phase_derivative_W2=phi1,horizontal_second_radial_W2=V1,
               C_over_r_squared=up(C/r1**2),phi_over_r=up(phi/r1),vertical_translation_relative_to_rotation=meanZ)
    def lower(v):
        x=float(v)
        if F(x)>v:x=math.nextafter(x,-math.inf)
        return x
    result=dict(field=deep['field'],metric=deep['metric'],source_state=deep['source_state'],deep_frame_sha256=sha(a.deep_frame),
         physical_radius_height_jets_sha256=hsha,right_jet_sha256=right_sha,frame_radius=str(r1),right_index=1,
         native_cut_jets_sha256=sha(a.cut_jets),original_native_circles_sha256=sha(npz),full_metric_sha256=sha(a.geometry),
         left_common_vertical_twojet=True,right_common_vertical_twojet=True,modes=m,radial_nodes=len(r),
         exact_target_meridian_common_twojet=True,exact_target_w_at_cut='AA*r_i',exact_target_dwr_at_cut='0',exact_target_ddwr_at_cut='0',
         exact_target_AA=str(AA),template_inner_working_source=sha(base),original_source_weights=sha(weight),
         original_depth=pkt['stages']//144,original_stages=pkt['stages'],analytic_cut_B=str(B),original_binary_knot=str(r0),
         true_cut_bounds=list(map(str,(ri.lo,ri.hi))),subintervals=a.sub,continuous_relative_metric_upper=fup(maxMet),
         continuous_actual_principal_upper=fup(maxK),metric_upper_exact=str(maxMet),principal_upper_exact=str(maxK),
         positive_horizontal_projection=maxGrad<1,lower_D=lower(Dmin),unprojected_Darboux_upper=fup(darboux),
         horizontal_radius_support=fup(up(maxR)),absolute_Z_support=fup(up(maxZ)),
         normalized_change_from_original_first_polynomial=dict(height_over_r_squared=fup(dj0),gradient_over_r=fup(dj1),hessian=fup(dj2)),
         original_height_jump_modes_upper_at_left=[list(map(fup,q)) for q in delta_left],
         original_mean_correction_jump_upper_at_left=[fup((p0-oldp).upper_abs()),fup((q0-oldq).upper_abs())],
         registered_native_total_mean_slope_second_discrepancy=[fup(raw_mean_slope_gap),fup(raw_mean_second_gap)],
         outer_common_frame={k:str(x) for k,x in outer.items()},
         scope='Full first-span replacement on the fixed analytic metric, from the authenticated deep circle to outer radial knot one. Outside radial knot one the unchanged height and the propagated actual frame require an annular rebind. An exact family and vanishing residual require separate refinement.')
    if a.compare:
        prior=read(a.compare);assert prior['metric']==result['metric'] and prior['full_metric_sha256']==result['full_metric_sha256']
        assert prior['analytic_cut_B']==str(B) and prior['true_cut_bounds']==result['true_cut_bounds']
        assert prior['source_state']!=result['source_state'] or prior['field']!=result['field']
        keys=('continuous_relative_metric_upper','continuous_actual_principal_upper','unprojected_Darboux_upper')
        result['same_metric_comparison']=dict(prior=sha(a.compare),depths=[prior['original_depth'],result['original_depth']],
              radial_nodes=[prior['radial_nodes'],len(r)],modes=[prior['modes'],m],
              quantities={k:[prior[k],result[k]] for k in keys},
              normalized_correction={k:[prior['normalized_change_from_original_first_polynomial'][k],v]
                    for k,v in result['normalized_change_from_original_first_polynomial'].items()})
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
