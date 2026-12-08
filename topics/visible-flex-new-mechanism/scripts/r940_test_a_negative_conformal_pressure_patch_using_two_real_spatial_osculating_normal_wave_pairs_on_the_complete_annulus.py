"""Measure the signed conformal stress of the true weak equations and test finite spatial waves on both complete physical meshes."""
import itertools,json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from broad_profile import H,const,lift,mul
from joined_material import member
from six_world_pressures import set_diameter,make_weak
import complete_geometry_proposal as old


def stress(z):
    V,F,psi,u=z['V'],z['F'],z['psi'],z['u']
    X=V[F];a=X[:,1]-X[:,0];b=X[:,2]-X[:,0]
    n=np.cross(a,b);da=np.linalg.norm(n,axis=1)
    B=np.stack((np.cross(a-b,n),np.cross(b,n),np.cross(n,a)),axis=1)/da[:,None,None]**2
    du=u[F]-u[F][:,:1];dw=psi[F]-psi[F][:,:1]
    h=np.linalg.norm(np.einsum('nij,ni->nj',B,du),axis=1)
    q=(du[:,1]*dw[:,2]-du[:,2]*dw[:,1])/2
    tr=q/h
    j2=2*float(z['J']);eps=max(abs(float(q.sum())),abs(float(tr.sum())-j2))
    if eps>1e-8*max(1.,j2):raise ArithmeticError(('integrated physical stress identity',eps))
    center=np.abs(X.mean(axis=1));tree=cKDTree(center)
    report=dict(unweighted_total=q.sum(),conformal_total=tr.sum(),twice_energy=j2,identity_error=eps,
                negative_total=tr[tr<0].sum(),positive_total=tr[tr>0].sum(),
                negative_area_fraction=da[tr<0].sum()/da.sum(),minimum_speed=h.min())
    return center,tree,tr,da/2,report


def select_patches(states,boxes):
    # Actual stations nearest the physical regular lattice, never interpolated mesh positions.
    coarse=states[0];V=coarse['V'];labels=np.flatnonzero((V[:,0]>.12)&(V[:,2]>.12)&(V[:,1]>H+.14))
    cell=np.rint(V[labels]/.09).astype(np.int32)
    _,uid=np.unique(cell,axis=0,return_index=True)
    ids=labels[uid];pool=[]
    for i in ids:
        c=V[i]
        for r in (.23,.34,.48,.62):
            # All reflected supports disjoint, above the flat slab and outside both polar graphs.
            if min(c[0],c[2],c[1]-H)<=r+.008:continue
            if np.hypot(c[0],c[2])<=r+.09:continue
            val=[];mass=[];quality=[]
            for z,(cent,ftree,tr,area,_) in zip(states,boxes):
                ii=np.asarray(ftree.query_ball_point(c,r),int)
                if len(ii)<55:break
                rr=np.sum((cent[ii]-c)**2,axis=1)/r**2
                chi=np.maximum(0.,1.-rr)**12  # square of the physical window
                val.append(float(tr[ii]@chi));mass.append(float(area[ii]@chi))
                quality.append(float(chi.sum()**2/max(np.dot(chi,chi),1e-20)))
            if len(val)!=2 or min(quality)<12 or min(mass)<=0 or max(val)>=0:continue
            pool.append(dict(id=int(i),center=c.tolist(),radius=r,work=val,mass=mass,effective=quality,
                             common_power=min(-val[0]/float(states[0]['J']),-val[1]/float(states[1]['J']))))
    pool.sort(key=lambda p:-p['common_power'])
    chosen=[]
    for p in pool:
        if all(np.linalg.norm(np.array(p['center'])-q['center'])>p['radius']+q['radius']+.006 for q in chosen):
            chosen.append(p)
            if len(chosen)>=7:break
    return chosen,len(pool)


def osculating_frames(z,normal,patches):
    for p in patches:
        i=p['id'];W=z['W6'][i];N=normal[i]
        E=W[1:3];g=E@E.T;gi=np.linalg.inv(g)
        v=W[3:6]@N;B=np.array([[v[0],v[1]],[v[1],v[2]]])
        # Ambient extension of the physical shape derivative dN on the tangent plane.
        D=-E.T@gi@B@gi@E
        e1=E[0]/np.linalg.norm(E[0]);e2=np.cross(N,e1)
        p.update(normal=N.tolist(),dnormal=D.tolist(),axis1=e1.tolist(),axis2=e2.tolist())
    return patches


