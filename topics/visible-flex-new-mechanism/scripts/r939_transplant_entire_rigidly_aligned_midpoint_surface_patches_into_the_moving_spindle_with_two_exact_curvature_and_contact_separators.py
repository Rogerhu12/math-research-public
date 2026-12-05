"""Transplant true midpoint surface patches into moving poses and fit the finite shape at one fixed metric."""
import json,sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation

import r939_couple_two_material_coordinates_to_normal_displacements_of_the_actual_capped_spindle_with_one_unchanged_induced_metric as old

cap=old.cap
prev=old.prev
tr=cap.transpose


def normalize_rows(a):
    return a/np.linalg.norm(a,axis=-1,keepdims=True)


def choose_sites(z,X,count):
    times=z['times'];s,u=z['s'],z['u'];J=z['world'];eligible=(X.pole-abs(s))/X.S>.82
    error=np.stack([np.abs(cap.metric_info(J[i],z['reference'])[0]-1) for i in (0,-1)])
    orders=[np.argsort(-e) for e in error.transpose(0,2,1).reshape(4,-1)]
    selected=[]
    for radius in (1.,.72,.46):
        for level in range(len(s)):
            for j in range(4):
                i=orders[j][level]
                if not eligible[i] or i in selected:continue
                if selected:
                    ds=(s[selected]-s[i])/.95
                    du=2*np.sin(.5*(u[selected]-u[i]))/.78
                    if np.min(ds**2+du**2)<radius**2:continue
                selected.append(i)
                if len(selected)==count:break
            if len(selected)==count:break
        if len(selected)==count:break
    if len(selected)<count:raise ValueError('insufficient distinct patch centers')
    ids=np.asarray(selected,dtype=int)
    # A proper right-handed triad and a center at each sample of the defining layout.
    t1=normalize_rows(J[:,1,ids])
    normal=normalize_rows(np.cross(t1,J[:,2,ids]))
    t2=np.cross(normal,t1)
    frames=np.stack([t1,t2,normal],axis=-1)
    quat=Rotation.from_matrix(frames.reshape(-1,3,3)).as_quat().reshape(len(times),count,4)
    for i in range(1,len(times)):
        dot=np.einsum('ij,ij->i',quat[i],quat[i-1])
        quat[i]*=np.where(dot<0,-1.,1.)[:,None]
    if np.min(np.sum(quat[1:]*quat[:-1],axis=-1))<.40:raise ValueError('rotations need a finer true time sequence')
    return dict(times=times.copy(),s=s[ids].copy(),u=u[ids].copy(),
                centers=J[:,0,ids].copy(),quaternions=quat)


def frames_at(sites,t):
    tm=sites['times'];i=int(np.clip(np.searchsorted(tm,t,side='right')-1,0,len(tm)-2))
    p=(t-tm[i])/(tm[i+1]-tm[i]);w=p**3*(10+p*(-15+6*p))
    q=normalize_rows((1-w)*sites['quaternions'][i]+w*sites['quaternions'][i+1])
    center=(1-w)*sites['centers'][i]+w*sites['centers'][i+1]
    return center,Rotation.from_quat(q).as_matrix()


def weight(X,s,u,c,a,widths):
    rs,ru=widths
    ds=s-c;du=u-a
    z=np.maximum(0.,1-(ds/rs)**2-2*(1-np.cos(du))/ru**2)
    vs=-2*ds/rs**2;vu=-2*np.sin(du)/ru**2
    h=np.stack([z**4,4*z**3*vs,4*z**3*vu,12*z**2*vs**2-8*z**3/rs**2,
                12*z**2*vs*vu,12*z**2*vu**2-8*z**3*np.cos(du)/ru**2])
    gate=np.zeros_like(h);gate[0],gate[1],gate[3]=cap.gates(X,s,.62,.98)
    return cap.multiply(h,gate)


