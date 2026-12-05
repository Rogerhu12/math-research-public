"""Cut the complete finite moving-metric cones and check the physical members of the separating spindle film."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r939_design_the_actual_initial_spindle_and_its_separating_velocity_together_before_developing_the_entire_two_cap_motion as design

lib, tr = design.lib, design.tr


def largest(a, count):
    if not len(a):return np.array([],dtype=int)
    return np.argpartition(a,-min(count,len(a)))[-min(count,len(a)):]


class Layout:
    def __init__(self, z, cfg):
        self.Z=z; self.cfg=cfg
        self.s,self.u,self.times=z['s'],z['u'],z['times']
        self.sys=design.path.Spatial(self.s,self.u,z['jets'][0],cfg)
        self.B=self.sys.B
        self.U=design.budget_basis(SimpleNamespace(Y0=z['jets'][0],system=self.sys),cfg)
        self.n=self.sys.D
        self.p0=lib.cap.tangent(z['jets'][0])

    def shift(self,t,x):
        a,b,c=x.reshape(3,-1)
        return design.field(self.U,a)+design.field(self.B,t*t*(b+(1-t)*c))

    def update(self,x):
        a,b,c=x.reshape(3,-1)
        anchor=design.field(self.U,a)
        first=design.field(self.B,b);second=design.field(self.B,c)
        return [Y+anchor+t*t*(first+(1-t)*second) for t,Y in zip(self.times,self.Z['jets'])]

    def weights(self,B,row,t):
        return sparse.hstack((row(B[0]),t*t*row(B[1]),t*t*(1-t)*row(B[1])),format='csr')

    def band(self,it,base,new,C,epsilon,sign,ids=None):
        P=lib.cap.tangent(base[it]);Q=lib.cap.tangent(base[0])
        T=lib.cap.tangent(new[it]);S=lib.cap.tangent(new[0])
        L0=tr(Q)@S+tr(S)@Q-tr(Q)@Q
        Lt=tr(P)@T+tr(T)@P-tr(P)@P
        if sign>0:
            A=tr(T)@T-(1+epsilon)*L0
        else:
            A=(1-epsilon)*tr(S)@S-Lt
        lam,vec=np.linalg.eigh(tr(C)@A@C)
        ids=largest(lam[:,1],self.cfg['band_count']) if ids is None else ids
        v=(C[ids]@vec[ids,:,1,None])[:,:,0]
        def apply(M):return design.component(M,ids,v)
        # The unshifted initial derivative is used only in the sufficient affine lower form.
        pt,p0=(2*apply(T),-2*(1+epsilon)*apply(Q)) if sign>0 else (-2*apply(P),2*(1-epsilon)*apply(S))
        db=design.differential(self.B,ids,v)
        du=design.differential(self.U,ids,v)
        a=lib.columns(du,pt+p0);b=lib.columns(db,pt)
        t=float(self.times[it])
        row=sparse.hstack((a,t*t*b,t*t*(1-t)*b),format='csr')
        return row,lam[ids,1],float(lam[:,1].max())

    def geometry(self,it,Y):
        t=float(self.times[it]);cfg=self.cfg;P=lib.cap.tangent(Y)
        K,V,_,I,N=lib.md.core.prev.shape.principal(Y)
        base=[];rhs=[]
        for j,sign in ((0,-1.),(1,1.)):
            vals=sign*K[:,j]
            ids=largest(vals,cfg['curvature_count'])
            ids=ids[vals[ids]>cfg['active_curvature']]
            if not len(ids):continue
            v=V[ids,:,j];a,b=v.T
            pv=design.component(P,ids,v)
            acc=a[:,None]**2*Y[3,ids]+2*(a*b)[:,None]*Y[4,ids]+b[:,None]**2*Y[5,ids]
            tang=np.linalg.solve(I[ids],tr(P[ids])@acc[:,:,None])[:,:,0]
            def block(B):
                Bs=[m[ids] for m in B]
                H=lib.scale(Bs[3],a*a)+lib.scale(Bs[4],2*a*b)+lib.scale(Bs[5],b*b)-lib.derivative(Bs,tang)
                return lib.columns(H,sign*N[ids])+lib.columns(lib.derivative(Bs,v),-2*vals[ids,None]*pv)
            base.append(self.weights((self.U,self.B),block,t))
            rhs.append(np.maximum(cfg['target_curvature']-vals[ids],-.008))
        r=cfg['radius']
        X=np.vstack((Y[0],self.Z['poles'][it]));norm=np.vstack((N,self.Z['pole_normals'][it]))
        plus=X+r*norm;minus=X-r*norm
        d,index=cKDTree(minus).query(plus,k=1)
        gap=2*r-d
        ids=largest(gap,cfg['contact_count']);ids=ids[gap[ids]>cfg['active_contact']]
        if len(ids):
            opp=index[ids];e=(plus[ids]-minus[opp])/np.maximum(d[ids,None],1e-12)
            if np.min(d[ids])<1e-8:raise ValueError('opposed centers meet within derivative threshold')
            def block(B):
                n=len(P);row=sparse.csr_matrix((len(ids),self.n))
                for src,sign in ((ids,-1.),(opp,1.)):
                    active=np.flatnonzero(src<n)
                    if not len(active):continue
                    h=src[active]
                    tangent=np.linalg.solve(I[h],tr(P[h])@e[active,:,None])[:,:,0]
                    sub=lib.columns(B[0][h],sign*e[active])+r*lib.columns(
                                lib.derivative([m[h] for m in B],tangent),N[h])
                    select=sparse.csr_matrix((np.ones(len(active)),(active,np.arange(len(active)))),
                                              shape=(len(ids),len(active)))
                    row=row+select@sub
                return row
            base.append(self.weights((self.U,self.B),block,t))
            rhs.append(np.maximum(cfg['target_contact']-gap[ids],-.0006))
        return base,rhs

    def stats(self,fields):
        P=lib.cap.tangent(fields[0]);C=design.whiten(fields[0])
        original=self.sys.C;self.sys.C=C
        rows=[]
        for j,Y in enumerate(fields):
            rows.append(self.sys.summary(Y,self.Z['poles'][j],self.Z['pole_normals'][j],True))
        self.sys.C=original
        W=lib.cap.tangent(self.Z['velocity'])@C
        p=P@C
        rates=np.linalg.eigvalsh(tr(p)@W+tr(W)@p)
        return dict(e=max(z['e'] for z in rows),k=max(z['k'] for z in rows),
                    ball=max(z['ball'] for z in rows),rate=float(abs(rates).max()),
                    k0=rows[0]['k'],frames=rows)


def summarize(values):
    return {key:max(a[key] for a in values) for key in ('e','k','ball','rate','k0')}


def one_step(layouts,controls,stage,out,report,save):
    cfg=layouts[0].cfg;n=layouts[0].n
    old=[z.update(controls) for z in layouts];stats=summarize([z.stats(o) for z,o in zip(layouts,old)])
    eps=stats['e']-cfg['request_drop']
    anchors=[design.whiten(fields[0]) for fields in old]
    A=[];b=[];flags=[]
    for z,fields in zip(layouts,old):
        for it,Y in enumerate(fields):
            mats,rhs=z.geometry(it,Y)
            A.extend(mats);b.extend(rhs);flags.extend([cfg['geometry_slack']]*len(mats))
    x=np.zeros_like(controls); rec=dict(before=stats,models=[],trials=[])
    bounds=[]
    for j,(trust,limit) in enumerate(zip(cfg['cone_trust'],cfg['cone_limit'])):
        q=controls[j*n:(j+1)*n]
        bounds.extend(zip(np.maximum(-trust,-limit-q),np.minimum(trust,limit-q)))
    bounds.append((-.1,.3))
    best_x=None;best_sup=np.inf
    for cut in range(cfg['cone_cycles']):
        evaluation=[z.update(controls+x) for z in layouts]
        worst=-np.inf
        for z,base,new,C in zip(layouts,old,evaluation,anchors):
            for it in range(1,len(z.times)):
                for sign in (-1,1):
                    row,val,peak=z.band(it,base,new,C,eps,sign)
                    worst=max(worst,peak)
                    A.append(row);b.append(np.asarray(row@x)-val);flags.append(1.)
        if worst<best_sup-1e-9 or best_x is None:
            best_x=x.copy();best_sup=worst
        mat=sparse.vstack([sparse.hstack((a,-flag*np.ones((a.shape[0],1))),format='csr')
                           for a,flag in zip(A,flags)],format='csr')
        rhs=np.concatenate(b)
        sparse.save_npz(out/f'finite-cones-{stage}-latest.npz',mat)
        np.savez_compressed(out/f'finite-cones-{stage}-rhs.npz',rhs=rhs,center=controls,
                            last_trial=x,epsilon=eps,bounds=np.asarray(bounds))
        sol=linprog(np.r_[np.zeros(len(x)),1.],A_ub=mat,b_ub=rhs,
                    bounds=bounds,method='highs',options={'time_limit':cfg['lp_seconds']})
        rec['models'].append(dict(cut=cut,rows=len(rhs),true_cone_sup=worst,status=int(sol.status),
                       objective=float(sol.fun) if sol.success else None))
        report['active']=rec;save()
        if not sol.success:break
        x=sol.x[:-1]
        if worst-sol.fun<1e-5 and cut>0:break
    # An LP candidate is new even when the last cut loop is exhausted.
    options=[('last',x)]
    if best_x is not None and np.linalg.norm(best_x-x)>1e-9:options.append(('envelope',best_x))
    winner=None;best=stats['e']
    for source,dx in options:
        if not np.any(dx):continue
        for scale in cfg['cone_scales']:
            trial=controls+scale*dx
            result=[z.stats(z.update(trial)) for z in layouts]
            cur=summarize(result)
            rec['trials'].append(dict(source=source,scale=scale,**cur))
            if (cur['e']<best-1e-6 and cur['k']<=stats['k']+.00025
                    and cur['ball']<=stats['ball']+.000015 and cur['k0']<=cfg['initial_k_gate']):
                winner=trial.copy();best=cur['e'];rec['selected']=dict(source=source,scale=scale,**cur)
    report.pop('active',None);report['steps'].append(rec);save()
    print('SEPARATING_SPINDLE_FINITE_CONE_STEP',json.dumps(dict(stage=stage,before=stats,
             selected=rec.get('selected'),models=rec['models'],best_trial=min(
             (o['e'] for o in rec['trials']),default=stats['e']))),flush=True)
    return winner


def run(cfg,out):
    rep=dict(parent=47530381381,steps=[],layouts=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save()
    layouts=[Layout(design.arrays(f'designfilm/designed-actual-spindle-film-{i}.npz'),cfg) for i in range(4)]
    x=np.zeros(3*layouts[0].n)
    for j in range(cfg['finite_steps']):
        trial=one_step(layouts[:2],x,j,out,rep,save)
        if trial is None:break
        x=trial;np.save(out/'accepted-spindle-finite-cones.npy',x)
    np.save(out/'accepted-spindle-finite-cones.npy',x)
    for i,z in enumerate(layouts):
        fields=z.update(x);result=z.stats(fields);rep['layouts'].append(result)
        P=lib.cap.tangent(fields[0]);G=tr(P)@P
        np.savez_compressed(out/f'physical-moving-initial-and-cap-film-{i}.npz',jets=np.stack(fields),
             G=G,s=z.s,u=z.u,times=z.times,poles=z.Z['poles'],pole_normals=z.Z['pole_normals'],velocity=z.Z['velocity'])
        save();print('SPINDLE_FINITE_CONE_LAYOUT',json.dumps(dict(layout=i,**{k:v for k,v in result.items() if k!='frames'})),flush=True)
    rep['maximum_initial_control']=design.peak_control(x[:layouts[0].n]);save()


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
