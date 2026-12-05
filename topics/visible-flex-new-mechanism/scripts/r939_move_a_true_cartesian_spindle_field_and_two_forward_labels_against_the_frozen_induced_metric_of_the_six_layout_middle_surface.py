"""Couple one compact Cartesian field to forward material coordinates on the verified six-layout spindle."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import linprog

import r939_evaluate_all_six_material_jets_of_the_portable_five_layout_spindle_from_polar_and_cartesian_control_arrays as portable

engine = portable.design
cap = engine.cap
tr = engine.tr
mul = engine.bm.mul
geometry = engine.d.geometry


def weights(t):
    z = 2*t-1
    return t*z,z,z*z


def field_values(basis, controls):
    return np.stack([m @ controls for m in basis.fields])


def cartesian_deformation(fields, t):
    return weights(t)[0] * fields[:, :, :3]


def labels(fields,t):
    _,w1,w2 = weights(t)
    f = w1*fields[:3,:,3:5] + w2*fields[:3,:,5:7]
    return f[0],np.eye(2)+f[1:3].transpose(1,2,0)


def spherical_reference(model,s,u):
    result=[]
    for i in range(0,len(s),1400):
        result.append(model.metric(.5,s[i:i+1400],u[i:i+1400]))
    return np.concatenate(result)


class ReferenceTable:
    """A differential surrogate used for designing steps. Full acceptance calls the true induced metric."""
    def __init__(self,model,nr,na):
        bound=model.pole-model.S*model.inner
        self.s=np.linspace(-bound-.014,bound+.014,nr)
        u=np.arange(na)*2*np.pi/na
        ss,uu=np.meshgrid(self.s,u,indexing='ij')
        g=spherical_reference(model,ss.ravel(),uu.ravel()).reshape(nr,na,2,2)
        pad=5
        angle=np.arange(-pad,na+pad)*2*np.pi/na
        self.splines=[]
        for i,j in [(0,0),(0,1),(1,1)]:
            data=g[:,:,i,j]
            self.splines.append(RectBivariateSpline(self.s,angle,np.pad(data,((0,0),(pad,pad)),mode='wrap'),s=0))
        self.raw=g

    def read(self,s,u,ds=0,du=0):
        x=np.clip(s,self.s[0],self.s[-1])
        h=[p.ev(x,u%(2*np.pi),dx=ds,dy=du) for p in self.splines]
        return np.stack((h[0],h[1],h[1],h[2]),axis=-1).reshape(-1,2,2)


def derivative_bound(basis,controls):
    # Uniform all-time Frobenius bound on D(Phi-Id); each scalar clock has magnitude at most one.
    na=basis.na;k=basis.knots
    rows=[]
    for p in (3,4):
        derivative=np.zeros(2)
        for col in (p,p+2):
            c=controls[:,col].reshape(-1,na)
            ds=np.max(np.abs(3*np.diff(c,axis=0)/(k[4:-1]-k[1:-4])[:,None]))+1.875/.35*np.max(np.abs(c))
            du=na/(2*np.pi)*np.max(np.abs(c-np.roll(c,1,axis=1)))
            derivative+=np.array([ds,du])
        rows.append(derivative)
    return float(np.linalg.norm(rows))


class Layout:
    def __init__(self,model,table,z,plan):
        self.model=model;self.table=table;self.z=z
        self.s=z['s'];self.u=z['u']
        self.b=engine.five.outer_basis(model.base,self.s,self.u,plan)
        self.g0=z['reference']
        self.offset=self.g0-table.read(self.s,self.u)
        self.t=z['times']
        mid=np.flatnonzero(self.t==.5)[0]
        if abs(cap.metric(z['world'][mid])-self.g0).max()>1e-10:
            raise ValueError('incorrect stored anchor')

    def target(self,t,fields,true):
        delta,J=labels(fields,t);moving=(delta!=0).any(axis=1)
        s=self.s+delta[:,0];u=self.u+delta[:,1]
        G=self.g0.copy()
        if moving.any():
            if true:G[moving]=spherical_reference(self.model,s[moving],u[moving])
            else:G[moving]=self.table.read(s[moving],u[moving])+self.offset[moving]
        return tr(J)@G@J,G,J,s,u

    def check(self,x,true=False):
        f=field_values(self.b,x)
        errors=[]
        for t,j in zip(self.t,self.z['world']):
            q=self.target(t,f,true)[0] if np.any(x[:,3:]) else self.g0
            errors.append(float(engine.fast_metric(j+cartesian_deformation(f,t),q).max()))
        return max(errors)

    def physical(self,x,r):
        f=field_values(self.b,x);k=0.;g=-np.inf
        for t,j,po,no in zip(self.t,self.z['world'],self.z['poles'],self.z['pole_normals']):
            w=j+cartesian_deformation(f,t)
            k=max(k,float(np.abs(engine.prev.shape.principal(w)[0]).max()))
            g=max(g,float(engine.prev.prev.pair_gap(w,po,no,r)))
        return k,g

    def rows(self,x,cfg):
        b=self.b;F=field_values(b,x);n=b.n;rm=[];lm=[];rg=[];lg=[]
        for j,t in enumerate(self.t):
            if t==.5:continue
            w,wt1,wt2=weights(t)
            Y=self.z['world'][j]+cartesian_deformation(F,t)
            H,G,J,s,u=self.target(t,F,False)
            P=cap.tangent(Y);C=tr(np.linalg.inv(np.linalg.cholesky(H)))
            Pc=P@C
            ev,V=np.linalg.eigh(tr(Pc)@Pc)
            for sign,col in ((-1,0),(1,1)):
                ids=np.argsort(sign*(ev[:,col]-1))[-cfg['rays']:]
                v=(C[ids]@V[ids,:,col,None])[:,:,0]
                y=(P[ids]@v[:,:,None])[:,:,0];jv=(J[ids]@v[:,:,None])[:,:,0]
                gjv=(G[ids]@jv[:,:,None])[:,:,0];la=ev[ids,col]
                B,Bs,Bu=(b.fields[k][ids] for k in range(3))
                D=mul(Bs,v[:,0])+mul(Bu,v[:,1])
                row=[mul(D,sign*2*w*y[:,k]) for k in range(3)]
                coord=[]
                for h,der in enumerate(((1,0),(0,1))):
                    dg=self.table.read(s[ids],u[ids],*der)
                    scalar=np.einsum('ni,nij,nj->n',jv,dg,jv)
                    coord.append(mul(B,-sign*la*scalar)+mul(D,-2*sign*la*gjv[:,h]))
                row.extend([m*wt1 for m in coord]);row.extend([m*wt2 for m in coord])
                rm.append(sparse.hstack(row,format='csr'));lm.append(-sign*(la-1))
            A,rhs,_,_=geometry(b,Y,self.z['poles'][j],self.z['pole_normals'][j],
                    np.eye(3),np.zeros(3*n),cfg['radius'],cfg['k_design'])
            rg.append(sparse.hstack((w*A,sparse.csr_matrix((A.shape[0],4*n))),format='csr'));lg.append(rhs)
        return sparse.vstack(rm,format='csr'),np.concatenate(lm),sparse.vstack(rg,format='csr'),np.concatenate(lg)


def seventh(model,cfg):
    nr,na,nt=cfg['held']
    i=np.arange(nr)[:,None];j=np.arange(na)[None,:]
    s=(-model.pole+2*model.pole*(i+.372+.229*np.sin(1.754*j))/nr).ravel()
    u=(2*np.pi*(j+.317+.243*np.cos(1.417*i))/na).ravel()
    times=np.unique(np.r_[0.,.5,1.,(np.arange(nt)+.349)/nt])
    jets=[];pts=[];normals=[]
    for t in times:
        jets.append(np.concatenate([model.read(t,s[i:i+1500],u[i:i+1500]) for i in range(0,len(s),1500)],axis=1))
        p,n=model.poles(t);pts.append(p);normals.append(n)
    world=np.stack(jets);mid=np.flatnonzero(times==.5)[0]
    return dict(s=s,u=u,times=times,world=world,poles=np.stack(pts),pole_normals=np.stack(normals),
                reference=cap.metric(world[mid]))


def lift(A,b):
    return sparse.hstack((A,sparse.csr_matrix(np.full((A.shape[0],1),b))),format='csr')


def run(cfg,out):
    model=portable.Spindle('spindle')
    table=ReferenceTable(model,*cfg['grid'])
    np.savez_compressed(out/'design-reference-only.npz',s=table.s,g=table.raw)
    ls=[Layout(model,table,portable.arrays(f'coupled/final-six-{i}.npz'),cfg['plan']) for i in range(6)]
    n=ls[0].b.n;c=np.zeros((n,7));trust=cfg['trust']
    best=max(L.check(c) for L in ls)
    report=dict(source=47509175263,baseline=best,iterations=[],final=[],radius=cfg['radius'])
    def save(): (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    def checkpoint():np.savez_compressed(out/'accepted-field-and-forward-labels.npz',controls=c,plan=list(cfg['plan'].values()))
    checkpoint()
    raw=engine.d.difference_regularizer(cfg['plan'],ls[0].b)
    scalar=raw[:raw.shape[0]//6,:n]
    reg=sparse.block_diag([sparse.vstack([scalar,-scalar])]*7,format='csr')
    for it in range(cfg['steps']):
        matrices=[];rhs=[]
        for L in ls:
            M,b,A,d=L.rows(c,cfg)
            matrices.extend((lift(M,-1),lift(A,0)));rhs.extend((b,d))
        matrices.append(lift(reg,0));rhs.append(np.full(reg.shape[0],cfg['smooth'])-reg@c.T.ravel())
        A=sparse.vstack(matrices,format='csr');b=np.concatenate(rhs)
        x=c.T.ravel();bounds=np.column_stack((np.maximum(-trust,-cfg['limit']-x),np.minimum(trust,cfg['limit']-x)))
        res=linprog(np.r_[np.zeros(len(x)),1.],A_ub=A,b_ub=b,bounds=np.vstack([bounds,[0,1]]),method='highs',options={'time_limit':cfg['seconds']})
        sparse.save_npz(out/'last-new-model.npz',A)
        np.savez_compressed(out/'last-rhs-and-base.npz',rhs=b,base=c,bounds=bounds)
        rec=dict(step=it,lp_status=int(res.status),rows=A.shape[0],nnz=A.nnz,trust=trust,trials=[])
        report['iterations'].append(rec);save()
        if not res.success:break
        dx=res.x[:-1].reshape(7,n).T
        np.savez_compressed(out/f'finite-direction-{it}.npz',dc=dx,base=c)
        accepted=False
        for a in cfg['amplitudes']:
            trial=c+a*dx
            err=[L.check(trial) for L in ls]
            guard=derivative_bound(ls[0].b,trial)
            row=dict(alpha=a,proposed_errors=err,Dlabel=guard);rec['trials'].append(row);save()
            if guard>=.60 or max(err)>=best-2e-6:continue
            rows=[];row['geometry']=rows
            for i in [3,5,4,1,2,0]:
                k,g=ls[i].physical(trial,cfg['radius']);rows.append([i,k,g])
                if k>cfg['k_accept'] or g>0:break
            if len(rows)!=6 or any(v>cfg['k_accept'] or g>0 for _,v,g in rows):continue
            exact=[];row['true_induced_errors']=exact
            for i,L in enumerate(ls):
                exact.append(L.check(trial,True));save()
                if exact[-1]>=best-1e-6:break
            if len(exact)==6 and max(exact)<best-1e-6:
                best=max(exact);c=trial;accepted=True;row['accepted']=True;checkpoint();break
        if not accepted:trust*=.50
        rec['accepted_worst']=best;save();print('FORWARD_AND_FIELD_STEP',json.dumps(rec),flush=True)
    ls.append(Layout(model,table,seventh(model,cfg),cfg['plan']))
    for i,L in enumerate(ls):
        f=field_values(L.b,c);z=L.z;actual=[];maps=[];jac=[];pull=[];world=[];per=[]
        for j,t in enumerate(L.t):
            G,source,J,s,u=L.target(t,f,True)
            Y=z['world'][j]+cartesian_deformation(f,t)
            actual.append(source);maps.append(np.stack((s,u),axis=-1));jac.append(J);pull.append(G);world.append(Y)
            per.append(float(engine.fast_metric(Y,G).max()))
        k,gap=L.physical(c,cfg['radius'])
        np.savez_compressed(out/f'complete-forward-chart-{i}.npz',s=L.s,u=L.u,times=L.t,physical_world=world,
            poles=z['poles'],pole_normals=z['pole_normals'],mapped_material=maps,label_jac=jac,
            fixed_anchor_at_mapped_point=actual,pulled_reference=pull,old_source_reference=L.g0)
        report['final'].append(dict(error=max(per),per_time=per,max_k=k,opposed=gap,held=(i==6)))
        save();print('FINAL_TRUE_REFERENCE_LAYOUT',i,json.dumps(report['final'][-1]),flush=True)
    from flint import arb,ctx
    ctx.prec=144
    end=max(sum(arb(float(v))**2 for v in q[:3]).sqrt().upper() for q in c)
    newdiam=arb('8.197072977')-2*end
    report['whole_endpoints']=dict(new_end_movement=str(end),D0_upper='7.151795023',D1_lower=str(newdiam),
                       material_lower='2.288903162',image_lower=str((newdiam-arb('7.151795023'))/2))
    report['all_time_coordinate_derivative_bound']=derivative_bound(ls[0].b,c)
    save();print('TRUE_MIDPOINT_AND_PHYSICAL_ENDS',report['whole_endpoints'],flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
