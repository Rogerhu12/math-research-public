"""On an analytic elliptical cylinder, verify the sparse contact columns, virtual works, common natural metric, complete allowed tangent and direct waist widths."""
import sys
from types import ModuleType,SimpleNamespace
import numpy as np
from q151_ritz import Basis,Ritz,HALF
from free_shell_4f20805d import Field,FreeShell
from contact_material_footprint_ritz_4f20805d import Footprints
from contact_footprint_shell_embedding_4f20805d import augmented_contact
from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
from contact_held_material_equator_4f20805d import ring_measure
from contact_waist_4f20805d import Band
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from scipy.linalg import block_diag
import json
# Only unrelated, unused source-data and geometry/cache imports are isolated for this synthetic cylinder.
for module,attrs in [('amplitude_radial_equilibrium_4f20805d',['RadialRule','digest']),('contact_compact_backend_4f20805d',['FourierFields','HybridBasis']),('contact_readback_4f20805d',['quadrature']),('contact_dense_seed_residual_4f20805d',['elastic','matrix'])]:
    mod=ModuleType(module)
    for a in attrs:setattr(mod,a,None)
    sys.modules[module]=mod
from contact_footprint_source_tangent_4f20805d import FootprintStream
from q151_ritz import forms

def field(chart,q,u,side):
    assert chart=='shoulder';q=np.asarray(q);u=np.asarray(u);nr,nt=len(q),len(u)
    g=SimpleNamespace(q=q,u=u,polar=np.pi/2-side*np.pi*q/(2*HALF),polq=np.full_like(q,-side*np.pi/(2*HALF)),polqq=np.zeros_like(q),side=np.full(len(q),side),dq=-np.ones(nr))
    g.y0=y=np.zeros((6,nr,nt,3))
    y[0,:,:,0]=50*np.cos(u);y[0,:,:,1]=40*np.sin(u);y[0,:,:,2]=side*50*q[:,None]
    y[1,:,:,2]=side*50;y[2,:,:,0]=-50*np.sin(u);y[2,:,:,1]=40*np.cos(u)
    y[5,:,:,0]=-50*np.cos(u);y[5,:,:,1]=-40*np.sin(u)
    B=Basis(g,(np.ones(nr),np.zeros(nr),np.zeros(nr)),3,2)
    for i in range(15):
        amp=np.zeros_like(y);a=i%3;m=i//3+1
        amp[0,:,:,a]=.1*np.cos(m*u);amp[2,:,:,a]=-.1*m*np.sin(m*u);amp[5,:,:,a]=-.1*m*m*np.cos(m*u)
        B.extra.append(amp)
    f=Field();f.grid=g;f.basis=B;f.size=B.size+len(B.extra);return f
sh=FreeShell.__new__(FreeShell);sh.sample=field;sh.h=.6;sh.Cm=450;sh.Cb=15;sh.s=Ritz.__new__(Ritz);sh.K=3;sh.M=2
q=np.linspace(.001,.15,20);w=np.full(len(q),.15/len(q));u=2*np.pi*np.arange(64)/64
f=field('shoulder',q,u,1);sh.basis=f.basis;sh.size=f.size;sh.grid=f.grid
patches=[dict(label=label,area_mm2=2.2,pressure_peak_material=dict(chart='shoulder',q=.01,u=th,side=-1)) for label,th in [('plus',0.),('minus',np.pi)]]
foot=Footprints.from_pressure(sh,patches,(18.,))
rs=np.random.default_rng(15180)
x=.0004*rs.normal(size=sh.size);direction=rs.normal(size=foot.size);direction/=np.linalg.norm(direction)
rule=SimpleNamespace(axes={'shoulder':(q,w),'cap':(np.array([]),np.array([]))})
a,H,Wloc,meta=shell_terms(sh,x,foot,rule,64,direction)
assert max(abs(k-meta['source_action_Nmm']) for k in meta['central_shell_action_Nmm'])<2.e-6
ring=ring_measure(sh,np.zeros_like(x),.3,(64,128))
ellipse=ring['levels']['128']['1'];assert abs(ellipse['caliper_min_mm']-80)<1.e-10 and abs(ellipse['caliper_max_mm']-100)<1.e-10
b=Band(f,-1,np.ones((len(q),len(u))))
b0=SimpleNamespace(bands=[b],shell=sh)
shaug=SimpleNamespace(size=sh.size+36);cp=augmented_contact(b0,shaug,foot)
J=foot.cartesian_columns('shoulder',q[:,None],u[None,:],1)
xc=rs.normal(size=51);aa=[]
for j in range(3):
    dense=np.concatenate([b.extra[j],J[j]],axis=-1)
    ri=rs.integers(0,len(q),200);ui=rs.integers(0,len(u),200)
    aa+=[float(np.max(abs(cp.bands[0].extra[j][ri,ui]-dense[ri,ui]))),float(np.max(abs(cp.bands[0].extra[j]@xc-dense@xc)))]
