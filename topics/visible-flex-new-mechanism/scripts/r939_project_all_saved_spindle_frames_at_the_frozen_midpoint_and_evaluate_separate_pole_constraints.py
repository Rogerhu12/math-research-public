"""Freeze the true midpoint field and apply Hodge-position increments with full nonlinear geometry checks."""
import json,sys
from pathlib import Path
from fractions import Fraction
import numpy as np
import r939_project_the_true_rotated_differentials_of_a_thick_spindle_movie_onto_integrable_cartesian_sphere_changes as hodge
import r939_choose_a_true_induced_reference_and_couple_both_cartesian_frames_on_the_complete_two_pole_sphere_family as prior


field=hodge.world
mod=field.mod


class Pieces:
    def __init__(self,s,u,bound,tref,plan,coef):
        self.params=s;self.body=hodge.Basis(s,u,bound,plan['radial'],plan['angular'],quadrature=False)
        n=coef.shape[1];na=plan['angular']
        grid=np.linspace(-1,1,n//na)
        radial=np.exp(-((grid[:,None]-np.linspace(-1,1,5))/.45)**2)
        radial=np.repeat(radial/radial.sum(axis=1,keepdims=True),na,axis=0)
        center=np.linspace(0,1,len(coef));tem=np.column_stack([1-center,center])
        # The 30 physical updates add exactly to the raw global projected position update.
        self.D=np.zeros((len(coef),n,30,3))
        for i in range(5):
            for j in range(2):
                for k in range(3):
                    l=6*i+3*j+k
                    self.D[:,:,l,k]=coef[:,:,k]*tem[:,j,None]*radial[None,:,i]
        self.phi=[np.array([(sg*s>=bound).astype(float)]) for sg in [-1,1]]
        self.tref=tref;self.n_time=plan['temporal'];self.m=30
        if np.max(abs(self.D.sum(axis=2)-coef))>1e-10:raise ValueError('whole Hodge direction split')
        self.tau=0.;self.current=None

    @staticmethod
    def time(t):return np.ones(1)

    def pieces(self,j,p):
        h=hodge.temporal(self.tau,self.tref,self.n_time)
        self.current=np.einsum('t,tnmc->nmc',h,self.D).reshape(self.body.n,-1)

    def columns(self,ids):
        return np.stack([(b[ids]@self.current).reshape(len(ids),self.m,3) for b in self.body.fields])

    def combined(self,x):
        return np.einsum('tnmc,m->tnc',self.D,x)


def direction(blocks,tref,plan,seed):
    allA=[];allV=[];allK=[]
    for block in blocks:
        pc=mod.native.b.POLE;g=block.reference(tref)
        M=Pieces(np.r_[block.s,-pc,pc],np.r_[block.u,0.,0.],block.bound,tref,plan,seed)
        for t,j,p,n in zip(block.ts,block.j,block.p,block.n):
            M.tau=t
            A,b,k=field.old.frame_rows(j,g,M,p,n,t,block.cfg['target_reach'],block.cfg['cuts'])[:3]
            Y,f=field.joint.remote(j,p,n,M,t,block.cfg['target_reach'],block.cfg['cuts'][2]//2)
            allA.extend([A,Y]);allV.extend([b,f]);allK.extend([k,np.full(len(f),3)])
            if t==0:
                Y,f=field.joint.diameter_rows(j,p,n,M,t,24)
                allA.append(Y);allV.append(f);allK.append(np.full(len(f),4))
    A=np.vstack(allA);v=np.concatenate(allV);k=np.concatenate(allK)
    g0=float(v[k==0].max())
    x,r=field.joint.optimize(A,v,k,np.full(M.m,1.4),
                             [max(.01,g0-.065),1.315,0.,1.32,7.26])
    return M.combined(x),x,r


def save(out,report,layers):
    (out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    np.savez_compressed(out/'global_projection_steps.npz',**{f'coef_{i}':x for i,(_,x) in enumerate(layers)})


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    mod.native.fit.f.wide.setup(.048);tref=cfg['frozen_time']
    src=[np.load(Path('induced')/f'final-six-{i}.npz') for i in range(3)]
    report=dict(original=[],stages=[],final=[],fixed_reference_time=tref,
                reference='the physical immersion at the fixed half-time of the previous run; all spatial updates vanish exactly at that time')
    layers=[]
    prior_summary=json.loads((Path('partial')/'summary.json').read_text())
    report['original']=prior_summary['original']
    report['original_reused_from']=cfg['partial_run']
    report['base_layers_reused']=0
    for z in src:
        idx=np.flatnonzero(z['times']==tref)
        if len(idx)!=1 or not np.array_equal(mod.metrics(z['world'][idx])[0],z['reference']):
            raise ValueError('different true reference')
    save(out,report,layers);print('FROZEN_HALF',json.dumps(report['original']),flush=True)
    blocks=[field.Block(z,cfg,cfg['train_time_skip']) for z in src[:2]]
    for st,plan in enumerate(cfg['plans']):
        now=[b.evaluate((b.j,b.p,b.n),tref) for b in blocks]
        base=prior.score(now)
        coef,fact=hodge.fit(blocks,tref,plan)
        np.savez_compressed(out/f'projection-{st}.npz',coefficients=coef)
        report.setdefault('committed_projections',[]).append(dict(stage=st,plan=plan,linear=fact))
        save(out,report,layers)
        print('PROJECTION_CHECKPOINT',st,json.dumps(fact),flush=True)
        guarded,x,lp=direction(blocks,tref,plan,coef)
        np.savez_compressed(out/f'guarded-{st}.npz',coefficients=guarded,component_weights=x)
        report['stages'].append(dict(plan=plan,projection=fact,lp=lp,guard_coefficients=x.tolist(),trials=[],selected=None))
        row=report['stages'][-1];best=base;winner=None
        for name,d in [('global',coef),('geometry-constrained',guarded)]:
            if abs(d).max()<1e-10:continue
            delta=[hodge.increments(b,tref,plan,d) for b in blocks]
            for h in cfg['amplitudes']:
                proposal=[(b.j+h*step,b.p,b.n) for b,step in zip(blocks,delta)]
                rr=[b.evaluate(w,tref) for b,w in zip(blocks,proposal)]
                val=prior.score(rr)
                row['trials'].append(dict(branch=name,amplitude=h,score=val,reads=rr))
                if val<best-1e-7 and max(max(r['balls']) for r in rr)<.00020:
                    best=val;winner=(name,h,d,proposal)
            del delta
        if winner is not None:
            name,h,d,sets=winner
            row['selected']=[name,h];layers.append((plan,h*d))
            for b,ss in zip(blocks,sets):b.accept(ss)
        save(out,report,layers)
        print('HODGE_FINITE',st,json.dumps([fact,lp,row['selected'],[[r['branch'],r['amplitude'],r['score']] for r in row['trials']]]),flush=True)
    for i,z in enumerate(src):
        b=field.Block(z,cfg,1);g=b.reference(tref).copy()
        for plan,c in layers:
            b.j+=hodge.increments(b,tref,plan,c)
        if not np.array_equal(b.reference(tref),g):raise ValueError('midpoint changed during fixed metric refinement')
        result=b.evaluate((b.j,b.p,b.n),tref)
        p0=b.p[0];p1=b.p[-1];a=prior.anchor
        d1,_=a.diameter(a.cloud(p1));_,d0=a.diameter(a.cloud(p0))
        mark=float(Fraction(d1-d0-4,2*a.UNIT))-1e-10
        result['endpoint']=a.transfer(b.j[0,0],b.j[-1,0],b.s,b.u,b.p[[0,-1]],mark)
        result['change']=float(np.linalg.norm(b.j[:,0]-z['world'][:,0],axis=-1).max())
        result['all_time_peaks']=[mod.read(j[None],g)[0]['max'] for j in b.j]
        report['final'].append(result)
        np.savez_compressed(out/f'final-six-{i}.npz',world=b.j,poles=b.p,pole_normals=b.n,s=b.s,u=b.u,times=b.ts,reference=g,reference_time=tref)
        save(out,report,layers)
        print('HODGE_END',i,json.dumps(result),flush=True)


if __name__=='__main__':main()