def waves(z,patches,freq):
    W=z['W6'];tree=cKDTree(W[:,0]);out=np.zeros((2,)+W.shape)
    for p in patches:
        r=p['radius'];k=freq/r;c=np.array(p['center'])
        for signs in itertools.product((-1.,1.),repeat=3):
            S=np.asarray(signs);cc=S*c
            ids=np.asarray(tree.query_ball_point(cc,r),dtype=int)
            if not len(ids):continue
            x=W[ids].copy();x[:,0]-=cc
            dist=sum(mul(x[:,:,j],x[:,:,j]) for j in range(3))
            u=const(1.,len(x))-dist/r**2;t=np.maximum(u[:,0],0.)
            chi=lift(u,t**6,6*t**5,30*t**4)
            M=S[:,None]*np.asarray(p['dnormal'])*S[None,:]
            approx=x@M.T;approx[:,0]+=S*np.asarray(p['normal'])
            for j,key in enumerate(('axis1','axis2')):
                theta=x@(S*np.asarray(p[key]));a=k*theta[:,0]
                si=lift(theta,np.sin(a)/k,np.cos(a),-k*np.sin(a))
                amp=mul(chi,si)
                for l in range(3):out[j,ids,:,l]+=mul(amp,approx[:,:,l])
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    d=cfg['parent_diameter'];set_diameter(d);states=[];norm=[];boxes=[]
    for j in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=j))) as a:
            if abs(float(a['diameter_epigraph'])-d)>2e-12:raise ArithmeticError('wrong physical parent')
            z={k:a[k] for k in ('V','F','W6','s','L','strip_shape','side_shape','cap_shape','T','I','u','G','levels','left','right','J','psi','GX')}
        states.append(z)
        N,K,part,m=old.evaluate_geometry(z,z['W6']);norm.append(N)
        boxes.append(stress(z));print('ACTUAL_GLOBAL_CONFORMAL_STRESS_SIGN',j,boxes[-1][-1],m.min(axis=0).tolist(),flush=True)
    chosen,count=select_patches(states,boxes)
    chosen=osculating_frames(states[0],norm[0],chosen)
    (out/'actual-joint-negative-trace-world-neighborhoods.json').write_text(json.dumps(dict(chosen=chosen,pool=count,report=[b[-1] for b in boxes]),indent=2))
    print('ACTUAL_COMMON_DISJOINT_NEGATIVE_STRESS_PATCHES',count,chosen,flush=True)
    if not chosen:return
    del boxes,norm
    for freq in cfg['frequencies']:
        D=[waves(z,chosen,freq) for z in states]
        # Fix the amplitude before counting the even second variation so all four true trials
        # share the same amplitude in both independent world registries.
        step=cfg['amplitude'];feasible=False
        for trial in range(9):
            margins=[]
            for k,sign in itertools.product(range(2),(-1,1)):
                test=[]
                for z,Y in zip(states,D):
                    W=z['W6']+sign*step*Y[k]
                    for cut in (slice(None,len(z['s'])),slice(-len(z['s']),None)):
                        if np.max(abs(W[cut]-z['W6'][cut]))>1e-13:raise ArithmeticError('wave displaced a hard-cut jet')
                    _,_,_,m=old.evaluate_geometry(z,W);test.append(m.min(axis=0).tolist())
                margins.append(test)
            if np.min(margins)>=-2e-10:feasible=True;break
            step/=2
        if not feasible:continue
        records=[];best=None;best_peak=1.
        for k,sign in itertools.product(range(2),(-1,1)):
            new=[];vals=[]
            for z,Y in zip(states,D):
                sh=old.new_objectives(z,z['W6']+sign*step*Y[k])
                tmp=dict(z);tmp.update(sh)
                sh['J'],sh['psi'],sh['GX'],_=make_weak(tmp,True)
                vals.append([float(sh[k0]) for k0 in ('T','I','J')]);new.append(sh)
            ratio=max(v[2]/float(z['J']) for v,z in zip(vals,states))
            records.append(dict(k=k,sign=sign,prices=vals,relative_worst_weak=ratio))
            print('ACTUAL_TWO_SIGN_OSCULATING_NORMAL_WAVE',freq,step,records[-1],flush=True)
            if ratio<best_peak:best_peak=ratio;best=(k,sign,new)
        even=[sum(r['prices'][j][2]-float(z['J']) for r in records)/step**2 for j,z in enumerate(states)]
        audit=dict(frequency=freq,step=step,margins=margins,records=records,total_even_second=even)
        (out/f'physical-even-wave-{freq}.json').write_text(json.dumps(audit,indent=2))
        print('TRUE_SUM_OF_THE_TWO_TWO_SIDED_SECOND_DIFFERENCES',freq,even,flush=True)
        if best is not None:
            k,sign,new=best
            for j,(z,sh) in enumerate(zip(states,new)):
                z.update(sh);old.save(out,f'last-common-negative-pressure-wave-sphere-{j}',**z,diameter_epigraph=d)
            (out/'accepted-physical-wave.json').write_text(json.dumps(dict(frequency=freq,k=k,sign=sign,step=step,patches=chosen),indent=2))
            print('ACCEPTED_ACTUAL_SHARED_WEAK_ENERGY_WAVE',freq,k,sign,step,best_peak,flush=True)
            break


if __name__=='__main__':
    main()
