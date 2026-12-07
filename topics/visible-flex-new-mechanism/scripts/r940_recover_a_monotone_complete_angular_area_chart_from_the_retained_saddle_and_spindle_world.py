"""Register the full retained spherical carrier and both true positive polar open sets in one global coordinate system."""
import ast
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
bank=Path(sys.argv[3])
new=np.load(next(bank.rglob(cfg['registered_whole_filename'])))
old=np.load(next(bank.rglob('complete-nonconstant-strong-arc-carrier-with-unchanged-large-circular-seat.npz')))
whole=new['world_six_global_rows'];middle=(len(whole)-1)//2;upper=whole[middle:]
hard=new['hard_region'][middle:];ang_s=new['material_s'];P=float(new['period']);sigma=2*np.pi/P
m,n=upper.shape[:2];ds=P/n;Wc=float(new['negative_full_width'])
R=float(new['spindle_R']);caphalf=float(new['whole_positive_intrinsic_geodesic_radius'])
pc=2*R*np.tan(caphalf/(2*R))
env={'np':np}
for node in ast.parse(Path(cfg['seat_source']).read_text()).body:
    if isinstance(node,(ast.ClassDef,ast.FunctionDef)) and node.name in {'Jet','asjet','select','smoothstep'}:
        exec(compile(ast.Module([node],type_ignores=[]),cfg['seat_source'],'exec'),env)
Jet=env['Jet'];step=env['smoothstep']
def encode(axes):
    return np.stack([np.stack(np.broadcast_arrays(*[v.c[k] for v in axes]),axis=-1) for k in range(6)],axis=-2)
def asj(j):return Jet(*np.moveaxis(j,-1,0))
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(x,y):return np.einsum('...i,...i->...',x,y)
def primitives(z):
    # Periodic composite trapezoidal integration. For the true positive h
    # every angular increment is strictly positive, including the narrow seats.
    cell=.5*ds*(z+np.roll(z,-1,axis=1))
    return np.c_[np.zeros(len(z)),np.cumsum(cell[:,:-1],axis=1)]
Xs=upper[:,:,1];Xv=upper[:,:,2];Xss=upper[:,:,3];Xsv=upper[:,:,4];Xvv=upper[:,:,5]
h=norm(Xs);T=Xs/h[:,:,None];hs=dot(T,Xss);hv=dot(T,Xsv);Ts=(Xss-T*hs[:,:,None])/h[:,:,None]
D=np.cross(Xs,Xv);j=norm(D);ju=dot(D/j[:,:,None],np.cross(Xsv,Xv)+np.cross(Xs,Xvv))
per=P*h.mean(axis=1);dp=P*hv.mean(axis=1)
vvterm=(dot(Xsv,Xsv)-hv*hv)/h-dot(Ts,Xvv)
ddp=P*vvterm.mean(axis=1)
I=primitives(h);Iv=primitives(hv);e=dot(T,Xvv)
Ivv=primitives(vvterm)+e-e[:,:1]
angle=2*np.pi*I/per[:,None]
av=2*np.pi*Iv/per[:,None]-angle*(dp/per)[:,None]
avv=(2*np.pi*Ivv/per[:,None]-2*av*(dp/per)[:,None]-angle*(ddp/per)[:,None])
phi=Jet(angle,2*np.pi*h/per[:,None],av,2*np.pi*hs/per[:,None],
        2*np.pi*(hv-h*(dp/per)[:,None])/per[:,None],avv)
area=P*j.mean(axis=1);da=P*ju.mean(axis=1)
tv=2*np.pi*area/per**2;tvv=2*np.pi*(da-2*area*dp/per)/per**2
wall=new['upper_wall_y'];side=new['upper_core_height'];top=new['top_inward_radius_coordinate']
i0=len(wall);i1=i0+len(side);param=[wall,side,top];node=[0,i0,i1,m]
tvalue=np.zeros(m)
for i,(a,b,coord) in enumerate(zip(node[:-1],node[1:],param)):
    assert len(coord)==b-a and np.all(np.diff(coord)>0)
    interp=CubicHermiteSpline(coord,tv[a:b],tvv[a:b]);anti=interp.antiderivative()
    if i==0:base=0.
    elif i==1:
        # The end of the old vertical wall and the start of its upright core chart meet on the same straight cylinder.
        base=tvalue[a-1]+sigma*(coord[0]-wall[-1])
    else:
        # x0-t is the common rounded x-coordinate of the old top chart. It starts at t=0.
        base=tvalue[a-1]+anti(coord[0])-anti(0.)
    tvalue[a:b]=base+anti(coord)-anti(coord[0])
