"""Common-shoulder Gram from directional projections of actual Fourier/Hermite controls."""
import json,sys
from pathlib import Path
import numpy as np
from r940_prepare_exact_binary_meridian_coefficients_and_interval_angular_tables_for_the_changed_elliptic_sphere import I,radjet
from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Developed
def run():
    data=np.load(sys.argv[1]);table=sys.argv[2];out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    g=Developed(data['meridian_arclength'],data['angle'],data['position_radial_jet'])
    sh,end=radjet(g);Rlo,Rhi=3.36,4.69;kap=1/(1.04+.60**2/3.65)
    # Binary matrix assembly and products are enclosed by conservative absolute-cost bounds.
    n=len(g.wave);a=np.fromfile(table).reshape(-1,3+2*n,2)
    du=float(a[:,0,1].max());t0=a[:,1, :];t1=a[:,2,:]
    A=a[:,3:,:].reshape(-1,n,2,2);delta=np.max(A[:,:,:,1]-A[:,:,:,0],axis=0)
    triglo=A[:,:,:,0].reshape(len(a),-1)
    weights=np.full(n,2.);weights[[0,-1]]=1.
    # Controls of delta_l (first index group) and delta_u (second).
    groups=[[],[]];radial=.08
    for j,(p,q) in enumerate(zip(g.l[:-1],g.l[1:])):
        if p>=radial:break
        h=I(float(q))-I(float(p))
        f=[I(np.stack([v.real,v.imag],axis=-1)) for v in (g.F[j,0],g.F[j,1],g.F[j,2],g.F[j+1,0],g.F[j+1,1],g.F[j+1,2])]
        v,d,k,V,D,K=f
        b=[v,v+h*d/5,v+2*h*d/5+h*h*k/20,V-2*h*D/5+h*h*K/20,V-h*D/5,V]
        for c in [(x-y)*5/h for x,y in zip(b[1:],b[:-1])]:groups[0].append(c)
        for c in b:
            # i n times each complex Fourier coefficient.
            lo=np.stack([-c.b[...,1],c.a[...,0]],axis=-1)
            hi=np.stack([-c.a[...,1],c.b[...,0]],axis=-1)
            groups[1].append(I(lo,hi)*g.wave[:,None,None])
    mag=[]
    for m,co in enumerate(groups):
        centers=[];errors=[]
        for c in co:
            ca=c.a[:,[0,2],:].transpose(0,2,1)*weights[:,None,None]
            cb=c.b[:,[0,2],:].transpose(0,2,1)*weights[:,None,None]
            ca=ca.reshape(2*n,2);cb=cb.reshape(2*n,2)
            bnd=np.maximum(abs(ca),abs(cb))
            er=((cb-ca)+(delta.reshape(-1,1)+4e-12)*bnd).sum(axis=0)*(1+4e-12)+1e-24
            centers.append(ca);errors.append(er)
        # One matrix multiply for all Fourier controls, including every angular quadrant.
        centers=np.stack(centers,axis=1);err=np.stack(errors)
        vals=(triglo@centers.reshape(2*n,-1)).reshape(len(a),-1,2)
        maxproj=0.
        for lo in range(0,len(co),14):
            vv=vals[:,lo:lo+14];ee=err[lo:lo+14]
            vp=t0[:,0,None]*vv[:,:,0]+t1[:,0,None]*vv[:,:,1]
            qe=(t0[:,1]-t0[:,0])[:,None]*abs(vv[:,:,0])+(t1[:,1]-t1[:,0])[:,None]*abs(vv[:,:,1])
            maxproj=max(maxproj,float(np.max(abs(vp)+qe+ee.sum(axis=1)[None,:])))
        d0=sh[1,0] if m==0 else sh[0,1];d1=sh[1,1] if m==0 else sh[0,2]
        lips=Rhi*kap*np.linalg.norm(d0)+np.linalg.norm(d1)
        mag.append((maxproj+du*lips)*(1+1e-10)+1e-15)
    er=2*sh[1,0,1]+np.linalg.norm(sh[1,0])**2
    mixed=mag[0]+(sh[0,1,1]+np.linalg.norm(sh[1,0])*np.linalg.norm(sh[0,1]))/Rlo
    angular=2*mag[1]/Rlo+np.linalg.norm(sh[0,1])**2/Rlo**2+.12**2*.081**4/6
    peak=max(er+mixed,angular+mixed)*(1+1e-10)+1e-14
    ans=dict(max_material_angle_step=du,angular_T_dot_delta_l=mag[0],angular_T_dot_delta_u=mag[1],relative_LL=er,
             relative_LU=mixed,relative_UU=angular,whole_two_by_two_relative_error=peak,pass_one_ppm=bool(peak<=1e-6))
    (out/'shoulder-gram.json').write_text(json.dumps(ans,indent=2));print('ACTUAL_FULL_ELLIPTIC_SHOULDER_GRAM',json.dumps(ans),flush=True)
if __name__=='__main__':run()
