"""Transfer positive reach through all moving world operations on the new
terminal movie. Bound the marked terminal motions for every expansion factor.
No sampled radius is substituted for the true reach."""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from true_changed_terminal_and_parallel_motion import qa,ev
from certify_complete_areas_and_material_motion import at,quadratic

def aq(x):
    x=F(x);return arb(x.numerator)/x.denominator
def unorm(a):return (sum(qa(v)**2 for v in a).upper()).sqrt().upper()
def to_grid(A):
    return int((A*2**40).upper().ceil().unique_fmpz())
def compact_derivatives(fields,cs):
    # A candidate center is exact dyadic. Including its entire bounding
    # cube gives an outer list of all possible simultaneous ball supports.
    common=0;sets={};a=[];h=[]
    for j,(kind,center,axis,width,direction) in enumerate(fields):
        u=unorm(axis);v=unorm(direction);ww=qa(width)
        if kind==0:g=u;hh=12*u/ww
        elif kind==1:g=u*u/2;hh=9*u*u/ww
        else:raise ArithmeticError(kind)
        a.append([to_grid(abs(qa(z))*v*g) for z in cs[:,j]]);h.append([to_grid(abs(qa(z))*v*hh) for z in cs[:,j]])
        if max(a[-1])==0:continue
        if width>1.1:common|=1<<j;continue
        box=[]
        for o in center:
            x=F(float(o));w=F(float(width));box.append(range(floor(8*(x-w))-1,ceil(8*(x+w))+1))
        for x in box[0]:
         for y in box[1]:
          for z in box[2]:
           k=x,y,z;sets[k]=sets.get(k,0)|(1<<j)
    masks=set(sets.values())|{0};A=H=0
    for m in masks:
        use=m|common;idx=[]
        while use:
            k=use&-use;idx.append(k.bit_length()-1);use-=k
        for j in range(len(cs)):
            A=max(A,sum(a[i][j] for i in idx));H=max(H,sum(h[i][j] for i in idx))
    return aq(F(A,2**40)),aq(F(H,2**40)),len(masks)
def normalized(r,alpha,beta,scale_lower):
    if not alpha<1:raise ArithmeticError(('deformation gradient bound',str(alpha)))
    return ((1-alpha)**2*r/((1+alpha)*(1+alpha+beta*r/scale_lower))).lower()
