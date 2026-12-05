"""Transfer the full eleven-layout spindle to meridian endpoint fields and evaluate their complete physical two-jets."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r939_close_the_radial_speeds_and_transverse_projections_of_the_full_spindle_using_a_periodic_three_vector_endpoint_equation as mer
import r939_recover_ten_complete_spindle_worlds_and_test_integrable_polar_projections_with_the_actual_curvature_and_normal_balls as polar

prev=mer.prev
core=mer.fit.core
tr=mer.tr


class Frame:
    def __init__(self,t,s,u,Y,H,p,n,interp,times,controls):
        self.t,self.s,self.u,self.Y,self.H,self.p,self.n=float(t),s,u,Y,H,p,n
        self.P=core.cap.tangent(Y);self.C=tr(np.linalg.inv(np.linalg.cholesky(H)))
        c=mer.at_time(t,times,controls)
        self.raw=[interp.read(v) for v in c]
        self.phi=np.stack((np.ones_like(u),np.cos(u),np.sin(u)),axis=1)
        self.du=np.stack((np.zeros_like(u),-np.sin(u),np.cos(u)),axis=1)
        self.uu=np.stack((np.zeros_like(u),-np.cos(u),-np.sin(u)),axis=1)
        self.bump=[]

    def add_bumps(self,rows):
        self.bump=[prev.patch.focal.patch(row,self.t,self.s,self.u) for row in rows]

    def directions(self,ids):
        out=[]
        for raw in self.raw:
            y=raw[:,ids]
            for time in (1-self.t,self.t):
                for k in range(3):
                    a=time*self.phi[ids,k,None];b=time*self.du[ids,k,None];c=time*self.uu[ids,k,None]
                    out.append(np.stack((a*y[0],a*y[1],a*y[2]+b*y[0],a*y[3],
                                         a*y[4]+b*y[1],a*y[5]+2*b*y[2]+c*y[0])))
        out.extend([b[:,ids] for b in self.bump])
        return np.stack(out)

    def change(self,x):
        y=self.Y.copy();w=x[:12].reshape(2,2,3)
        for m,raw in enumerate(self.raw):
            co=(1-self.t)*w[m,0]+self.t*w[m,1]
            a,b,c=(f@co for f in (self.phi,self.du,self.uu))
            y+=raw*a[None,:,None]
            y[2]+=raw[0]*b[:,None];y[4]+=raw[1]*b[:,None]
            y[5]+=2*raw[2]*b[:,None]+raw[0]*c[:,None]
        for a,b in zip(x[12:],self.bump):
            if a:y+=a*b
        return y

    def read(self,x,r,balls):
        y=self.change(x);I=core.cap.metric(y)
        error=core.fast_metric(y,self.H);i=int(np.argmax(error));K=core.prev.shape.principal(y)[0]
        k,m=np.unravel_index(np.argmax(abs(K)),K.shape)
        gap=None if self.p is None or not balls else float(core.prev.prev.pair_gap(y,self.p,self.n,r))
        return dict(e=float(error[i]),point=[self.t,float(self.s[i]),float(self.u[i])],
                    k=float(abs(K[k,m])),k_point=[self.t,float(self.s[k]),float(self.u[k]),float(K[k,m])],
                    radial=float(np.max(abs(I[:,0,0]/self.H[:,0,0]-1))),
                    mixed=float(np.max(abs((I[:,0,1]-self.H[:,0,1])/np.sqrt(self.H[:,0,0]*self.H[:,1,1])))),
                    angular=float(np.max(abs(I[:,1,1]/self.H[:,1,1]-1))),ball=gap)

    def geometry(self,r,cfg):
        ev,V,P,I,N=core.prev.shape.principal(self.Y)
        mat=[];rhs=[]
        for col,sg in ((0,-1),(1,1)):
            kk=sg*ev[:,col]
            ids=np.unique(np.r_[np.flatnonzero(kk>cfg['k_hard'])[::2],np.argsort(kk)[-cfg['rays']:]])
            ids=ids[kk[ids]>cfg['k_floor']]
            if not len(ids):continue
            v=V[ids,:,col];pv=(P[ids]@v[:,:,None])[:,:,0]
            y=self.Y[:,ids];vv=y[3]*v[:,0,None]**2+2*y[4]*v.prod(axis=1)[:,None]+y[5]*v[:,1,None]**2
            tang=np.linalg.solve(I[ids],tr(P[ids])@vv[:,:,None])[:,:,0]
            d=self.directions(ids)
            second=(d[:,3]*v[:,0,None]**2+2*d[:,4]*v.prod(axis=1)[:,None]+d[:,5]*v[:,1,None]**2
                    -d[:,1]*tang[:,0,None]-d[:,2]*tang[:,1,None])
            first=d[:,1]*v[:,0,None]+d[:,2]*v[:,1,None]
            row=(sg*np.einsum('qij,ij->iq',second,N[ids])-2*kk[ids,None]*np.einsum('qij,ij->iq',first,pv))
            mat.append(row);rhs.append((kk[ids],True))
        if self.p is not None:
            _,X,N=core.prev.prev.elastic.balls.frame(self.Y,self.p,self.n)
            d,j=cKDTree(X-r*N).query(X+r*N,k=2)
            all_ids=np.arange(len(X));take=(j[:,0]==all_ids).astype(int)
            j=j[all_ids,take];d=d[all_ids,take];first=np.argsort(d)[:cfg['rays']];last=j[first];dist=d[first]
            if np.any(dist<1e-13):raise ValueError('coincident opposed centers')
            V=(X[first]+r*N[first]-X[last]+r*N[last])/dist[:,None]
            row=np.zeros((len(first),12+len(self.bump)))
            for ids,sign in ((first,-1),(last,1)):
                sel=np.flatnonzero(ids<len(self.s))
                if not len(sel):continue
                idx=ids[sel];J=self.directions(idx)
                tang=np.linalg.solve(I[idx],tr(P[idx])@V[sel,:,None])[:,:,0]
                jj=J[:,1]*tang[:,0,None]+J[:,2]*tang[:,1,None]
                row[sel]+=sign*np.einsum('qij,ij->iq',J[:,0],V[sel])+r*np.einsum('qij,ij->iq',jj,N[idx])
            mat.append(row);rhs.append((2*r-dist,False))
        return mat,rhs

    def metric(self,x,keep):
        Q=core.cap.tangent(self.change(x));B=self.P@self.C;D=(Q-self.P)@self.C
        A=tr(B)@B-np.eye(2)+tr(D)@B+tr(B)@D
        out=[];rhs=[]
        for sg in (-1,1):
            E=sg*A+max(sg,0)*(tr(D)@D)
            w,V=np.linalg.eigh(E);v=w[:,1];ids=np.argsort(v)[-keep:]
            d=(self.C[ids]@V[ids,:,1,None])[:,:,0]
            P=(2*(sg*self.P[ids]+max(sg,0)*(Q[ids]-self.P[ids]))@d[:,:,None])[:,:,0]
            delta=self.directions(ids);dv=delta[:,1]*d[:,0,None]+delta[:,2]*d[:,1,None]
            row=np.einsum('qij,ij->iq',dv,P)
            out.append(row);rhs.append(row@x-v[ids])
        return out,rhs


def scan(groups,x,r,balls):
    rows=[]
    for g in groups:
        q=[f.read(x,r,balls) for f in g]
        e=max(q,key=lambda a:a['e']);k=max(q,key=lambda a:a['k'])
        gap=[v['ball'] for v in q if v['ball'] is not None]
        rows.append(dict(e=e['e'],point=e['point'],k=k['k'],k_point=k['k_point'],ball=max(gap) if gap else None,
                         **{z:max(v[z] for v in q) for z in ('radial','mixed','angular')}))
    return rows


def frames(z,knots,times,control):
    ip=mer.Interpolator(z['s'],z['u'],knots,control.shape[3])
    H=tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
    return [Frame(t,z['s'],z['u'],y,h,p,n,ip,times,control)
            for t,y,h,p,n in zip(z['times'],z['physical_world'],H,z['poles'],z['pole_normals'])]


def make_bumps(all_frames,model,cfg):
    options=[]
    for f in all_frames:
        if f.t<=.73:continue
        ev,V,P,I,N=core.prev.shape.principal(f.Y)
        col=np.argmax(abs(ev),axis=1);points=np.arange(len(col));k=ev[points,col]
        for i in np.argsort(abs(k))[-8:]:
            allow=model.pole-.62*model.S-abs(f.s[i])
            if abs(k[i])>cfg['bump_threshold'] and allow>.009:
                d=I[i]@V[i,:,col[i]]
                options.append((float(abs(k[i])),f.t,f.s[i],f.u[i],k[i],d,N[i],allow))
    options.sort(key=lambda x:-x[0]);selected=[]
    for ab,t,s,u,k,d,n,allow in options:
        if any(abs(s-z[0])<.023 and abs(np.angle(np.exp(1j*(u-z[1]))))<.17 and abs(t-z[2])<.09 for z in selected):continue
        selected.append([s,u,t,min(.047,.86*allow),.32,min(.20,.9*abs(t-.5)),*d,*n,-np.sign(k)*(ab-1.367)])
        if len(selected)==cfg['max_bumps']:break
    return np.asarray(selected).reshape(-1,12)


def exchange(all_frames,n,cfg,out):
    aa=[];bb=[]
    for f in all_frames:
        if f.t==.5:continue
        mats,off=f.geometry(cfg['radius'],cfg)
        for m,(b,k) in zip(mats,off):
            aa.append(m);bb.append((b,k))
    run=[]
    for gate in cfg['gates']:
        x=np.zeros(n)
        A=[np.column_stack((m,-m,np.zeros(len(m)))) for m in aa]
        b=[(gate if k else 0)-v for v,k in bb]
        A.append(np.r_[np.ones(12),np.zeros(n-12),np.ones(12),np.zeros(n-12),0][None,:]);b.append(np.array([1.5]))
        for cycle in range(cfg['exchange']):
            for f in all_frames:
                if f.t==.5:continue
                rows,rhs=f.metric(x,cfg['rays'])
                for m,o in zip(rows,rhs):
                    A.append(np.column_stack((m,-m,-np.ones(len(m)))));b.append(o)
            M=np.vstack(A);rhs=np.concatenate(b);bounds=[(0,1)]*n+[(0,1)]*12+[(0,0)]*(n-12)+[(0,1)]
            lp=linprog(np.r_[np.zeros(2*n),1.],A_ub=M,b_ub=rhs,bounds=bounds,method='highs')
            if not lp.success:
                run.append(dict(k=gate,cycle=cycle,status=int(lp.status)));break
            x=lp.x[:n]-lp.x[n:2*n]
            run.append(dict(k=gate,cycle=cycle,status=0,eps=float(lp.fun),x=x.tolist()))
            np.savez_compressed(out/f'endpoint-finite-exchange-{gate}-{cycle}.npz',A=M,b=rhs,solution=lp.x)
            if cycle and np.max(abs(last-x))<1e-8:break
            last=x.copy()
        if any(p['k']==gate and p['status']==0 for p in run):break
    return run

def run(cfg,out):
    current=mer.Current(cfg)
    report=dict(source=47516713727,steps=[],trials=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    knots,times,control=mer.build(current,cfg,out,report,save)
    print('WHOLE_MERIDIAN_ROOTS',json.dumps(report['roots']),flush=True)
    groups=[];archives=[]
    for i in range(11):
        z=prev.patch.portable.arrays(f'polar/complete-integrable-spindle-{i}.npz')
        groups.append(frames(z,knots,times,control));archives.append(z)
    for k in ('known','new'):
        z=prev.patch.portable.arrays(f'polar/{k}-current-sector.npz');fs=[]
        for t in np.unique(z['t']):
            ids=np.flatnonzero(z['t']==t);s=z['s'][ids];u=z['u'][ids]
            ip=mer.Interpolator(s,u,knots,control.shape[3])
            fs.append(Frame(t,s,u,z['physical_world'][:,ids],z['fixed_metric'][ids],None,None,ip,times,control))
        groups.append(fs)
    nr,na=cfg['north_grid'];a=np.arange(nr)[:,None];b=np.arange(na)[None,:]
    s=(6.108+.108*(a+.416+.186*np.sin(1.39*b))/nr).ravel()
    u=(5.25+.78*(b+.39+.181*np.cos(1.78*a))/na).ravel()
    ip=mer.Interpolator(s,u,knots,control.shape[3]);north=[]
    for t in cfg['north_times']:
        ys=[];hs=[]
        for ids in np.array_split(np.arange(len(s)),4):
            y,H,_,_=current.read(t,s[ids],u[ids]);ys.append(y);hs.append(H)
        north.append(Frame(t,s,u,np.concatenate(ys,axis=1),np.concatenate(hs),None,None,ip,times,control))
    groups.append(north);all_frames=[f for g in groups for f in g]
    bump=make_bumps(all_frames,current.model,cfg);n=12+len(bump)
    for f in all_frames:f.add_bumps(bump)
    np.savez_compressed(out/'actual-normal-bump-data.npz',rows=bump)
    zero=np.zeros(n);selected=zero.copy()
    report['start']=scan(groups,zero,cfg['radius'],True);save()
    report['individual_modes']=[]
    for m in range(2):
        x=zero.copy();x[6*m]=1;x[6*m+3]=1
        report['individual_modes'].append(scan([groups[3],groups[9],groups[10],groups[-1]],x,cfg['radius'],True))
        save()
    print('INDIVIDUAL_MERIDIAN_COMPONENTS',json.dumps(report['individual_modes']),flush=True)
    olde=max(f['e'] for f in report['start']);oldk=max(f['k'] for f in report['start'])
    targets=list(cfg['gates'])
    # Last gate always admits zero unless a true initial opposed-ball requirement is already violated.
    cfg['gates']=targets+[max(oldk+1e-7,targets[-1]+1e-7)]
    report['steps']=exchange(all_frames,n,cfg,out);save()
    print('MERIDIAN_SPATIAL_EXCHANGE',json.dumps(report['steps']),flush=True)
    unique=[]
    for v in reversed(report['steps']):
        if v['status']!=0:continue
        c=np.asarray(v['x'])
        if all(np.linalg.norm(c-p)>1e-8 for p in unique):unique.append(c)
    for cand in unique:
        for scale in cfg['scales']:
            x=scale*cand
            values=scan(groups,x,cfg['radius'],False)
            e=max(z['e'] for z in values);k=max(z['k'] for z in values)
            trial=dict(scale=scale,e=e,k=k);report['trials'].append(trial);save()
            if e>=olde-5e-7 or k>oldk+1e-7:continue
            ball=max(float(core.prev.prev.pair_gap(f.change(x),f.p,f.n,cfg['radius'])) for f in all_frames if f.p is not None)
            trial['ball']=ball;save()
            if ball>0:continue
            selected=x;trial['accepted']=True
            np.savez_compressed(out/'selected-physical-meridian-fields.npz',x=x,bumps=bump);save();break
        if np.any(selected):break
    report['final']=scan(groups,selected,cfg['radius'],True)
    print('ELEVEN_MERIDIAN_MOVIES',json.dumps(dict(start=report['start'],final=report['final'],trials=report['trials'])),flush=True)
    save()
    np.savez_compressed(out/'selected-physical-meridian-fields.npz',x=selected,bumps=bump)
    for i,(g,z) in enumerate(zip(groups,archives)):
        z['physical_world']=np.stack([f.change(selected) for f in g])
        np.savez_compressed(out/f'physical-meridian-spindle-{i}.npz',**z)
    for tag,g in zip(('known','south','north'),groups[11:]):
        np.savez_compressed(out/f'{tag}-meridian-sector.npz',t=np.concatenate([np.full(len(f.s),f.t) for f in g]),
            s=np.concatenate([f.s for f in g]),u=np.concatenate([f.u for f in g]),fixed_metric=np.concatenate([f.H for f in g]),
            physical_world=np.concatenate([f.change(selected) for f in g],axis=1))
    z=polar.held_geometry(current.movie,current.local,cfg,current.sector_settings)
    B=mer.fit.SpatialBasis(current.model,z['s'],z['u'],current.settings)
    z['physical_world']+=np.stack([B.jets(t,current.c) for t in z['times']])
    held=frames(z,knots,times,control)
    for f in held:f.add_bumps(bump)
    report['held_before']=scan([held],zero,cfg['radius'],True)[0]
    report['held_after']=scan([held],selected,cfg['radius'],True)[0]
    z['physical_world']=np.stack([f.change(selected) for f in held])
    np.savez_compressed(out/'physical-meridian-spindle-11.npz',**z)
    from flint import arb,ctx
    ctx.prec=144
    motion=[]
    for time,idx in ((0,0),(1,-1)):
        total=arb(0)
        for m in range(2):
            maxv=max(sum(arb(float(x))**2 for x in v).sqrt().upper() for v in control[idx,m].reshape(-1,3))
            co=selected[:12].reshape(2,2,3)[m,time]
            total+=maxv*(abs(arb(float(co[0])))+(arb(float(co[1]))**2+arb(float(co[2]))**2).sqrt())
        for b,x in zip(bump,selected[12:]):
            total+=abs(arb(float(x)))*prev.patch.focal.endpoint_bound([b],time)
        motion.append(total)
    report['endpoint']=dict(start=str(motion[0]),end=str(motion[1]),D0_upper=str(arb('7.152916958')+2*motion[0]),
        D1_lower=str(arb('8.182452204')-2*motion[1]),unmarked_lower=str(arb('.514767617')-sum(motion)),
        material_lower='2.288903162')
    save();print('NEW_TWELFTH_MERIDIAN_WORLD',json.dumps(dict(held0=report['held_before'],
        held1=report['held_after'],end=report['endpoint'])),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
