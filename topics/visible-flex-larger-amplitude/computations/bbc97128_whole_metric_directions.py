"""One physical Gauss-Newton direction for actual complete cylinder-capped maps."""
import argparse,json,tempfile
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy import sparse
from scipy.integrate import cumulative_simpson
from scipy.sparse.linalg import lsmr
from bbc97128_arclength_clock import clock
from bbc97128_material_orbits import scan
from bbc97128_weak_cylindrical import CurvedRaw,check
from bbc97128_weak_free_cap import FreeCap
from bbc97128_weak_orbit_pool import sha

def peak_fields(raw,per,nu):
    t=np.linspace(0,1,per*raw.j+1);u=np.arange(nu)*2*np.pi/nu
    A,V,AV=[raw.at(t,u,a,b).reshape(3,-1) for a,b in ((1,0),(0,1),(1,1))]
    ep,fp,_,_=clock(A,V,AV,len(t),nu);ep=ep.reshape(len(t),nu);fp=fp.reshape(ep.shape)
    speed=np.linalg.norm(V,axis=0).reshape(ep.shape)
    grid=np.r_[u,2*np.pi];e=[];f=[]
    for w,a,b in zip(speed,ep,fp):
        arc=cumulative_simpson(np.r_[w,w[0]],x=grid,initial=0.);arc*=2*np.pi/arc[-1]
        e.append(np.interp(u,arc,np.r_[a,a[0]]));f.append(np.interp(u,arc,np.r_[b,b[0]]))
    e,f=np.array(e),np.array(f);spec=abs(e)/2+np.hypot(e/2,f)
    i,j=np.unravel_index(spec.argmax(),spec.shape)
    ee=np.fft.rfft(e,axis=1)/nu;ff=np.fft.rfft(f,axis=1)/nu
    power=np.sum(abs(ee)**2+2*abs(ff)**2,axis=0);power[1:-1]*=2
    largest=np.argsort(power)[::-1][:6];mass=e*e+2*f*f
    return dict(peak_arc=float(spec[i,j]),at_t=float(t[i]),at_material_angle=float(u[j]),
        physical_distance_from_cuff=float(raw.l*(1-t[i])),lift_width=float(raw.endcap.width),
        modes=[[int(k),float(power[k]/max(1e-30,sum(power)))] for k in largest],
        normalized_mass_quarters=[float(mass[(t>=lo)&(t<hi if hi<1 else t<=1)].sum()/mass.sum())
                                   for lo,hi in zip([0,.25,.5,.75],[.25,.5,.75,1])])