# On both hard open sets identify the constants using only the geometric integration and analytic charts.
def ode(v,y):
    J,j,t=y;return [j,(.12*v)**2*J,sigma/J]
jsol=solve_ivp(ode,[0.,Wc+.001],[1.,0.,sigma*1.08],method='DOP853',atol=1e-14,rtol=2.3e-14,dense_output=True).sol
etac=float(jsol(Wc)[2]);ix=np.rint(new['fractional_original_row'][middle:]).astype(int)
toprows=np.flatnonzero(hard[:,0]==3)
raw=old['world_six_global_rows'][ix[toprows]]
rawrho=np.hypot(raw[:,0,0,0],raw[:,0,0,2])
if not len(toprows):raise ValueError('positive-cap core unresolved')
# Use the first two hard rows to anchor the modulus. Uniform log(rho) integration near zero is unnecessary.
c0=rawrho[0]*np.exp(tvalue[toprows[0]]);etap=np.log(c0/pc)
assert etap>etac+.08
trueff=np.abs(np.log(rawrho[:min(12,len(rawrho))]/c0)+tvalue[toprows[:12]])
print('whole conformal modulus from actual spatial sections',c0,'range lower',pc*np.exp(etac),
      'shoulder/pole rim latitudes',etac,etap,'independent first polar rows',trueff.max(),flush=True)
# The analytic area/perimeter coordinate diverges as log(1/rho) in the regular polar disk.
tvalue[toprows]=np.log(c0/rawrho)
# Repair the numerical arc integral on the analytically known lower cylinder/shoulder.
hr=np.flatnonzero(np.isin(hard[:,0],[1,2]))
v=np.maximum(0.,wall[hr]-1.08);J,Jprime,E=jsol(v);E=np.where(wall[hr]<=1.08,sigma*wall[hr],E)
hgap=abs(tvalue[hr]-E).max();tvalue[hr]=E;tv[hr]=sigma/J;tvv[hr]=-sigma*Jprime/J**2
eta=Jet(tvalue[:,None],0,tv[:,None],0,0,tvv[:,None])
si=1/np.cosh(eta.v);z=np.tanh(eta.v)
sine=eta.unary(si,-si*z,si*(2*z*z-1));zj=eta.unary(z,si*si,-2*si*si*z)
Q=encode([sine*phi.cos(),zj,sine*phi.sin()])
es=(2*np.pi/P)*ang_s[None,:];phard=Jet(es,sigma)
ew=Jet(E[:,None],0.,(sigma/J)[:,None],0.,0.,(-sigma*Jprime/J**2)[:,None])
zz=np.tanh(ew.v);dd=1/np.cosh(ew.v)
sh=ew.unary(dd,-dd*zz,dd*(2*zz**2-1));th=ew.unary(zz,dd**2,-2*dd**2*zz)
qhard=encode([sh*phard.cos(),th,sh*phard.sin()]);hQerror=norm(Q[hr]-qhard).max(axis=(0,1));Q[hr]=qhard
def polar(XX,ZZ):
    radius2=XX*XX+ZZ*ZZ
    den=c0*c0+radius2
    return encode([2*c0*XX/den,(c0*c0-radius2)/den,2*c0*ZZ/den])
