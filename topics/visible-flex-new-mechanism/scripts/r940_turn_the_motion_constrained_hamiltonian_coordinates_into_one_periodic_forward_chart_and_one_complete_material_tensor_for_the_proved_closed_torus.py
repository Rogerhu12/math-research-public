"""Define one forward material chart on every true world knot, fit one common positive tensor, and reevaluate both endpoint motions."""
from pathlib import Path
import json
import hashlib
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
import center
import area_coords as ac
import area_shear as sh
from joint_all import signed_witness

times=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6])
def coeff(values,n,m):
    x=values.reshape(n,m,-1)
    return np.stack([spline_filter(x[:,:,i],order=5,mode='grid-wrap') for i in range(x.shape[-1])],axis=-1)
def lift(w,C,t,x,base,small,weights,material):
    u=base.jets(w.controls(t)[1])[:,0]+x
    cc=(E.hats(t)@C)[240:].reshape(8,10,2)
    y=u.copy()
    for _ in range(17):
        z=u-E.Basis(y,8,10,0).jets(cc)[:,0]
        mx=abs(z-y).max();y=z
        if mx<3e-13:break
    if mx>1e-10:raise ArithmeticError('true small material inverse '+str(mx))
    a=sh.forward(material,y,0)
    for j in range(3,-1,-1):
        k=j%2;f,_,_=sh.trig(a[:,1-k]);a[:,k]-=f@weights[j]
    return a
def interpolate(c,t):
    j=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2)
    f=(t-times[j])/(times[j+1]-times[j])
    return c[j]+f*(c[j+1]-c[j])
def inverse(c,z):
    x=z.copy()
    for j in range(27):
        jets=E.Basis(x,81,73,1).jets(c);r=x+jets[:,0,:2]-z
        err=np.max(abs(r),axis=1)
        if max(err)<4e-12:break
        J=np.eye(2)+jets[:,1:3,:2].swapaxes(1,2);step=np.linalg.solve(J,r[...,None])[...,0]
        left=err>1e-12
        for h in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            ii=np.flatnonzero(left)
            if not len(ii):break
            y=x[ii]-h*step[ii];rr=y+E.Basis(y,81,73,0).jets(c)[:,0,:2]-z[ii]
            ok=abs(rr).max(1)<err[ii];x[ii[ok]]=y[ok];left[ii[ok]]=False
        if left.any():raise ArithmeticError('global physical material chart inversion stalled '+str(max(err)))
    else:raise ArithmeticError('global physical material chart inversion did not meet tolerance')
    return x,np.eye(2)+jets[:,1:3,:2].swapaxes(1,2)
def registered(w,C,t,K,z,s):
    x,J=inverse(interpolate(K,t),z);raw=E.Basis(x,81,73,1).jets(w.controls(t)[0])+E.Basis(x,8,10,1).jets((E.hats(t)@C)[:240].reshape(8,10,3))
    T=s*np.linalg.inv(J).swapaxes(1,2)@raw[:,1:3]
    return s*raw[:,0],T@T.swapaxes(1,2),float(np.linalg.det(J).min())
def safe_common(target,n,m):
    v=target.reshape(n,m,2,2)[:,:,[0,0,1],[0,1,1]]
    c=coeff(v,n,m)
    for mix in (1.,.95,.85,.7,.5,.25,0.):
        h=mix*c+(1-mix)*v
        low=np.linalg.eigvalsh(h[:,:,[0,1,1,2]].reshape(-1,2,2))[:,0].min()
        if low>.01:return h,mix,float(low)
    raise ArithmeticError('positive shared spline')
