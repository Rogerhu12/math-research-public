"""One coefficient Gram matrix for all space and time, followed by actual three-dimensional shape recovery."""
import json
import sys
from pathlib import Path

import clarabel
import numpy as np
from scipy import sparse

import r939_enlarge_both_true_spherical_metric_polar_openings_and_refit_the_complete_spindle_to_its_new_induced_reference as wide

repair=wide.lie.repair
caps=wide.caps


class Coordinates:
    def __init__(self,marks):
        self.n=3+len(marks)
        self.i,self.j=np.tril_indices(self.n)
        self.scale=np.where(self.i==self.j,1.,np.sqrt(2.))
        self.num=len(self.i)
        self.metric,self.bend,self.ball=range(self.num,self.num+3)
        self.size=self.num+3
        self.marks=marks

    def products(self,x,y):
        a=(x[...,self.i]*y[...,self.j]+y[...,self.i]*x[...,self.j])/self.scale
        a[...,self.i==self.j]*=.5
        return np.pad(a,[(0,0)]*(a.ndim-1)+[(0,3)])

    def physical_rows(self,c):
        result=np.zeros((len(c),self.size))
        take=(self.i>=3)&(self.j<3)
        result[:,np.flatnonzero(take)]=c[:,self.i[take]-3,self.j[take]]/self.scale[take]
        return result

    def unpack(self,x):
        M=np.zeros((self.n,self.n));M[self.i,self.j]=x[:self.num]/self.scale
        M[self.j,self.i]=M[self.i,self.j]
        return M


def all_basis(Y,s,t,marks,edge):
    B=repair.bases(Y,s,t,marks)
    gate=wide.caps.polar.radial_gate(abs(s),-np.sign(s),1.,edge-.20,edge)
    return np.stack([repair.product(B[:,:,i],gate) for i in range(len(marks))],axis=-1)


def marks_for(worlds,cfg,index):
    states=[wide.lie.repair.maxima(worlds[i],cfg,True)[1] for i in index]
    local=dict(cfg,hot_count=cfg['lift_mark_count'],hot_width=cfg['lift_width'],hot_duration=.55)
    marks=repair.pick([worlds[i] for i in index],states,local)
    return marks


