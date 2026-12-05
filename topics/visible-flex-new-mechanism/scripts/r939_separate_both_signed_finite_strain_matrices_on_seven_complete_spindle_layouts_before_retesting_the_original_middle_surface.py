"""Separate the complete finite two-by-two strain model on all seven restored spindle layouts."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import linprog

import r939_move_a_true_cartesian_spindle_field_and_two_forward_labels_against_the_frozen_induced_metric_of_the_six_layout_middle_surface as move

cap,engine,portable,tr,mul=move.cap,move.engine,move.portable,move.tr,move.mul


def sym(q):return q+tr(q)


def metric_gradient(j):
    P=cap.tangent(j);ps=np.stack([j[3],j[4]],axis=-1);pu=np.stack([j[4],j[5]],axis=-1)
    return tr(P)@P,sym(tr(P)@ps),sym(tr(P)@pu)


def restore_table(model):
    with np.load('accepted/design-reference-only.npz') as f:
        ss=f['s'];g=f['g']
    table=move.ReferenceTable.__new__(move.ReferenceTable)
    table.s=ss;table.splines=[]
    na=g.shape[1];pad=5
    u=np.arange(-pad,na+pad)*2*np.pi/na
    for i,j in ((0,0),(0,1),(1,1)):
        table.splines.append(RectBivariateSpline(ss,u,np.pad(g[:,:,i,j],((0,0),(pad,pad)),mode='wrap'),s=0))
    return table


class Cloud:
    def __init__(self,cfg,model,table,z):
        self.s=z['s'];self.u=z['u'];self.t=z['times'];self.Y=z['physical_world'];self.pos=z['poles'];self.normal=z['pole_normals']
        self.M=z['mapped_material'];self.J=z['label_jac'];self.G=z['fixed_anchor_at_mapped_point']
        self.Gs=np.stack([table.read(q[:,0],q[:,1],1,0) for q in self.M])
        self.Gu=np.stack([table.read(q[:,0],q[:,1],0,1) for q in self.M])
        self.b=engine.five.outer_basis(model.base,self.s,self.u,cfg['plan']);self.model=model
        self.table=table
        self.refresh()

    def refresh(self):
        self.K=tr(self.J)@self.G@self.J
        self.C=tr(np.linalg.inv(np.linalg.cholesky(self.K)))
        self.P=np.stack([cap.tangent(j) for j in self.Y])
        self.I=tr(self.P)@self.P
        self.actual=max(float(engine.fast_metric(j,g).max()) for j,g in zip(self.Y,self.K))

    def scan(self,dc,eps,nrows,cutoff):
        f=move.field_values(self.b,dc)
        rows=[];right=[];peak=-np.inf;addresses=[]
        for it,t in enumerate(self.t):
            if t==.5:continue
            w,w1,w2=move.weights(t)
            dP=w*f[1:3,:,:3].transpose(1,2,0);dQ=w1*f[0,:,3:5]+w2*f[0,:,5:7]
            L=(w1*f[1:3,:,3:5]+w2*f[1:3,:,5:7]).transpose(1,2,0)
            C=self.C[it];P=self.P[it];J=self.J[it];G=self.G[it]
            dG=self.Gs[it]*dQ[:,0,None,None]+self.Gu[it]*dQ[:,1,None,None]
            IA=self.I[it]+sym(tr(P)@dP)
            KA=self.K[it]+sym(tr(J)@G@L)+tr(J)@dG@J
            for sig in (-1,1):
                k=sig+eps
                val=sig*IA-k*KA
                if sig>0:val+=tr(dP)@dP
                if k<0:val+=(-k)*(tr(L)@G@L)
                ev,axis=np.linalg.eigh(tr(C)@val@C)
                eigen=ev[:,1];peak=max(peak,float(eigen.max()))
                selected=np.argsort(eigen)[-nrows:]
                selected=selected[eigen[selected]>cutoff]
                if len(selected)==0:continue
                V=(C[selected]@axis[selected,:,1,None])[:,:,0]
                pv=(P[selected]@V[:,:,None])[:,:,0];dv=(dP[selected]@V[:,:,None])[:,:,0]
                jv=(J[selected]@V[:,:,None])[:,:,0];lv=(L[selected]@V[:,:,None])[:,:,0]
                xy=2*w*(sig*pv+max(sig,0)*dv)
                coord=2*(G[selected]@(-k*jv+max(-k,0)*lv)[:,:,None])[:,:,0]
                B,Bs,Bu=[m[selected] for m in self.b.fields[:3]]
                D=mul(Bs,V[:,0])+mul(Bu,V[:,1])
                rr=[mul(D,xy[:,i]) for i in range(3)]
                cc=[]
                for j,g in enumerate([self.Gs[it],self.Gu[it]]):
                    scalar=-k*np.einsum('ni,nij,nj->n',jv,g[selected],jv)
                    cc.append(mul(D,coord[:,j])+mul(B,scalar))
                rr.extend([w1*m for m in cc]);rr.extend([w2*m for m in cc])
                row=sparse.hstack(rr,format='csr');rows.append(row)
                right.append(row@dc.T.ravel()-eigen[selected])
                addresses.extend([int(it),int(i),int(sig)] for i in selected)
        if not rows:return sparse.csr_matrix((0,dc.size)),np.zeros(0),peak,addresses
        return sparse.vstack(rows,format='csr'),np.concatenate(right),peak,addresses

    def geometry_model(self,cfg):
        B=self.b;rows=[];rhs=[]
        for t,j,po,no in zip(self.t,self.Y,self.pos,self.normal):
            if t in (0,.5):continue
            raw,v,_,_=move.geometry(B,j,po,no,np.eye(3),np.zeros(3*B.n),cfg['radius'],cfg['k_design'])
            rows.append(sparse.hstack([move.weights(t)[0]*raw,sparse.csr_matrix((len(v),4*B.n))],format='csr'));rhs.append(v)
        return sparse.vstack(rows,format='csr'),np.concatenate(rhs)

    def physical(self,f,r):
        high=0.;gap=-np.inf
        for t,j,p,n in zip(self.t,self.Y,self.pos,self.normal):
            Y=j+move.cartesian_deformation(f,t)
            high=max(high,float(np.abs(engine.prev.shape.principal(Y)[0]).max()))
            gap=max(gap,float(engine.prev.prev.pair_gap(Y,p,n,r)))
        return high,gap

    def trial(self,f,exact):
        errors=[];out=[]
        for i,t in enumerate(self.t):
            dq,L=move.labels(f,t);M=self.M[i]+dq;J=self.J[i]+(L-np.eye(2))
            G=self.G[i].copy();gs=self.Gs[i].copy();gu=self.Gu[i].copy()
            good=np.sum(abs(dq),axis=1)>0
            if good.any():
                if exact:
                    ids=np.flatnonzero(good)
                    for k in range(0,len(ids),1400):
                        ind=ids[k:k+1400];P=self.model.read(.5,M[ind,0],M[ind,1])
                        G[ind],gs[ind],gu[ind]=metric_gradient(P)
                else:
                    G[good]+=self.table.read(M[good,0],M[good,1])-self.table.read(self.M[i,good,0],self.M[i,good,1])
            K=tr(J)@G@J
            y=self.Y[i]+move.cartesian_deformation(f,t)
            errors.append(float(engine.fast_metric(y,K).max()))
            if exact:out.append([M,J,G,gs,gu])
        return max(errors),out

    def take(self,f,out):
        self.M,self.J,self.G,self.Gs,self.Gu=[np.stack(q) for q in zip(*out)]
        for i,t in enumerate(self.t):self.Y[i]+=move.cartesian_deformation(f,t)
        self.refresh()

    def save(self,path):
        np.savez_compressed(path,s=self.s,u=self.u,times=self.t,physical_world=self.Y,
              mapped_material=self.M,label_jac=self.J,fixed_anchor_at_mapped_point=self.G,
              design_gradient_s=self.Gs,design_gradient_u=self.Gu,poles=self.pos,pole_normals=self.normal)


def new_held(model,table,cfg,old_controls,old_plan,total):
    z=move.seventh(model,{'held':cfg['held']})
    # Offset both oscillating phases by changing the ruling in the independent world generator below.
    s=z['s'];u=z['u'];tm=z['times']
    b=engine.five.outer_basis(model.base,s,u,old_plan)
    h=move.field_values(b,old_controls);Y=[];M=[];J=[];G=[]
    for i,t in enumerate(tm):
        dq,j=move.labels(h,t);q=np.column_stack((s,u))+dq
        g=move.spherical_reference(model,q[:,0],q[:,1])
        M.append(q);J.append(j);G.append(g);Y.append(z['world'][i]+move.cartesian_deformation(h,t))
    return Cloud(cfg,model,table,dict(s=s,u=u,times=tm,physical_world=np.stack(Y),mapped_material=np.stack(M),label_jac=np.stack(J),
               fixed_anchor_at_mapped_point=np.stack(G),poles=z['poles'],pole_normals=z['pole_normals']))


def run(cfg,out):
    model=portable.Spindle('spindle');table=restore_table(model)
    clouds=[Cloud(cfg,model,table,portable.arrays(f'accepted/complete-forward-chart-{i}.npz')) for i in range(7)]
    n=clouds[0].b.n;total=np.zeros((n,7));best=max(L.actual for L in clouds)
    with np.load('accepted/accepted-field-and-forward-labels.npz') as a:old_controls=a['controls']
    report=dict(input=47510770156,initial=best,steps=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    raw=engine.d.difference_regularizer(cfg['plan'],clouds[0].b)
    scalar=raw[:raw.shape[0]//6,:n]
    regular=sparse.block_diag([sparse.vstack((scalar,-scalar))]*7,format='csr')
    eps=cfg['design_error'];trust=cfg['trust']
    for i in range(cfg['steps']):
        blocks=[];rhs=[];x0=np.zeros_like(total);base=total.T.ravel()
        for L in clouds:
            A,b=L.geometry_model(cfg);blocks.append(move.lift(A,0.));rhs.append(b)
        blocks.append(move.lift(regular,0));rhs.append(np.full(regular.shape[0],cfg['smooth'])-regular@base)
        rec=dict(index=i,exchanges=[],trials=[]);report['steps'].append(rec)
        cand=np.zeros_like(total);pred=None;choice=None;bestmodel=np.inf
        bounds=np.vstack((np.column_stack((np.maximum(-trust,-cfg['limit']-base),np.minimum(trust,cfg['limit']-base))),[-.1,1.]))
        for j in range(cfg['exchanges']):
            worst=-np.inf;added=0;active=[]
            for L in clouds:
                A,b,v,ids=L.scan(cand,eps,cfg['rays'],(-np.inf if pred is None else pred+cfg['model_tol']))
                worst=max(worst,v);active.append(ids)
                if len(b):
                    blocks.append(move.lift(A,-1.));rhs.append(b);added+=len(b)
            if pred is not None and worst<bestmodel:choice=cand.copy();bestmodel=worst
            row=dict(index=j,separated_worst=worst,new_rows=added,previous_objective=pred,active_counts=[len(a) for a in active])
            rec['exchanges'].append(row);save()
            if pred is not None and (not added or worst-pred<cfg['model_tol']):break
            A=sparse.vstack(blocks,format='csr');b=np.concatenate(rhs)
            res=linprog(np.r_[np.zeros(total.size),1.],A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':cfg['seconds']})
            row.update(status=int(res.status),rows=A.shape[0],nnz=A.nnz);save()
            if not res.success:break
            cand=res.x[:-1].reshape(7,n).T;pred=float(res.fun)
            sparse.save_npz(out/'latest-separated-lp.npz',A)
            np.savez_compressed(out/'latest-separated-model.npz',rhs=b,bounds=bounds,origin=total,delta=cand,predicted=pred)
        if pred is not None:
            score=max(L.scan(cand,eps,1,np.inf)[2] for L in clouds)
            if score<bestmodel:choice=cand.copy();bestmodel=score
        if choice is None:break
        np.savez_compressed(out/f'finite-separated-step-{i}.npz',origin=total,delta=choice,model=bestmodel)
        accepted=False
        for alpha in cfg['amplitudes']:
            step=choice*alpha
            guard=.018375+move.derivative_bound(clouds[0].b,total+step)
            fs=[move.field_values(L.b,step) for L in clouds]
            est=[L.trial(f,False)[0] for L,f in zip(clouds,fs)]
            row=dict(scale=alpha,model_errors=est,all_time_Dphi=guard);rec['trials'].append(row);save()
            if guard>=.70 or max(est)>=best-1.5e-6:continue
            h=[];row['geometry']=h
            for k in (3,5,6,4,1,2,0):
                bend,gap=clouds[k].physical(fs[k],cfg['radius']);h.append([k,bend,gap])
                if bend>cfg['k_accept'] or gap>0:break
            if len(h)!=7 or any(v>cfg['k_accept'] or g>0 for _,v,g in h):continue
            vals=[];tmp=[];row['true_errors']=vals
            for L,f in zip(clouds,fs):
                err,fields=L.trial(f,True);vals.append(err);tmp.append(fields);save()
                if err>=best-1e-6:break
            if len(vals)==7 and max(vals)<best-1e-6:
                for L,f,fields in zip(clouds,fs,tmp):L.take(f,fields)
                total+=step;best=max(vals);accepted=True;row['accepted']=True
                np.savez_compressed(out/'accepted-integrable-fields.npz',controls=total)
                break
        if not accepted:trust*=.5
        rec['best']=best;save();print('ALL_RAY_EXCHANGE_AND_PHYSICS',json.dumps(rec),flush=True)
    held=new_held(model,table,cfg,old_controls,cfg['original_plan'],total)
    hf=move.field_values(held.b,total);_,hdata=held.trial(hf,True);held.take(hf,hdata);clouds.append(held)
    for i,L in enumerate(clouds):
        bend,gap=L.physical(move.field_values(L.b,np.zeros_like(total)),cfg['radius'])
        L.save(out/f'complete-seven-field-update-{i}.npz')
        report['final'].append(dict(error=L.actual,k=bend,opposed=gap,times=len(L.t),held=(i==7)))
        save();print('SEPARATED_FIELD_LAYOUT',i,json.dumps(report['final'][-1]),flush=True)
    from flint import arb,ctx
    ctx.prec=144
    v=max(sum(arb(float(q))**2 for q in row[:3]).sqrt().upper() for row in total)
    d1=arb('8.195375567')-2*v;d0=arb('7.151795023')
    report['directed']=dict(end_move=str(v),initial='7.151795023',terminal_lower=str(d1),image_motion_lower=str((d1-d0)/2),material_lower='2.288903162')
    np.savez_compressed(out/'accepted-integrable-fields.npz',controls=total)
    save();print('SEPARATED_WORLD_ENDPOINTS',json.dumps(report['directed']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
