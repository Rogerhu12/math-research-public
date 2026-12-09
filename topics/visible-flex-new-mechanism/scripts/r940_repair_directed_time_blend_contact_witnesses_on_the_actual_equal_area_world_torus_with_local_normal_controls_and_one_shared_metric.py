"""Repair directed interior contact witnesses after exact area normalization.

Time and space support follow actual prior and current extrema. Every
coefficient multiplies an integrable whole Cartesian control displacement.
At a non-knot time the shape response is interpolated using the same
positive cubic blend as the raw world. The area derivative acts on all
focal, pair and complete metric loads. The initial world is held fixed.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog,brentq
from scipy.sparse import vstack
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN
from eight_actual_world_and_one_full_tensor import Stage,TARGET,NC,control_decay
from world_covector_harmonic_torus import covectors,addrow
from full_physical_mixture_simplex import target,AXES
from joint_true_area_material_torus import area_and_gradient,price_rows,peaks
from area_of_full_step_and_unique_equal_area_endpoint import motion_interval
from certify_complete_areas_and_material_motion import moments,gauss10,positive_area_every_time
from forward_bounds import I
from actual_between_site_two_contacts import foc,pair,directed,dy,ar
from joint_after_post_parallel import compiled
from constant_area_parallel_repair import report

def actual_time(j,a,ts):
    u=0. if a==0 else 1. if a==1 else brentq(lambda v:v*v*(3-2*v)-a,0,1)
    return (1-u)*ts[j]+u*ts[j+1]

def labels(probe):
    records=[]
    for kind,group in enumerate(probe['geometry_witnesses']):
        for row in group:
            if row[0]<.974 and len(records)>0:continue
            records.append((kind,row[2]))
    return records

def driver():
    p=Path('previous');f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    a=np.load(p/'actual_equal_area_harmonic_torus_shape_and_shared_tensor_steps.npz')
    o=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    pr=json.loads((p/'true_exact_area_geometric_probe_and_reuse_of_genuine_previous_radii.json').read_text())
    item=json.loads((p/'actual_common_initial_torus_diameter_within_one_micro_unit.json').read_text())
    return f,v,a,o,pr,item

def coefficient_bank(K,ts,anchors):
    grid=points(SH).reshape(*SH,2);columns=[];time=[]
    for t,q in anchors:
        P=mix(ts,t,K)/DEN
        w=Basis(np.array(q)[None,:],*SH,1).jets(P)[0]
        n=np.cross(w[1],w[2]);n/=np.linalg.norm(n)
        ds=np.sum((np.sin(np.pi*(grid-q))/np.pi)**2,axis=2)
        for width,duration in ((.019,.055),(.045,.13)):
            columns.append(np.exp(-ds/(2*width**2))[:,:,None]*n)
            x=(ts-t)/duration
            time.append(np.maximum(0.,1.-x*x)**3*np.minimum(1.,ts/.003))
    return np.stack(columns),np.asarray(time).T

def actual_source_price(K,ts,records,A0,Ab,r):
    out=[]
    for kind,row in records:
        j,h=int(row[0]),row[1];q=row[2:4] if kind==0 else row[2:6]
        P=((1.-h)*K[j]+h*K[j+1])/DEN
        val=(foc if kind==0 else pair)(K,j,np.r_[h,q])
        out.append(r*val*np.sqrt(area_and_gradient(P,Ab)/A0))
    return np.array(out)

def area_sandwich(P,V,B):
    """Integral first derivative and Dirichlet quadratic remainder on a work grid."""
    T=B.jets(P)[:,1:3];dT=B.jets(V)[:,1:3]
    G=T@T.swapaxes(1,2);rho=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
    M=np.linalg.inv(G);linear=np.einsum('nij,nij->n',M,dT@T.swapaxes(1,2))
    quad=.5*np.einsum('nij,nij->n',M,dT@dT.swapaxes(1,2))
    return float(rho.mean()),float(np.mean(rho*linear)),float(np.mean(rho*quad))

def directed_fixed(K,records,init_bound,Dlow,gs):
    out=[];cache={}
    for kind,row in records:
        j=int(row[0]);h=row[1];key=(j,h)
        if key not in cache:
            L=I(K[j].astype(float)/DEN);U=I(K[j+1].astype(float)/DEN)
            cache[key]=moments(L+(U-L)*I(h),gs,1)
        r=cache[key];su=(init_bound/r[0]).sqrt().upper()
        q=row[2:4] if kind==0 else row[2:6]
        witness,loc=directed(K,j,np.r_[h,q],kind)
        out.append([int(kind),loc,str((Dlow*witness/(10*su)).lower())])
    return out

def main():
    ctx.prec=180;out=Path('world');out.mkdir(exist_ok=True)
    f,v,a,old,probe,item=driver();ts=f['time'];n,d=item['upper'];r=n/(10*d);D=n/d
    raw=f['world']+v['world_increment'];records=labels(probe);gs=gauss10()
    Ab=Basis(points((49,59),.57),*SH,1);a0=area_and_gradient(raw[0].astype(float)/DEN,Ab)
    vals=a['values'];steps=a['steps'];mac=a['motion'];mb=[]
    for i,num in enumerate(steps):
        K=raw+(int(num)*a['increment']+128)//256
        w=actual_source_price(K,ts,records,a0,Ab,r)
        norms=peaks(vals[i]);ep=max(1.-norms[0],norms[1]-1.)
        geo=max(max(norms[2:])*D/(a['D'][0]/a['D'][1]),w.max())
        score=ep+22*max(0.,geo-.997)+30*max(0.,.303-min(mac[i,:2]))
        mb.append([float(score),float(ep),float(geo),float(w.max())])
    best=int(np.argmin(np.asarray(mb)[:,0]));num=int(steps[best])
    K=raw+(num*a['increment']+128)//256;ct=a['initial_tensor']+(num/256)*a['tensor_delta']
    actual=[(actual_time(int(row[0]),row[1],ts),np.array(row[2:4])) for kind,row in records]
    actual.extend((actual_time(int(row[0]),row[1],ts),np.asarray(row[4:6])) for kind,row in records if kind==1)
    H=a['checks'];F=a['feet'][best];V=vals[best];owners=[];work=[0.,1.]
    def anchor(t,q):
        for tt,z in owners:
            if abs(t-tt)<.038 and np.linalg.norm((q-z+.5)%1.-.5)<.037:return
        owners.append((float(t),q))
    for t,q in actual:anchor(t,q);work.append(t)
    for lo,hi in zip(np.arange(0.,1.,1/20),np.arange(1/20,1.001,1/20)):
        ids=np.flatnonzero((H>=lo)&(H<=hi))
        for k in (2,3,0,1):
            i=ids[np.argmax(V[ids,k]*(-1 if k==0 else 1))]
            work.append(H[i]);anchor(H[i],F[i,k])
            if k==3:anchor(H[i],F[i,4])
    work=np.unique(np.r_[work,np.linspace(0,1,29)])
    extra=np.vstack(([q for t,q in actual],F[::9].reshape(-1,2)))
    q=np.unique(np.vstack((points((32,37),.367),extra)),axis=0);B=Basis(q,*SH,2)
    fields,win=coefficient_bank(K,ts,owners);nf=len(fields);nv=nf*2+NC*3+2
    rows=[];rhs=[];fun=compiled();ends=[];endgrad=None;tests=[]
    for t in work:
        P=mix(ts,t,K)/DEN;A,al=area_and_gradient(P,Ab,True);sc=np.sqrt(a0/A);ww=mix(ts,t,win)
        z,g=target(f,t,q);S=Stage(sc*B.jets(P),None,q,z,g,ct,r,fun)
        R,val,kind,ctg,truth=covectors(S,B,10)
        rflat=R.reshape(len(R),-1);flat=fields.reshape(nf,-1)
        log=flat@al.reshape(-1);vraw=rflat@P.reshape(-1)
        J=sc*((rflat@flat.T)-.5*vraw[:,None]*log[None,:])*ww[None,:]
        for y,row,ty,cgrad in zip(val,J,kind,ctg):
            parts=[(0,row)]
            if ty==0:parts.append((2*nf,cgrad))
            addrow(rows,rhs,parts,nv,-y,[(-2 if ty==0 else -1,-1.)])
        if t in (0.,1.):
            b=Basis(points((25,29))+mix(f['shift_time'],t,f['registered_shift']),*SH,0)
            y=sc*b.jets(P)[:,0];ends.append(y)
            if t==1.:endgrad=(sc*np.stack([b.jets(mode)[:,0] for mode in fields])-.5*log[:,None,None]*y)*ww[:,None,None]
        if abs(t-work[len(work)//2])<1e-12:
            k=int(np.argmax(ww));u=fields[k];eps=2e-7
            rate=(np.log(area_and_gradient(P+eps*u,Ab))-np.log(area_and_gradient(P-eps*u,Ab)))/(2*eps)
            tests.append(float(abs(rate-log[k])))
    for sg,wts in zip((1.,-1.),old['motion_weights']):
        val,_,g=control_decay(*ends,wts,sg)
        addrow(rows,rhs,[(0,-np.einsum('ni,ani->a',g,endgrad))],nv,val-.305*D)
    for i in range(nf):
        for sg in (1.,-1.):
            addrow(rows,rhs,[(i,np.array([sg])),(nf+i,np.array([-1.]))],nv,0.)
    for t in work:
        w=mix(ts,t,win);addrow(rows,rhs,[(nf,w)],nv,.022)
    bb=[max(-.045,-.18-x) for x in ct.ravel()];uu=[min(.045,.18-x) for x in ct.ravel()]
    bounds=[(-.009,.009)]*nf+[(0.,.009)]*nf+list(zip(bb,uu))+[(.25,None),(.990,None)]
    obj=np.r_[np.zeros(nf),np.full(nf,.001),np.zeros(3*NC),1.,28.]
    sol=linprog(obj,A_ub=vstack(rows,format='csr'),b_ub=rhs,bounds=bounds,method='highs-ipm',options={'time_limit':360})
    if not sol.success:raise ArithmeticError('actual supported shape '+str(sol.message))
    co=sol.x[:nf];delta=np.rint(DEN*np.einsum('ij,j,jabc->iabc',win,co,fields,optimize=True)).astype(np.int64)
    if np.any(delta[0]):raise ArithmeticError('initial position drift')
    dc=np.rint(2**32*sol.x[2*nf:-2].reshape(*TARGET,3))/2**32
    hq=np.unique(np.vstack((points((47,55),.413),extra)),axis=0);hb=Basis(hq,*SH,2);ha=Basis(points((83,93),.339),*SH,1)
    tx=np.unique(np.r_[work,H[::3],(np.arange(157)+.29)/157,1.])
    I0=moments(I(K[0].astype(float)/DEN),gs,1);vs=[];fs=[];mx=[];hot=[];sequence=(0,32,96,192,256)
    for step in sequence:
        J=K+(step*delta+128)//256
        outval,ft=price_rows(J,ts,tx,hb,ha,f,ct+step*dc/256,hq,r,fun)
        A1=moments(I(J[-1].astype(float)/DEN),gs,1)
        sl=(I0[0]/A1[1]).sqrt().lower();su=(I0[1]/A1[0]).sqrt().upper()
        motion=[float(arb(z).lower()) for z in motion_interval(J,old['motion_weights'],f['registered_shift'][-1],sl,su,arb(n)/d)]
        h=actual_source_price(J,ts,records,a0,Ab,r);vs.append(outval);fs.append(ft);mx.append(motion);hot.append(h)
        print('supported true equal-area physical/metric shape trial',step,peaks(outval),h.max(),motion,flush=True)
    def merit(ix):
        u=peaks(vs[ix]);return max(1-u[0],u[1]-1)+22*max(0.,max(*u[2:],hot[ix].max())-.997)+40*max(0.,.303-min(mx[ix][:2]))
    # The same actual dyadic direction receives a finite area-aware spectral
    # envelope. Its first-variation and Dirichlet forms are integrated on
    # the independent area grid. These are finite tested envelopes.
    sa={k:[] for k in sequence};times=np.unique(np.r_[0.,1.,[t for t,q in actual],work[::4]])
    for t in times:
        P=mix(ts,t,K)/DEN;G0area=area_and_gradient(K[0]/DEN,ha)
        z,ref=target(f,t,hq);Bcoef=Basis(z,*TARGET,0)
        W=np.linalg.inv(np.linalg.cholesky(ref));T=hb.jets(P)[:,1:3]
        for stp in sequence:
            Vq=mix(ts,t,((stp*delta+128)//256))/DEN
            a00,lin,quad=area_sandwich(P,Vq,ha)
            sc=G0area/a00
            dT=hb.jets(Vq)[:,1:3];P0=W@T;V0=W@dT
            dA=V0@P0.swapaxes(1,2)
            L=P0@P0.swapaxes(1,2)+dA+dA.swapaxes(1,2);U=L+V0@V0.swapaxes(1,2)
            C=Bcoef.jets(ct+stp*dc/256)[:,0];M=C[:,[0,1,1,2]].reshape(-1,2,2)+np.eye(2)
            chol=np.linalg.inv(np.linalg.cholesky(M))
            lo=np.linalg.eigvalsh(chol@L@chol.swapaxes(1,2))[:,0].min()
            hi=np.linalg.eigvalsh(chol@U@chol.swapaxes(1,2))[:,1].max()
            if lo<0:lo=-1.e10
            sa[stp].append([sc*lo/(1+(lin+quad)/a00),sc*hi/(1+(lin-quad)/a00),quad/a00])
    envelopes={k:[float(np.min(np.asarray(z)[:,0])),float(np.max(np.asarray(z)[:,1])),
                  float(np.max(np.asarray(z)[:,2]))] for k,z in sa.items()}
    ix=min(range(len(sequence)),key=merit)
    idx=np.argsort(-hot[ix])[:5]
    directed_rows=directed_fixed(K+(sequence[ix]*delta+128)//256,[records[i] for i in idx],I0[1],arb(item['lower']),gs)
    certified_area=positive_area_every_time(dict(controls=K+(sequence[ix]*delta+128)//256,denominator=DEN))
    np.savez_compressed(out/'physical_equal_area_harmonic_torus_on_local_normal_supports_and_one_metric.npz',
        time=ts,parent_step=num,steps=sequence,selected=ix,increment=delta,tensor=ct,tensor_delta=dc,
        checks=tx,values=vs,feet=fs,motion=mx,original_contact_prices=hot)
    report(out,'equal_area_supported_physical_steps_on_actual_interior_time_contact_witnesses.json',
        dict(parent=mb,parent_step=num,number= nf,work_times=len(work),rows=len(rhs),shape_coefficients=co.tolist(),
             source_points=[[t,*z] for t,z in owners],log_area_fd=tests,epigraph=sol.x[-2:].tolist(),
             raw_selection=ix,all_time_positive_area_anchor=str(certified_area),finite_area_spectral_envelopes=envelopes,directed_inherited_feet=directed_rows))
if __name__=='__main__':main()