xi=np.stack([raw[:,:,:,0],raw[:,:,:,2]],axis=-1)
qp=polar(asj(xi[:,:,:,0]),asj(xi[:,:,:,1]));pQerror=norm(Q[toprows]-qp).max(axis=(0,1));Q[toprows]=qp
qtop=polar(Jet(0,0,1),Jet(0,1,0));qbottom=polar(Jet(0,1,0),Jet(0,0,1))*[1,-1,1]
qpoles=np.array([qbottom,qtop])
# C2 freedom is exactly zero on both prescribed regions. Blend widths are in the common sphere latitude.
eps=min(.18,(etap-etac)/3.)
mask=step((eta-etac)/eps)*step((etap-eta)/eps)
ma=np.array([np.broadcast_to(v,(m,1))[:,0] for v in mask.c]).T.copy();ma[toprows]=0;ma[hr]=0
tang=Q[:,:,1:3];G=tang@tang.swapaxes(-1,-2)
Wt=upper[:,:,1:3];metric=Wt@Wt.swapaxes(-1,-2)
lam=per**2/(4*np.pi**2)*(np.cosh(tvalue))**2
lam[hr]=J**2/(sigma**2*(1-np.tanh(E)**2))
lam[toprows]=c0**2/(1+np.tanh(tvalue[toprows])+c0**2*(1-np.tanh(tvalue[toprows]))/(4*R**2))**2
etarget=G*lam[:,None,None,None]
Li=np.linalg.inv(np.linalg.cholesky(etarget))
relative=np.linalg.eigvalsh(Li@metric@Li.swapaxes(-1,-2))
shear=dot(Xv,T)-per[:,None]*av/(2*np.pi)
spread=j/h-(area/per)[:,None]
orth=(Xv-dot(Xv,T)[:,:,None]*T)/(j/h)[:,:,None]
kg=dot(orth,Xss)/h**2
bavg=area/per
kgflux=(j/h)*kg
fluxmean=P*(h*kgflux).mean(axis=1)/per
scont=primitives(h*(kgflux-fluxmean[:,None]))
pfield=shear/bavg[:,None];rfield=(j/h)/bavg[:,None]
lineig=np.abs(np.log(rfield))+np.arccosh(np.maximum(1.,(1+pfield*pfield+rfield*rfield)/(2*rfield)))
rawratio=etarget[:,:,0,0]/metric[:,:,0,0]
# Six-jet orientations use the same two physical material charts as the world archive.
full=np.r_[Q[:0:-1]*[1,-1,1],Q];full[:m-1,:,[2,4],:]*=-1
maskall=np.r_[ma[:0:-1]*[1,1,-1,1,-1,1],ma]
qxyz=np.r_[full[:,:,0].reshape(-1,3),qpoles[:,0]]
faces=new['F'];triangle=qxyz[faces]
areas=dot(np.cross(triangle[:,1]-triangle[:,0],triangle[:,2]-triangle[:,0]),triangle.sum(axis=1))
orientation=np.sign(np.median(areas));area_min=(orientation*areas).min()
diagnosis=dict(nverts=len(qxyz),triangles=len(faces),faces_with_wrong_orientation=int(np.sum(orientation*areas<=0)),
               face_oriented_min=float(area_min),angular_min_step=float(np.min(np.diff(np.c_[angle,np.ones(m)*2*np.pi]))),
               e0=float(etac),e1=float(etap),c=float(c0),supported_soft_width=float(eps),
               shoulder_eta_quadrature_error=float(hgap),sphere_sq_error=float(np.max(abs(dot(qxyz,qxyz)-1))),
               hard_shoulder_eigen_error=float(np.abs(relative[hr]-1).max()),hard_cap_eigen_error=float(np.abs(relative[toprows]-1).max()),
               whole_min_eigen=float(relative.min()),whole_max_eigen=float(relative.max()),whole_ss_relative_error=float(abs(rawratio-1).max()),
               hold_shear=float(abs(shear).max()),hold_normal_sweep_spread=float(abs(spread).max()),
               maximal_log_eigen=float(np.abs(np.log(relative)).max()),closed_formula_peak=float(lineig.max()),
               curvature_first_variation_residual=float(abs(scont+dot(Xv[:,0],T[:,0])[:,None]-shear).max()),
               curvature_speed_flux_peak=float(abs(kgflux-fluxmean[:,None]).max()))