def rows(model,v):
    z,p=v[:-3],v[-3:];cap=model.decode(p);model.select(cap);x=model.xp+model.T@z
    perturb=[model.decode(p+s*2.e-5*d) for d in np.eye(3) for s in (1,-1)]
    lifts=[c.jets(model.grid,model.u,model.l) for c in perturb];reference=cap.jets(model.grid,model.u,model.l)
    rr=[];blocks=[];nr=2*len(model.active)
    for i,t in enumerate(model.grid):
        b,ids=model.ring(t,model.settings);y=x[ids]
        def r():
            return (b.build(y).reshape(-1,model.nu)[:2,model.active]*model.w).ravel()
        raw=r();j=b.build(y,True).reshape(-1,model.nu,len(y))[:2,model.active,:]*model.w[:,None]
        body=sparse.csr_matrix(j.reshape(nr,-1))@model.T[ids,:]
        jp=np.zeros((nr,3))
        if model.l*(1-t)<cap.width:
            orig=b.base
            for k in range(3):
                b.base=orig+lifts[2*k][:,:,i,:]-reference[:,:,i,:];plus=r()
                b.base=orig+lifts[2*k+1][:,:,i,:]-reference[:,:,i,:];minus=r()
                jp[:,k]=(plus-minus)/4.e-5
            b.base=orig
        blocks.append(sparse.hstack((body,sparse.csr_matrix(jp)),format='csr'));rr.append(raw)
    return sparse.vstack(blocks,format='csr'),np.concatenate(rr)

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('source');a.add_argument('out')
    a.add_argument('--source-sha',required=True);a.add_argument('--damp',default='.002,.02')
    a.add_argument('--maxiter',type=int,default=650);args=a.parse_args()
    if sha(args.source)!=args.source_sha:raise ValueError('wrong complete source')
    raw=CurvedRaw(args.source);obj=SimpleNamespace(k=raw.k,j=raw.j,orbits=96,dsamp=85,usamp=32,ratio=.2,weight=0.)
    settings=dict(stream=True,peak=0.,arc=True,rel=True,exactk=True,cw=0.,rw=0.,kr=3.84,rb=1.28,
        gauge=0.,arc_fair=0.,ball_weight=0.,mirror_ball=.255,support=.255,support_weight=0.,collar_points=20)
    model=FreeCap(raw,obj,settings);v=np.r_[model.initial(raw),model.encode()];J,r=rows(model,v)
    num=len(r);diag=np.asarray(J.multiply(J).sum(0)).ravel();col=1/np.maximum(np.sqrt(diag),.001*np.sqrt(num))
    kr=sparse.diags(col,format='csr');A=J@kr
    dest=Path(args.out);dest.mkdir(parents=True,exist_ok=True)
    base=check(args.source,5,max(128,6*raw.k));Db=base['D_sample']
    rec=dict(stage='source',sha=sha(args.source),nodes=list(J.shape),field=peak_fields(raw,8,max(192,8*raw.k)),
             geom=base,logcap_jacobian_norm=np.sqrt(diag[-3:]).tolist(),objective='two arclength Gram components only')
    print(json.dumps(rec),flush=True)
    results=[];best={};vbest={}
    with tempfile.TemporaryDirectory() as folder:
        fn=Path(folder)/'trial.json'
        for damp in map(float,args.damp.split(',')):
            fit=lsmr(A,-r,damp=damp,atol=1e-9,btol=1e-9,maxiter=args.maxiter)
            dv=col*fit[0];jv=J@dv
            vr=float(np.max(abs(model.T@dv[:-3]))/Db);vp=float(np.max(abs(dv[-3:])))
            units=max(vr,vp/3,1e-14)
            ratios=sorted(set(min(1.,bound/units) for bound in (.0007,.003,.012,.04,.12)))
            lin=dict(stage='linear',damp=damp,lsmr_status=int(fit[1]),iterations=int(fit[2]),
                     rms=float(np.linalg.norm(r)/np.sqrt(num)),full_predicted_rms=float(np.linalg.norm(r+jv)/np.sqrt(num)),
                     relative_body_coefficient_peak=vr,logcap_step_peak=vp)
            print(json.dumps(lin),flush=True)
            for alpha in ratios:
                w=v+alpha*dv;model.write(w,fn);f=check(fn,4,max(112,5*raw.k))
                value=f['arc_spectral'];ratio=f['delta8_over_Dsample'];cd=f['kappa_times_D']
                x=dict(stage='trial',damp=damp,alpha=alpha,predicted_rms=float(np.linalg.norm(r+alpha*jv)/np.sqrt(num)),
                       gram=value,ratio=ratio,kappaD=cd,supportD=f['support_sample']/f['D_sample'])
                results.append(x)
                for key,condition in (('metric',True),('material-curvature-screen',ratio>=.2 and cd<=10)):
                    if condition and (key not in best or value<best[key]):
                        best[key]=value;vbest[key]=(w.copy(),x)
    print(json.dumps(dict(stage='trials',rows=results)),flush=True)
    for key,(w,x) in vbest.items():
        path=dest/(key+'.json');model.write(w,path);f=check(path,8,max(176,8*raw.k))
        pp=check(path,3,max(80,4*raw.k),True)
        print(json.dumps(dict(stage='independent',choice=key,trial=x,modefield=peak_fields(CurvedRaw(path),8,max(192,8*raw.k)),
              geom=f,material=scan(path,125,max(192,8*raw.k)),pair_sample_upper=pp['two_point_radius_sample'],sha=sha(path))),flush=True)
if __name__=='__main__':main()