def patch_matrix(X,sites,t,s,u,current,middle,widths):
    # Coefficients specify the three independent Cartesian components in each transported frame.
    count=len(sites['s']);n=len(s);nv=count*6
    if t==.5:return sparse.csr_matrix((18*n,nv))
    cent,Q=frames_at(sites,t);anchor,Q0=frames_at(sites,.5)
    offset=count*3*int(t>.5)
    wtime=abs(2*t-1)**3
    cols=[];rows=[];data=[]
    for i in range(count):
        w=weight(X,s,u,sites['s'][i],sites['u'][i],widths)
        idx=np.flatnonzero(w[0]>0)
        if not len(idx):continue
        rot=Q[i]@Q0[i].T
        delta=middle[:,idx]@rot.T-current[:,idx]
        delta[0]+=cent[i]-rot@anchor[i]
        projected=delta@Q[i]
        for j in range(3):
            val=cap.multiply(w[:,idx],projected[:,:,j])[:,:,None]*Q[i,:,j]
            row=(np.arange(6)[:,None,None]*n*3+idx[None,:,None]*3+np.arange(3)[None,None,:]).ravel()
            rows.append(row);cols.append(np.full(len(row),offset+3*i+j));data.append(wtime*val.ravel())
    if not rows:return sparse.csr_matrix((18*n,nv))
    result=sparse.coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(18*n,nv)).tocsr()
    result.eliminate_zeros()
    return result


def partial(M,n,ids,js):
    ix=(np.asarray(js)[:,None,None]*n*3+ids[None,:,None]*3+np.arange(3)[None,None,:]).ravel()
    return M[ix].toarray().reshape(len(js),len(ids),3,M.shape[1])