# The vertical-segment projection kernel tests every normal parallel simultaneously.
rtest=cfg.get('candidate_radius',.942)
PN=new['world_normal'][middle:]
CP=upper[:,:,0]-rtest*PN
segment_half=np.linspace(2.8,3.44,129)
ph=dot(CP[:,:,[0,2]],PN[:,:,[0,2]])
heights=CP[:,:,1];ny=PN[:,:,1]
best=None; values=[]
for seg in segment_half:
    S=ph+ny*(heights-np.clip(heights,-seg,seg))
    combined=min(S.min(),float(new['physical_top_height'])-rtest-seg)
    values.append(combined)
    if best is None or combined>best[0]:
        ii=np.unravel_index(np.argmin(S),S.shape)
        best=(float(combined),float(seg),[int(ii[0]),int(ii[1])])
# Material-row cylinder interpolation has no orientation ambiguity from short
# spherical chords. Every soft rectangle has increasing t on its radial sides
# and positive delta-angle on each of its circular edges.
angular_period=np.diff(np.c_[angle,np.broadcast_to(2*np.pi,(m,1))],axis=1)
radial_step=np.diff(tvalue)
diagnosis['minimum_intrinsic_loglatitude_increment']=float(radial_step.min())
diagnosis['negative_or_zero_intrinsic_meridional_steps']=int((radial_step<=0).sum())
diagnosis['negative_or_zero_intrinsic_angular_steps']=int((angular_period<=0).sum())
diagnosis['intrinsic_cylinder_face_orientation_min']=float(min((radial_step[:,None]*angular_period[:-1]).min(),(radial_step[:,None]*angular_period[1:]).min()))
diagnosis['best_capsule_support_minimum'],diagnosis['best_capsule_half_length'],diagnosis['weakest_capsule_support_row_angle']=best
print('complete capsule support',best,'r',rtest,flush=True)
print('registered full 3D fields, intrinsic shear and hard charts',json.dumps(diagnosis),'shoulder comparison',hQerror.tolist(),'polar comparison',pQerror.tolist(),flush=True)
np.savez_compressed(out/'positive-angular-area-chart-with-both-exact-hard-cores-and-the-complete-soft-mask.npz',
     Q_six_global_rows=full,Q_vertex=qxyz,Q_pole_six=qpoles,soft_mask_six_global_rows=maskall,soft_mask_pole_six=np.zeros((2,6)),
     hard_region=new['hard_region'],material_s=ang_s,upper_radial_coordinates_wall=wall,upper_radial_coordinates_side=side,upper_radial_coordinates_top=top,
     pole_stereographic_xi_1_and_2_six_upper_rows=xi,upper_xi_row_ids=toprows,
     regular_xi_pole_six=np.array([[[0,0],[1,0],[0,1],[0,0],[0,0],[0,0]],[[0,0],[0,1],[1,0],[0,0],[0,0],[0,0]]]),
     averaged_density_upper=lam,t_upper=tvalue,t_v_upper=tv,t_vv_upper=tvv,angular_circumference_upper=per,
     hard_negative_upper_row_ids=hr,hard_J_Jprime_isothermal_t=np.c_[J,Jprime,E],cap_R=R,cap_plane_radius=pc,modulus_c=c0,
     capsule_test_half_lengths=segment_half,capsule_test_minima=np.array(values),capsule_test_radius=rtest,
     upper_raw_metric_eigenvalues=relative,tangential_shear_discrepancy=shear,meridian_speed_discrepancy=spread,
     material_geodesic_curvature=kg,full_normal_sweep=j/h,exact_shear_p=pfield,exact_speed_ratio=rfield,
     maximum_absolute_log_eigenvalue=lineig,weighted_geodesic_curvature_flux=kgflux,integrated_shear_from_curvature=scont,
     true_material_angular_lift_upper=angle,positive_cylindrical_angular_steps=angular_period,material_meridional_steps=radial_step,new_world_parent_artifact=cfg['complete_world_artifact'],diagnosis=json.dumps(diagnosis))