def arrays(worlds,cfg,coords,training,edge,basis_evaluator=None):
    w1=[];w2=[];curves=[];balls=[];counts=[]
    for iz in training:
        z=worlds[iz]
        for it in wide.lie.select_times(z,cfg['lift_times']):
            f=repair.frame(z,it,cfg);n=len(z['s']);t=z['times'][it]
            B=(all_basis(f['Y'],z['s'],t,coords.marks,edge) if basis_evaluator is None
               else basis_evaluator(z,it,coords,edge))
            rate=np.max(abs(f['rate']),axis=1)
            # Regular coverage and both tails of the actual spectrum.
            ids=np.unique(np.r_[np.arange(iz+it,n,cfg['lift_stride']),np.argsort(rate)[-cfg['lift_hot']:],
                                 np.argsort(f['rate'][:,0])[:cfg['lift_hot']//2]])
            deriv=B[1:3,ids].transpose(1,2,0)
            d=np.concatenate([f['P'][ids],deriv],axis=1)@z['whiten'][ids]
            w1.append(d[:,:,0]);w2.append(d[:,:,1])
            K,V,N,I=f['K'],f['V'],f['N'],f['I']
            for col in range(2):
                selected=np.argsort(abs(K[:,col]))[-cfg['lift_focal']:]
                a,b=V[selected,:,col].T;ks=K[selected,col];sgn=np.sign(ks)
                pv=f['Y'][1,selected]*a[:,None]+f['Y'][2,selected]*b[:,None]
                dv=B[1,selected]*a[:,None]+B[2,selected]*b[:,None]
                acc=f['Y'][3,selected]*a[:,None]**2+2*f['Y'][4,selected]*(a*b)[:,None]+f['Y'][5,selected]*b[:,None]**2
                tangent=np.linalg.solve(I[selected],wide.space.tr(f['P'][selected])@acc[:,:,None])[:,:,0]
                d2=B[3,selected]*a[:,None]**2+2*B[4,selected]*(a*b)[:,None]+B[5,selected]*b[:,None]**2
                d2-=B[1,selected]*tangent[:,0,None]+B[2,selected]*tangent[:,1,None]
                gradient=d2[:,:,None]*N[selected,None,:]-2*ks[:,None,None]*dv[:,:,None]*pv[:,None,:]
                row=coords.physical_rows(sgn[:,None,None]*gradient)
                row[:,coords.bend]=-1
                curves.append((row,-abs(ks)))
            selected=np.argsort(f['gap'])[-cfg['lift_contact']:]
            selected=selected[(f['dist'][selected]>1e-8)&(f['opp'][selected]!=selected)]
            if len(selected):
                other=f['opp'][selected];v=(f['plus'][selected]-f['minus'][other])/f['dist'][selected,None]
                grad=np.zeros((len(selected),len(coords.marks),3))
                for src,sign in [(selected,-1),(other,1)]:
                    ok=np.flatnonzero(src<n);i=src[ok]
                    grad[ok]+=sign*B[0,i,:,None]*v[ok,None,:]
                    tangent=np.linalg.solve(I[i],wide.space.tr(f['P'][i])@v[ok,:,None])[:,:,0]
                    dB=B[1,i]*tangent[:,0,None]+B[2,i]*tangent[:,1,None]
                    grad[ok]+=cfg['radius']*dB[:,:,None]*N[i,None,:]
                row=coords.physical_rows(grad);row[:,coords.ball]=-1
                balls.append((row,-f['gap'][selected]))
            counts.append([iz,int(it),len(ids)])
    return np.vstack(w1),np.vstack(w2),curves,balls,counts


def model(coords,W,V,curves,balls,cfg,out,stage):
    n=coords.n;size=coords.size
    rows=[];rhs=[];cones=[]
    def add(A,b,cone):
        rows.append(sparse.csc_matrix(A));rhs.append(np.asarray(b).ravel());cones.append(cone)
    eye=np.eye(size);anchor=np.flatnonzero(coords.i<3)
    diagonal=coords.i==coords.j
    add(eye[anchor],diagonal[anchor].astype(float),clarabel.ZeroConeT(6))
    add(-eye[:coords.num],np.zeros(coords.num),clarabel.PSDTriangleConeT(n))
    lin=[];target=[]
    for A,b in curves+balls:
        lin.append(A);target.append(b)
    take=np.flatnonzero(diagonal&(coords.i>=3))
    lin.extend([eye[take],-eye[[coords.metric,coords.bend,coords.ball]]])
    target.extend([np.full(len(take),cfg['lift_trust']**2),np.zeros(3)])
    A=np.vstack(lin);target=np.concatenate(target)
    add(A,target,clarabel.NonnegativeConeT(len(target)))
    g11=coords.products(W,W);g22=coords.products(V,V);g12=coords.products(W,V)
    # For every point, these two three-dimensional Lorentz cones are the exact
    # full upper and lower spectral inequalities in the lifted Gram matrix.
    for sign in [1,-1]:
        arr=np.stack([sign*(g11+g22),g11-g22,2*g12],axis=1)
        arr[:,0,coords.metric]=-2
        R=arr.reshape(-1,size);b=np.zeros((len(W),3));b[:,0]=2*sign
        rows.append(sparse.csc_matrix(R));rhs.append(b.ravel())
        cones.extend(clarabel.SecondOrderConeT(3) for _ in W)
    A=sparse.vstack(rows,format='csc');b=np.concatenate(rhs);P=sparse.csc_matrix((size,size))
    sparse.save_npz(out/f'lift-constraints-{stage}.npz',A)
    np.savez_compressed(out/f'lift-coordinates-{stage}.npz',rhs=b,W=W,V=V,tri_row=coords.i,tri_col=coords.j)
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=160;settings.max_threads=2
    settings.tol_feas=4e-8;settings.tol_gap_rel=4e-8;settings.tol_gap_abs=4e-8
    # A dense coefficient Gram block should stay one PSD block.
    settings.chordal_decomposition_enable=False
    C=np.zeros((n-3,3));records=[]
    for it,penalty in enumerate(cfg['rank_penalties']):
        embedding=np.vstack((np.eye(3),C))
        null=np.eye(n)-embedding@np.linalg.solve(embedding.T@embedding,embedding.T)
        q=np.zeros(size);q[:coords.num]=penalty*null[coords.i,coords.j]*coords.scale
        q[[coords.metric,coords.bend,coords.ball]]=[1,cfg['lift_kweight'],cfg['lift_bweight']]
        ans=clarabel.DefaultSolver(P,q,A,b,cones,settings).solve()
        if str(ans.status) not in ('Solved','AlmostSolved'):
            print('SPINDLE_LIFT_STOP',stage,it,str(ans.status),flush=True);break
        x=np.asarray(ans.x);M=coords.unpack(x);C=M[3:,:3]
        deficit=M[3:,3:]-C@C.T
        BB=np.stack((W[:,3:],V[:,3:]),axis=-1)
        missing=wide.space.tr(BB)@deficit@BB
        obs=np.linalg.eigvalsh(missing)
        d=np.stack((W[:,:3]+W[:,3:]@C,V[:,:3]+V[:,3:]@C),axis=-1)
        true=np.linalg.eigvalsh(wide.space.tr(d)@d)-1
        rec=dict(index=it,penalty=penalty,status=str(ans.status),iterations=int(ans.iterations),time=float(ans.solve_time),
                 predicted=x[[coords.metric,coords.bend,coords.ball]].tolist(),missing_trace=float(np.trace(deficit)),
                 missing_min=float(obs.min()),missing_max=float(obs.max()),metric_selected=float(abs(true).max()),
                 lift_dim=n,rows=A.shape[0],nnz=A.nnz,metric_sites=len(W))
        records.append((C.copy(),rec))
        np.savez_compressed(out/f'lift-solution-{stage}-{it}.npz',M=M,C=C,remainder=deficit,
                            objective=q,primal=x,dual=np.asarray(ans.z),slack=np.asarray(ans.s),summary=json.dumps(rec))
        print('SPINDLE_LIFT_SOLVE',json.dumps(rec),flush=True)
    return records


def trial(source,coords,edge,C,amp,basis_evaluator=None):
    Y=source['jets'];Z=Y.copy()
    for it,t in enumerate(source['times']):
        if t==0:continue
        B=(all_basis(Y[it],source['s'],t,coords.marks,edge) if basis_evaluator is None
           else basis_evaluator(source,it,coords,edge))
        Z[it]+=amp*(B@C)
    return {**source,'jets':Z}


def run(cfg,out):
    worlds=[wide.space.des.arrays(cfg['lift_template'].format(i=i)) for i in range(5)]
    for z in worlds:z['whiten']=wide.space.des.whiten(z['jets'][0])
    donor=wide.offsets.Donors(cfg);edge=donor.cap.pole-donor.cap.S*donor.flat-.012
    rep=dict(parent=cfg['lift_parent'],steps=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda v:v.item())+'\n')
    def fields(worlds):return [wide.geometry(z,cfg) for z in worlds]
    def score(data):return (max(z['e'] for z in data)+cfg['lift_kweight']*max(z['k'] for z in data)
                              +cfg['lift_bweight']*max(z['ball'] for z in data))
    rep['before']=fields(worlds);save()
    for stage in range(cfg['lift_stages']):
        training=cfg['lift_training'];marks=marks_for(worlds,cfg,training);coords=Coordinates(marks)
        W,V,curves,balls,counts=arrays(worlds,cfg,coords,training,edge)
        item=dict(stage=stage,marks=marks,counts=counts,models=[],accepted=None);rep['steps'].append(item);save()
        solved=model(coords,W,V,curves,balls,cfg,out,stage)
        before=fields(worlds);best=score(before);winner=None
        for C,record in solved:
            record['trials']=[];item['models'].append(record);save()
            for a in cfg['lift_scales']:
                moved=[trial(z,coords,edge,C,a) for z in worlds]
                actual=fields(moved);record['trials'].append(dict(scale=a,geometry=actual));save()
                if max(z['e'] for z in actual)<max(z['e'] for z in before)+.00003 and score(actual)<best-1.e-7:
                    best=score(actual);winner=(a,C.copy(),record['index'])
        if winner is None:break
        a,C,num=winner;item['accepted']=dict(scale=a,model=num)
        worlds=[trial(z,coords,edge,C,a) for z in worlds]
        for i,z in enumerate(worlds):np.savez_compressed(out/f'lift-accepted-{stage}-{i}.npz',
            **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
        save();print('SPINDLE_LIFT_ACCEPT',stage,num,a,json.dumps(fields(worlds)),flush=True)
    rep['final']=fields(worlds);save()
    for i,z in enumerate(worlds):np.savez_compressed(out/f'lift-spindle-{i}.npz',
        **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
    print('SPINDLE_LIFT_FINAL',json.dumps(rep['final']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