assert max(aa)<2.e-11
from contact_waist_4f20805d import Contact
base=Contact.__new__(Contact);base.bands=[b];base.shell=sh;base.radius=10.;base.rest_centers=np.array([[59.4,0.,0.],[-59.4,0.,0.]])
shaug.h=sh.h;join=augmented_contact(base,shaug,foot);d=np.zeros(2);theta=0.;kp=128.
gc,meta_c=contact_terms(base,x,theta,d,SimpleNamespace(penalty=kp),foot)
add=np.r_[x,np.zeros(36)];combined=join.value(add,theta,d,kp);dx=np.r_[np.zeros(len(x)),direction]
work=gc@direction;assert np.max(abs(combined[1][len(x):]-gc))<2.e-9
fd=[(join.value(add+h*dx,theta,d,kp)[0]-join.value(add-h*dx,theta,d,kp)[0])/(2*h) for h in (1.e-4,5.e-5)]
assert abs(fd[-1]-work)<1.e-6
# Natural old block with its semidefinite rigid directions excluded by the chosen synthetic coordinates.
sh.s.a,sh.s.b,_,jac=forms(f.grid.y0);sh.s.detai=1./jac**2
sh.s.ai=(sh.s.a[2]*sh.s.detai,-sh.s.a[1]*sh.s.detai,sh.s.a[0]*sh.s.detai)
sh.s.weights=jac*w[:,None]*(2*np.pi/len(u))
H0=cartesian_tangent(sh,np.zeros(sh.size));ev,vec=np.linalg.eigh((H0+H0.T)/2)
sel=ev>1.e-7*ev[-1];oldW=vec[:,sel]/np.sqrt(ev[sel])
from contact_footprint_reference_metric_4f20805d import native_metric
loc,coupling,cert=native_metric(sh,foot,H0,oldW,H,Wloc)
assert cert['joint_native_metric_resolved'],cert
assert np.max(abs(coupling))>1.e-8
s=FootprintStream.__new__(FootprintStream);s.foot=foot;s.old=sh;s.u=u;s.old_map=oldW;s.local_map=loc;s.coupling=coupling;s.old_shift=oldW@coupling;s.size=sh.size+36;s.en=None
s.rule={'kind':'source','order':5};s.schedule=[('shoulder',si,q[l:l+4],w[l:l+4]) for si in (1,-1) for l in range(0,len(q),4)]
s.guard=lambda:None;s.dir=None;s.limit=0;s.calibrated=set();events=[];s.record=events.append;s.temp=None
def sampledata(i,chart,si,qs):
    f=field(chart,qs,u,si);return dict(y0=f.grid.y0,B=np.stack(f.basis.B),H=np.stack(f.basis.H),extra=np.stack(f.basis.extra))
s._data=sampledata
v=np.r_[x,rs.normal(size=36)*.0001];W=block_diag(oldW,loc);W[:sh.size,oldW.shape[1]:]=-oldW@coupling
h,err=s.tangent(v,W);ref=sum(cartesian_tangent(s.explicit_block(i)[0],v) for i in range(len(s.schedule)))
ref=W.T@ref@W;rel=np.linalg.norm(h-ref)/np.linalg.norm(ref);assert rel<2.e-8
assert any(v['status']=='complete' for v in events) and not any('reject' in v['status'] for v in events)
print(json.dumps(dict(analytic_synthetic_only=True,complete_allowed=len(h),bulk=sh.size,added=36,compact_natural_eigenvalue_range=meta['natural_eigenvalue_range'],directional_shell_work=meta['source_action_Nmm'],halfsteps=meta['central_shell_action_Nmm'],sparse_contact_column_max_abs=max(aa),whole_tangent_relative_Frobenius=rel,whole_HVP_relative=err,fitted_ellipse_calipers=[ellipse['caliper_min_mm'],ellipse['caliper_max_mm']],contact_centered=fd,direct_contact_action=work,active_contact_nodes=meta_c['material_nodes'],native_metric=cert,moment_statuses=[z['status'] for z in events]),indent=2))