def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    k=np.load(p/'actual_world_endpoint_strains_curvature_pressure_and_the_registered_endpoint_mean.npz')
    v=np.load(p/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz')
    b=np.load(p/'time_localized_ambient_second_jet_controls_on_the_actual_area_normalized_parallel_torus.npz')
    n=np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz')
    K=a['controls'];D=int(a['denominator']);w=a['material_weight_controls'];G=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    A0=arb(G['initial_area'][0]).union(arb(G['initial_area'][1]));r=arb(263241983)/10**9
    # Centering each rotation-aligned world control net only uses convex
    # combinations of that net. Its radius is at most the diameter of the
    # coordinate bounding box. All rotations are proper orthogonal maps.
    center_bound=unorm([float(int(K[:,:,:,i].max())-int(K[:,:,:,i].min())) for i in range(3)])/D
    wscale=2**20*32;wb=aq(F(int(np.abs(w).max()),wscale));slopes=[]
    for i in (0,1):
        delta=K-np.roll(K,1,axis=i+1);B=K.shape[i+1]*unorm([float(np.abs(delta[:,:,:,j]).max()) for j in range(3)])/D
        eta=aq(F(w.shape[i]*int(np.abs(w-np.roll(w,1,axis=i)).max()),wscale))
        slopes.append(B+2*center_bound*eta/(4*(1-wb)**2))
    scale0=(A0/(slopes[0]*slopes[1])).sqrt().lower()
    fields=[(int(kk),c,u,wid,d) for kk,c,u,wid,d in zip(k['kind'],k['center'],k['axis'],k['width'],k['direction'])]
    C=v['reference_controls']
    if np.any(C[0]):raise ArithmeticError('initial equality')
    a1,h1,m1=compact_derivatives(fields,C)
    first=normalized(r,a1,h1,scale0)
    dm=qa(float(np.abs(v['offset']).max()));assert first>2*dm
    second=((first-dm)/(1+2*dm/first).sqrt()).lower()
    f2=[(int(z[11]),z[2:5],z[5:8],z[12],z[8:11]) for z in b['spec']]
    a2,h2,m2=compact_derivatives(f2,b['control'][None,:]);third=normalized(second,a2,h2,arb(1))
    knots=n['knot_times'];f3=[(int(z[10]),z[1:4],z[4:7],z[11],z[7:10]) for z in n['spec']];cc=np.zeros((len(knots),len(f3)))
    for j,z in enumerate(n['spec']):cc[int(z[0]),j]=n['control'][j]
    a3,h3,m3=compact_derivatives(f3,cc)
    if not a3<1:raise ArithmeticError('third shape global inverse')
    fourth=((1-a3)**2*third/(1+a3+h3*third)).lower()
    if not fourth>0:raise ArithmeticError('positive whole reach transfer')
    endpoint_loss=arb(0)
    for z,col in zip(n['spec'],n['control']):
        if int(z[0])!=len(knots)-1:continue
        u=unorm(z[4:7]);d=unorm(z[7:10]);kind=int(z[10]);wid=qa(z[11])
        endpoint_loss+=abs(qa(col))*d*wid*(u/4 if kind==0 else u*u/20)
    if not endpoint_loss<arb(4)/1000:raise ArithmeticError('strict physical endpoint budget')
    f=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text());q=f['exact_material_labels'];labels=q+a['raw_chord_labels'].tolist()
    X=np.array([at(K[0],u,D) for u in q],object)
    field=[(*fields[i],C[-1,i]) for i in np.flatnonzero(C[-1])]
    Y,N=zip(*(ev(K[-1],D,z,field) for z in labels));Y,N=np.asarray(Y,object),np.asarray(N,object)
    ix=(p/'terminal-full-physical-gauss-energy-integrals.txt').read_text().split();iv=lambda l,h:qa(float(l)).union(qa(float(h)))
    area=iv(*ix[:2]);mean=iv(*ix[2:4]);s=(A0/area).sqrt();d=qa(v['offset'][-1]);hm=mean/(s*area);w0=1/(1-2*d*hm).sqrt()
    sx=s*w0;sy=d*w0;mx=qa(float(sx.mid()));my=qa(float(sy.mid()));Ymid=Y*mx+N*my;err=[]
    for x,no in zip(Y,N):err.append((abs(sx-mx)*(x@x).sqrt()+abs(sy-my)*(no@no).sqrt()+endpoint_loss).upper())
    sep=[];sl=[]
    for w in f['signed_measures']:
        A,B,Cov=quadratic(X,Ymid[:len(q)],w);ids=w['labels'];wt=[qa(j) for j in w['weights']];e=(sum(a*err[i]**2 for a,i in zip(wt,ids))/sum(wt)).upper().sqrt().upper()
        v0=(A+B-2*Cov).sqrt();der=(B-Cov)/v0-e
        if not(A*B>Cov*Cov and der>0):raise ArithmeticError(('convexity or end growth unproved',str(A*B-Cov**2),str(der)))
        sep.append(str(((v0-e)/(10*r)).lower()));sl.append(str(der.lower()))
    z=Ymid[-1]-Ymid[-2];ch=(z@z).sqrt()-err[-1]-err[-2];gap=((ch-10*r)/2).lower()
    if not gap>0:raise ArithmeticError('world chord expansion')
    ans=dict(raw_initial_scale_lower=str(scale0),denominator_weight=str(wb),derivative_caps=[[str(a),str(h),m] for a,h,m in ((a1,h1,m1),(a2,h2,m2),(a3,h3,m3))],reach_after_each_world_operation=[str(u) for u in (first,second,third,fourth)],global_dilation_upper=str((r/fourth).upper()),terminal_displacement_upper=str(endpoint_loss.upper()),signed_lower_for_every_terminal_dilation_above_one=sep,rigid_branches_derivative_lower=sl,unmarked_lower_for_every_terminal_dilation_above_one=str(gap))
    (out/'proof-data-for-the-embedded-reach-gauged-moved-terminal-family.json').write_text(json.dumps(ans));print('whole-world-transfer-and-all-expanding-terminal-marks',ans,flush=True)
if __name__=='__main__':main()
