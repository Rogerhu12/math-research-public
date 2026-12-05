"""Repair a finite physical transition sector using a complete radial and angular curvature field, with no change of material reference."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r939_select_and_insert_rigid_reference_patches_on_the_corrected_eight_layout_spindle_family as io

patch=io.patch
core=io.core
T=patch.tr


class Movie:
    def __init__(self,cfg):
        self.base=patch.Movie(cfg['plans']);self.base.restore_motion('motion')
        with np.load('patches/accepted-patch-weights.npz') as f:
            self.parts=[(patch.Patch(self.base,c,r),a) for c,r,a in zip(f['centers'],f['rotations'],f['weights']) if a]

    def from_saved(self,t,s,u,Y):
        s,u=np.broadcast_arrays(s,u);s=s.ravel();u=u.ravel()
        a,_=self.base.chart(t,s,u)
        Z=self.base.model.read(.5,a[0,:,0],a[0,:,1]);v=patch.compose(Z,a)
        out=Y.copy()
        for p,alpha in self.parts:
            loc=patch.material_window(s,u,p.c);ids=np.flatnonzero(loc[0]>0)
            if len(ids):
                delta,_,_=p.delta(t,s[ids],u[ids],Y[:,ids],v[:,ids],loc[:,ids],alpha)
                out[:,ids]+=delta
        return out,core.cap.metric(v)

    def new_field(self,t,s,u):
        Y,p,n,_=self.base.read(t,s,u,False)
        j,g=self.from_saved(t,s,u,Y)
        return j,g,p,n


def time_gate(t):
    x=np.clip((t-.78)/(.97-.78),0.,1.)
    return float(x**3*(10+x*(-15+6*x)))


def axis_basis(x,centers,step):
    b=BSpline.basis_element(np.arange(5,dtype=float),extrapolate=False)
    z=(x[:,None]-centers[None,:])/step+2
    return [np.nan_to_num(b.derivative(j)(z),nan=0.)/step**j for j in range(3)]


class Slice:
    def __init__(self,t,s,u,j,g,p,n,cfg,full):
        self.t=float(t);self.s=s;self.u=u;self.j=j;self.g=g;self.p=p;self.n=n;self.full=full
        rc=np.asarray(cfg['sc']);ac=np.asarray(cfg['uc']);sw=cfg['ds'];uw=cfg['du']
        self.ids=np.flatnonzero((s>rc[0]-2*sw)&(s<rc[-1]+2*sw)&(u%(2*np.pi)>ac[0]-2*uw)&(u%(2*np.pi)<ac[-1]+2*uw)&(time_gate(t)>0))
        ss=axis_basis(s[self.ids],rc,sw);uu=axis_basis(u[self.ids]%(2*np.pi),ac,uw)
        self.B=np.stack([time_gate(t)*(ss[i][:,:,None]*uu[k][:,None,:]).reshape(len(self.ids),len(rc)*len(ac))
                         for i,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])

    def changed(self,c):
        if not len(self.ids) or not np.any(c):return self.j
        out=self.j.copy();out[:,self.ids]+=self.B@c
        return out

    def assess(self,c,r,contact):
        j=self.changed(c);K=core.prev.shape.principal(j)[0]
        i,col=np.unravel_index(np.argmax(abs(K)),K.shape)
        e=core.fast_metric(j,self.g);q=int(np.argmax(e))
        gap=core.prev.prev.pair_gap(j,self.p,self.n,r) if self.full and contact else -1.
        return [float(abs(K[i,col])),float(e[q]),float(gap)], [self.t,float(self.s[i]),float(self.u[i]),float(K[i,col])]

    def rows(self,cfg,base,keep):
        if not len(self.ids):return [],[],[],[]
        j=self.changed(base)[:,self.ids];G=self.g[self.ids]
        ev,V,P,g,N=core.prev.shape.principal(j);rows=[];rhs=[]
        for col,sig in ((0,-1),(1,1)):
            K=ev[:,col];top=np.argsort(sig*K)[-keep:]
            top=top[sig*K[top]>cfg['row_k_floor']]
            if not len(top):continue
            d=V[top,:,col];B=self.B[:,top];p=P[top]
            Pv=(p@d[:,:,None])[:,:,0]
            vv=j[3,top]*d[:,0,None]**2+2*j[4,top]*d.prod(axis=1)[:,None]+j[5,top]*d[:,1,None]**2
            gamma=np.linalg.solve(g[top],T(p)@vv[:,:,None])[:,:,0]
            BT=B[1]*d[:,0,None]+B[2]*d[:,1,None]
            H=B[3]*d[:,0,None]**2+2*B[4]*d.prod(axis=1)[:,None]+B[5]*d[:,1,None]**2-B[1]*gamma[:,0,None]-B[2]*gamma[:,1,None]
            A=(sig*(H[:,:,None]*N[top,None,:]-2*K[top,None,None]*BT[:,:,None]*Pv[:,None,:])).reshape(len(top),-1)
            rows.append(A);rhs.append(cfg['k_target']-sig*K[top])
        Ginv=T(np.linalg.inv(np.linalg.cholesky(G)));D=P@Ginv
        vals,vec=np.linalg.eigh(T(D)@D)
        mr=[];mb=[]
        for col,sig in ((0,-1),(1,1)):
            e=sig*(vals[:,col]-1);top=np.argsort(e)[-keep:];top=top[e[top]>cfg['row_e_floor']]
            if not len(top):continue
            d=(Ginv[top]@vec[top,:,col,None])[:,:,0]
            H=self.B[1,top]*d[:,0,None]+self.B[2,top]*d[:,1,None]
            Pv=(P[top]@d[:,:,None])[:,:,0]
            A=(sig*2*H[:,:,None]*Pv[:,None,:]).reshape(len(top),-1)
            mr.append(A);mb.append(cfg['e_limit']-e[top])
        return rows,rhs,mr,mb


def read_sources(movie,cfg):
    clouds=[];archives=[]
    for i in range(10):
        z=patch.portable.arrays(f'patches/complete-registered-patch-world-{i}.npz')
        K=T(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
        slices=[Slice(t,z['s'],z['u'],y,g,p,n,cfg,True) for t,y,g,p,n in zip(z['times'],z['physical_world'],K,z['poles'],z['pole_normals'])]
        clouds.append(slices);archives.append(z)
    q=patch.portable.arrays('focal/all-new-focal-two-jets.npz')
    saved=[];dedup=0
    for t in np.unique(q['t']):
        ids=np.flatnonzero(q['t']==t)
        # Obey a true time, not a rounded comparison time, for the optimized witnesses.
        unique=np.unique(np.column_stack((q['s'][ids],q['u'][ids])),axis=0,return_index=True)[1];dedup+=len(ids)-len(unique);ids=ids[unique]
        s=q['s'][ids];u=q['u'][ids];Y=q['actual_two_jets'][:,ids];j,g=movie.from_saved(float(t),s,u,Y)
        saved.append(Slice(t,s,u,j,g,None,None,cfg,False))
    return clouds,archives,saved,dedup


def summary(frames,c,r,contact):
    records=[f.assess(c,r,contact) for f in frames]
    values=np.array([v for v,_ in records]);idx=np.argmax(values[:,0])
    return values.max(axis=0).tolist(),records[idx][1]


def local_grid(movie,cfg):
    nr,na=cfg['held_grid'];i=np.arange(nr)[:,None];j=np.arange(na)[None,:]
    s=(-6.21+.12*(i+.403+.238*np.sin(1.913*j))/nr).ravel()
    u=(.52+.9*(j+.276+.188*np.cos(1.537*i))/na).ravel()
    out=[]
    for t in cfg['held_times']:
        jets=[];targets=[]
        for ix in np.array_split(np.arange(len(s)),4):
            y,g,p,n=movie.new_field(t,s[ix],u[ix]);jets.append(y);targets.append(g)
        out.append(Slice(t,s,u,np.concatenate(jets,axis=1),np.concatenate(targets),None,None,cfg,False))
    return out

def run(cfg,out):
    movie=Movie(cfg)
    clouds,archives,saved,dedup=read_sources(movie,cfg);groups=[*clouds,saved]
    all_frames=[f for L in groups for f in L]
    n=len(cfg['sc'])*len(cfg['uc'])*3;total=np.zeros((n//3,3))
    r=cfg['radius'];report=dict(source=47514795529,independent_source=47514951918,deduplicated=dedup,initial=[],steps=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    for L in groups:report['initial'].append(summary(L,total,r,True))
    old=np.max([a[0] for a in report['initial']],axis=0);baseline_e=old[1]
    save();print('SECTOR_INITIAL',json.dumps(report['initial']),flush=True)
    reg=[];nr=len(cfg['sc']);na=len(cfg['uc'])
    for i in range(nr):
        for j in range(na):
            for di,dj in ((0,1),(1,0)):
                if i+di>=nr or j+dj>=na:continue
                for k in range(3):
                    row=np.zeros(n);row[3*(na*i+j)+k]=1;row[3*(na*(i+di)+j+dj)+k]=-1;reg.extend([row,-row])
    reg=np.asarray(reg)
    for step in range(cfg['steps']):
        rows=[];rhs=[];record=dict(index=step,trials=[]);report['steps'].append(record)
        for f in all_frames:
            aa,bb,cc,dd=f.rows(cfg,total,cfg['rays'])
            for a,b in zip(aa,bb):rows.append(np.column_stack((a,-np.ones(len(a)))));rhs.append(b)
            for a,b in zip(cc,dd):rows.append(np.column_stack((a,np.zeros(len(a)))));rhs.append(b)
        rows.append(np.column_stack((reg,np.zeros(len(reg)))));rhs.append(cfg['diff']-reg@total.ravel())
        A=np.vstack(rows);b=np.concatenate(rhs);trust=cfg['trust']*(.7**step)
        bound=np.r_[np.column_stack((np.maximum(-trust,-cfg['max_control']-total.ravel()),np.minimum(trust,cfg['max_control']-total.ravel()))),[[-.06,1.]]]
        res=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,bounds=bound,method='highs',options={'time_limit':150})
        record.update(rows=len(b),lp_status=res.status);save()
        if not res.success:break
        delta=res.x[:-1].reshape(-1,3);record['prediction']=float(res.fun);save()
        np.savez_compressed(out/f'complete-sector-model-{step}.npz',A=A,b=b,bounds=bound,origin=total,delta=delta)
        accepted=False
        for scale in cfg['scales']:
            c=total+scale*delta
            read=[summary(L,c,r,False) for L in groups]
            val=np.max([a[0] for a in read],axis=0)
            rr=dict(scale=scale,curvature=float(val[0]),metric=float(val[1]));record['trials'].append(rr);save()
            if val[0]>=old[0]-.00005 or val[1]>baseline_e+cfg['max_e_rise']:continue
            gap=-np.inf
            for L in clouds:
                for f in L:
                    if not len(f.ids):continue
                    y=f.changed(c)
                    gap=max(gap,float(core.prev.prev.pair_gap(y,f.p,f.n,r)))
            rr['opposed']=gap
            if gap>0:continue
            accepted=True;total=c.copy();old=val;rr['accepted']=True
            np.savez_compressed(out/'accepted-sector-field.npz',controls=total,sc=cfg['sc'],uc=cfg['uc'],ds=cfg['ds'],du=cfg['du'])
            break
        save();print('SECTOR_FINITE_STEP',json.dumps(record),flush=True)
        if not accepted or old[0]<cfg['k_stop']:break
    for i,(L,z) in enumerate(zip(clouds,archives)):
        w,k=summary(L,total,r,True);report['final'].append([w,k]);save()
        z['physical_world']=np.stack([f.changed(total) for f in L])
        np.savez_compressed(out/f'complete-sector-spindle-{i}.npz',**z)
    report['final'].append(summary(saved,total,r,False))
    independent=local_grid(movie,cfg)
    report['new_sector']=[summary(independent,0*total,r,False),summary(independent,total,r,False)]
    for name,L in (('known',saved),('new',independent)):
        np.savez_compressed(out/f'{name}-sector-two-jets.npz',s=np.concatenate([f.s for f in L]),u=np.concatenate([f.u for f in L]),
            t=np.concatenate([np.full(len(f.s),f.t) for f in L]),physical_world=np.concatenate([f.changed(total) for f in L],axis=1),
            fixed_metric=np.concatenate([f.g for f in L]))
    from flint import arb,ctx
    ctx.prec=144
    shift=max(sum(arb(float(z))**2 for z in v).sqrt().upper() for v in total)
    report['endpoint']=dict(initial_upper='7.151915029',terminal_lower=str(arb('8.191918021')-2*shift),
        unmarked_lower=str(arb('.52000149')-shift),material_lower='2.288903162',terminal_move=str(shift))
    np.savez_compressed(out/'accepted-sector-field.npz',controls=total,sc=cfg['sc'],uc=cfg['uc'],ds=cfg['ds'],du=cfg['du'])
    save();print('COMPLETE_PHYSICAL_SECTOR',json.dumps(dict(final=report['final'],new=report['new_sector'],end=report['endpoint'])),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