class Frame:
    def __init__(self,X,sites,z,it,widths):
        self.J=z['world'][it];self.G=z['reference'];self.pm=z['poles'][it];self.pn=z['pole_normals'][it]
        self.M=patch_matrix(X,sites,float(z['times'][it]),z['s'],z['u'],self.J,
                            z['world'][np.flatnonzero(z['times']==.5)[0]],widths)
        self.C=tr(np.linalg.inv(np.linalg.cholesky(self.G)))
        self.P=cap.tangent(self.J)@self.C

    def value(self,x):
        return self.J+(self.M@x).reshape(self.J.shape)

    def rows(self,x,reach,limit):
        J=self.value(x);n=len(self.G)
        Y=cap.tangent(J)@self.C
        Q=tr(Y)@Y;D=Y-self.P
        metric=[];mb=[];geo=[];gb=[];peak=0.
        for sign,H in ((1,Q),(-1,Q-tr(D)@D)):
            e,v=np.linalg.eigh(H);side=int(sign>0);err=sign*(e[:,side]-1)
            ids=np.argsort(err)[-18:];ray=v[ids,:,side];u=(self.C[ids]@ray[:,:,None])[:,:,0]
            Z=Y if sign>0 else self.P;z=(Z[ids]@ray[:,:,None])[:,:,0]
            M=partial(self.M,n,ids,[1,2])
            row=2*sign*np.einsum('jinm,ij,in->im',M,u,z)
            metric.append(row);mb.append(row@x-err[ids]);peak=max(peak,float(err.max()))
        k,V,P,g,N=prev.shape.principal(J)
        for sg,side in [(-1,0),(1,1)]:
            ids=np.argsort(sg*k[:,side])[-9:]
            v=V[ids,:,side];yv=(P[ids]@v[:,:,None])[:,:,0]
            vv=np.stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2],axis=1)
            acc=np.einsum('jin,ij->in',J[3:,ids],vv)
            gamma=np.linalg.solve(g[ids],tr(P[ids])@acc[:,:,None])[:,:,0]
            M=partial(self.M,n,ids,[1,2,3,4,5])
            dv=np.einsum('jinm,ij->inm',M[:2],v)
            cov=np.einsum('jinm,ij->inm',M[2:],vv)-np.einsum('jinm,ij->inm',M[:2],gamma)
            grad=sg*(np.einsum('inm,in->im',cov,N[ids])-2*k[ids,side,None]*np.einsum('inm,in->im',dv,yv))
            geo.append(grad);gb.append(limit-sg*k[ids,side]+grad@x)
        balls=prev.prev.elastic.balls;_,X,NX=balls.frame(J,self.pm,self.pn)
        gap,pairs=balls.pairs(X,NX,reach,12);i,j=pairs.T
        d=X[i]-X[j]+reach*(NX[i]+NX[j]);length=np.linalg.norm(d,axis=1);unit=d/length[:,None]
        def con(idx,sg):
            ok=idx<n;ip=idx[ok];out=np.zeros((len(idx),len(x)))
            if len(ip):
                pos,s,u=partial(self.M,n,ip,[0,1,2])
                tang=np.linalg.solve(g[ip],tr(P[ip])@unit[ok,:,None])[:,:,0]
                ncol=-np.einsum('inm,in->im',s*tang[:,0,None,None]+u*tang[:,1,None,None],N[ip])
                out[ok]=sg*np.einsum('inm,in->im',pos,unit[ok])+reach*ncol
            return out
        grad=-con(i,1)-con(j,-1)
        geo.append(grad);gb.append(length-2*reach+grad@x)
        return np.vstack(metric),np.concatenate(mb),np.vstack(geo),np.concatenate(gb),[peak,float(abs(k).max()),float(gap)]


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048)
    X=cap.base.Movie.load('input/movie-0.npz')
    zs=[prev.loadz(f'parent/final-six-{i}.npz') for i in range(4)]
    sites=choose_sites(zs[0],X,cfg['sites'])
    np.savez_compressed(out/'defining-patch-poses.npz',**sites)
    report=dict(parent=47503768811,widths=cfg['widths'],sites=cfg['sites'],steps=[],trials=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    save()
    records=[]
    for z in zs[:2]:
        times=z['times']
        for i in sorted(set(range(0,len(times),cfg['stride']))|{len(times)-1}):
            if times[i]!=.5:records.append(Frame(X,sites,z,i,cfg['widths']))
    nv=cfg['sites']*6;x=np.zeros(nv);allA=[];allb=[];candidates=[]
    r=cfg['target_reach']
    for iteration in range(cfg['exchange']):
        current=[]
        for rec in records:
            a,b,c,d,stats=rec.rows(x,r,cfg['bend_design'])
            allA.extend([np.column_stack([a,-np.ones(len(a))]),np.column_stack([c,np.zeros(len(c))])])
            allb.extend([b,d]);current.append(stats)
        res=linprog(np.r_[np.zeros(nv),1.],A_ub=np.vstack(allA),b_ub=np.concatenate(allb),
                    bounds=[(-cfg['bound'],cfg['bound'])]*nv+[(0,.30)],method='highs',options={'time_limit':65.})
        info=dict(status=res.status,current=np.max(current,axis=0).tolist(),rows=sum(map(len,allb)))
        report['steps'].append(info);save()
        if not res.success:break
        x=.75*res.x[:-1]+.25*x;info['lp']=float(res.fun)
        candidates.append(x.copy());np.savez_compressed(out/'completed-exchanges.npz',modes=np.stack(candidates));save()
        print('WHOLE_PATCH_EXCHANGE',iteration,json.dumps(info),flush=True)
    def eval_frames(z,ids,coeff):
        t=z['times'];N=len(z['s']);M0=z['world'][np.flatnonzero(t==.5)[0]]
        for i in ids:
            J=z['world'][i]
            M=patch_matrix(X,sites,float(t[i]),z['s'],z['u'],J,M0,cfg['widths'])
            yield J+(M@coeff).reshape(6,N,3)
    def measure(z,ids,coeff):
        er=[];ks=[];gaps=[]
        for it,J in zip(ids,eval_frames(z,ids,coeff)):
            er.append(float(abs(cap.metric_info(J,z['reference'])[0]-1).max()))
            ks.append(float(abs(prev.shape.principal(J)[0]).max()))
            gaps.append(float(prev.prev.pair_gap(J,z['poles'][it],z['pole_normals'][it],r)))
        return [max(er),max(ks),max(gaps)]
    ii=[sorted(set(range(0,len(z['times']),cfg['trial_stride']))|{len(z['times'])-1}) for z in zs[:2]]
    best=max(float(abs(cap.metric_info(z['world'][i],z['reference'])[0]-1).max()) for z,ids in zip(zs[:2],ii) for i in ids)
    report['baseline']=best;chosen=np.zeros(nv)
    if candidates:
        for it in sorted({len(candidates)//2,len(candidates)-1}):
            for amp in cfg['scales']:
                trial=amp*candidates[it]
                results=[measure(z,ids,trial) for z,ids in zip(zs[:2],ii)]
                e,k,gap=np.max(results,axis=0);report['trials'].append([it,amp,results])
                if e<best-1e-7 and k<cfg['bend_accept'] and gap<1e-8:
                    best=e;chosen=trial;report['accepted']=[it,amp]
                    np.savez_compressed(out/'accepted-shape.npz',coefficients=chosen)
                print('WHOLE_PATCH_TRIAL',it,amp,results,flush=True);save()
    for i,z in enumerate(zs):
        if np.any(chosen):z['world']=np.stack(list(eval_frames(z,range(len(z['times'])),chosen)))
        block=prev.prev.field.Block(z,cfg,1)
        data=block.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        data['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),r))
        report['final'].append(data);save()
        np.savez_compressed(out/f'final-six-{i}.npz',**z)
        print('WHOLE_PATCH_FINAL',i,json.dumps(data),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