def rawarea(w,C,t,g):
    T=w.at_grid(t,g)[:,1:3]+g.small.jets((E.hats(t)@C)[:240].reshape(8,10,3))[:,1:3]
    return np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    controls=np.load(p/'whole-signed-macro-constrained-area-shear.npz')['control'].reshape(6,4,sh.nc)
    raw=ac.asgrid(81,73,0.);basis=E.Basis(raw,81,73,0);K=[];validation=[]
    for t in times:
        obj=ac.Material(w,C,t,159,167);weights=np.einsum('k,kij->ij',sh.hats(t)[1:],controls)
        y=lift(w,C,t,raw,basis,None,weights,obj)
        displacement=np.column_stack((y-raw,np.zeros(len(raw))))
        K.append(coeff(displacement,81,73))
    K=np.stack(K);K.astype('<f8').tofile(o/'complete-forward-area-shear-material-charts.bin')
    name='complete-forward-area-shear-material-charts.bin'
    z=ac.asgrid(81,73,0.);trial=ac.asgrid(41,47,.267);g=E.grid(151,159,.0);A0=rawarea(w,C,0.,g)
    data=[];jmin=1e3;shape_error=0.
    for j,t in enumerate(times):
        scale=np.sqrt(A0/rawarea(w,C,t,g));_,m,d=registered(w,C,t,K,z,scale);data.append(m);jmin=min(jmin,d)
        if j%12==0:
            f=E.Basis(trial,81,73,0);a=trial+f.jets(K[j])[:,0,:2]
            original=lift(w,C,t,trial,f,None,np.einsum('k,kij->ij',sh.hats(t)[1:],controls),ac.Material(w,C,t,159,167))
            shape_error=max(shape_error,float(abs(a-original).max()))
    data=np.stack(data,axis=1)
    h=[];ub=lb=0.
    for j in range(0,len(data),80):
        target,v=center.solve(data[j:j+80],stages=((24.,.012),(96.,.0025),(450.,.0005),(1400.,.00015)))
        ub=max(ub,max(v['log_upper']));lb=max(lb,max(v['unrestricted_log_lower']))
        h.extend(np.cosh(v['log_upper'])[:,None,None]*target)
    net,mix,cl=safe_common(np.array(h),81,73);net.astype('<f8').tofile(o/'static-positive-tensor-in-the-forward-area-shear-chart.bin')
    z=ac.asgrid(49,57,.283);sample=E.Basis(z,81,73,0).jets(net)[:,0];Q=np.linalg.inv(np.linalg.cholesky(sample[:,[0,1,1,2]].reshape(-1,2,2)))
    hi=0.;lo=10.;deterr=0.;position0=position1=None
    heldtimes=np.unique(np.r_[times,(times[1:]+times[:-1])/2])
    for t in heldtimes:
        s=np.sqrt(A0/rawarea(w,C,t,g));X,M,d=registered(w,C,t,K,z,s);jmin=min(jmin,d)
        a=np.linalg.eigvalsh(Q@M@Q.swapaxes(1,2));hi=max(hi,a.max());lo=min(lo,a.min());deterr=max(deterr,max(abs(np.sqrt(np.linalg.det(M))/A0-1)))
        if t==0:position0=X
        if t==1:position1=X
    witnesses=[signed_witness(position0,position1,k) for k in (1,-1)]
    report=dict(times=times.tolist(),material_shape=[49,57,.283],witnesses=witnesses,macro_over_upper=[a['lower']/2.66478 for a in witnesses],
                sampled_minimum_chart_det=jmin,interpolation_on_original_knots_error=shape_error,common_convex_blend=mix,
                minimum_common_coefficient=cl,fit_free_center=[float(np.tanh(lb)),float(np.tanh(ub))],independent_eigenvalue_range=[lo,hi],
                material_area_error=deterr,initial_area=A0,sha={n:hashlib.sha256((o/n).read_bytes()).hexdigest() for n in (name,'static-positive-tensor-in-the-forward-area-shear-chart.bin')})
    (o/'one-forward-registered-torus-and-one-explicit-common-tensor.json').write_text(json.dumps(report,indent=1))
    print('actual single forward area-shear chart and full global tensor', {k:v for k,v in report.items() if k not in ('times','witnesses')},flush=True)
if __name__=='__main__':main()
