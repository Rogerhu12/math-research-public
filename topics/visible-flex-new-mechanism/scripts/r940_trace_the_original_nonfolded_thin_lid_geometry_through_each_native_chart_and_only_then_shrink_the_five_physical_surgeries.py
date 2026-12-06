"""Compare the actual original Cartesian donors, their reparametrizations, and finite surgery images."""
from pathlib import Path
import sys,json
import numpy as np
from sewn_native import floor,base,J
from finite_seams import FiniteLobe
from ribbon import forms
def at(y):return forms(y)
def summary(y):
    g,n,area,k,_=at(y);sv=np.linalg.svd(y[:,1:3],compute_uv=False);m=int(np.argmax(abs(k))//2)
    return [float(abs(k).max()),float(area.min()),float(sv[:,-1].min()),m,y[m,0].tolist()]
def rechart(w,i,x,u):
    z=J.var(x,1);j=J.var(u,2);gate=base.compose(z,lambda xx:(*w.weight(xx,i),0.))
    v=j+w.wave(j,i,1)*gate;p=z+(w.wave(v,i,0)-1)*gate
    return p.a[0],v.a[0],p.a[1]*v.a[2]-p.a[2]*v.a[1]
def compare_direct(w):
    c=w.c;u=2*np.pi*(np.arange(47)+.269)/47
    v=np.array([.0,.0337,.204,.6581,1.])
    m=floor.FloorModel(c,np.array([c['rho']]),u,0,False);fl=m.field(np.empty(0));ds=floor.side_parts(m,fl,v)
    ratio=lambda a,b:float(np.max(abs(a-b)/(1+abs(b))))
    rec=[]
    for i,e in enumerate(ds,1):
        x,a=np.meshgrid(v*w.W[i],u,indexing='ij');raw=w.raw(i,x.ravel(),a.ravel())
        truth=e['j'].transpose(1,0,2).copy()
        truth[:,[1,4]]/=w.W[i];truth[:,3]/=w.W[i]**2
        N=at(raw)[1];N0=e['N'];ks=np.sort(abs(at(raw)[3]),axis=1);k0=np.sort(abs(e['k']),axis=1)
        rec.append([i,ratio(raw[:,0],truth[:,0]),ratio(raw,truth),float(np.max(1-abs((N*N0).sum(1)))),ratio(ks,k0),summary(raw)[:3]])
    xx,uu=np.meshgrid(np.array([0.,.015403217063838,.027,.3,.9,.95])*w.W[4],u,indexing='ij')
    raw=w.raw(4,xx.ravel(),uu.ravel());p=c['rho']+(w.ps-c['rho'])*xx[:,0]/w.W[4]
    m=floor.FloorModel(c,p,u,0,False);e=m.field(np.empty(0));truth=e['j'].transpose(1,0,2).copy()
    rate=(w.ps-c['rho'])/w.W[4];truth[:,[1,4]]*=rate;truth[:,3]*=rate**2
    rec.append([4,ratio(raw[:,0],truth[:,0]),ratio(raw,truth),float(np.max(1-abs((at(raw)[1]*e['N']).sum(1)))),ratio(np.sort(abs(at(raw)[3]),axis=1),np.sort(abs(e['k']),axis=1)),summary(raw)[:3]])
    return rec
def main(config,out):
    out.mkdir(parents=True,exist_ok=True);w=FiniteLobe(json.loads(config.read_text()));old_delta=w.delta.copy();rec=compare_direct(w)
    print('DIRECT_FOUR_SOURCE_DONORS',json.dumps(rec),flush=True)
    rows=[]
    for i in range(1,6):
        u=np.unique(np.r_[2*np.pi*(np.arange(173)+.431)/173,4.132994577957467+3*np.pi/8,3.328749173313487+np.pi/4])
        dz=old_delta[i];x0=2.205403217063838-w.X[i-1]
        left=w.raw(i-1,np.zeros_like(u)+w.W[i-1],u);right=w.mapped(i,np.zeros_like(u),u)
        print('ZERO_FIRST_TRACE',i,float(abs(left[:,:3]-right[:,:3]).max()),float((at(left)[1]*at(right)[1]).sum(1).min()),flush=True)
        for factor in (1.,.125,.015625):
            w.delta[i]=dz*factor;d=w.delta[i]
            v=np.unique(np.r_[0.,d*np.array([.08,.23,.44,.76,.98,1]),w.hr[i]*np.array([.32,.72,1]),
                  w.tail[i]*np.array([.024,.21,.5,.88,1]),np.clip(x0,0,w.tail[i])])
            x,a=np.meshgrid(v,u,indexing='ij');x=x.ravel();a=a.ravel()
            native=w.raw(i,x,a);mx=w.mapped(i,x,a);p,b,jac=rechart(w,i,x,a);true=w.raw(i,p,b)
            Y=w.local(i,x,a)
            sm=summary(Y);arg=sm[3];old=summary(mx);nd=at(Y)[1];nr=at(mx)[1]
            R=dict(piece=i,delta_factor=factor,raw=summary(native),mapped=old,sewn=sm,
                   physical_reference_peak_at_same_labels=summary(true),old_position_error=float(np.max(abs(true[:,0]-mx[:,0]))),
                   old_absolute_curvature_error=float(np.max(abs(np.sort(abs(at(true)[3]),axis=1)-np.sort(abs(at(mx)[3]),axis=1)))),
                   jac_minimum=float(jac.min()),peak_native_coordinate=[float(x[arg]),float(a[arg]),float(p[arg]),float(b[arg])],
                   native_at_peak=summary(true[arg:arg+1]),mapped_at_peak=summary(mx[arg:arg+1]),
                   signed_sewn_normal_cosine_min=float((nd*nr).sum(1).min()),
                   signed_normal_displacement_at_peak=float(np.dot((Y-mx)[arg,0],nr[arg])),
                   maximum_displacement=float(np.linalg.norm((Y-mx)[:,0],axis=1).max()),min_quad_metric=float(np.min(np.linalg.eigvalsh(at(Y)[0]))))
            rows.append(R)
            print('SHRUNK_REAL_IMAGE',i,factor,old[:3],sm[:3],R['peak_native_coordinate'],R['signed_sewn_normal_cosine_min'],R['maximum_displacement'],flush=True)
            np.savez_compressed(out/f'actual-image-{i}-{factor:g}.npz',s=x,u=a,raw=native,changed_parameter=mx,original_physical_coordinates=true,
                                sewn=Y,true_source_s=p,true_source_u=b,positive_jacobian=jac)
        w.delta[i]=dz
        (out/'actual-source-comparison.json').write_text(json.dumps(dict(source=rec,rows=rows),allow_nan=False))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
