"""Select a real frame clock and change the entire family by a single shared Cartesian spline field."""
import json,sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation

import r939_couple_two_material_coordinates_to_normal_displacements_of_the_actual_capped_spindle_with_one_unchanged_induced_metric as old

five=old.five;cap=old.cap;prev=old.prev;bm=five.bm
tr=cap.transpose


def rigid(t,q):
    return Rotation.from_rotvec((2*float(t)-1)*q).as_matrix()


def clocks():
    a=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,0,1],[0,1,1],[1,-1,1],[1,1,1]],float)
    a/=np.linalg.norm(a,axis=1)[:,None]
    return np.vstack([np.zeros(3),1.85*a,-1.85*a,np.pi*np.array([0.,0.,1.])])


def choose_clock(zs):
    data=[]
    for z in zs[:3]:
        J=z['world'];P=J[:,1:3].transpose(0,2,3,1);i0=np.flatnonzero(z['times']==.5)[0]
        G=tr(P[i0])@P[i0];C=tr(np.linalg.inv(np.linalg.cholesky(G)))
        D=P@C[None];E=tr(D)@D-np.eye(2)
        er=np.max(abs(np.linalg.eigvalsh(E)),axis=(0,2))
        ids=np.r_[np.argsort(er)[-48:],np.argsort(er)[::max(1,len(er)//28)]]
        data.append((z['times'],D[:,ids],D[i0,ids],E[:,ids]))
    report=[]
    for q in clocks():
        allres=[];allnorm=[]
        for ts,D,P0,E in data:
            H=np.stack([rigid(t,q).T@p for t,p in zip(ts,D)])-P0[None]
            for j in range(H.shape[1]):
                v=H[:,j];e=E[:,j];z=np.zeros_like(v[:,:,0])
                R=np.stack([np.hstack([2*v[:,:,0],z]),np.hstack([v[:,:,1],v[:,:,0]]),
                            np.hstack([z,2*v[:,:,1]])],axis=1).reshape(-1,6)
                b=-e[:,[0,0,1],[0,1,1]].reshape(-1)
                w=np.linalg.solve(R.T@R+.15*np.eye(6),R.T@b);nw=np.linalg.norm(w);allnorm.append(nw)
                w/=max(1,nw/.045)
                u=w.reshape(2,3).T
                X=e+tr(v)@u+u.T@v
                allres.append(float(np.max(abs(np.linalg.eigvalsh(X)))))
        report.append(dict(rotation=q.tolist(),maximum=max(allres),p90=float(np.percentile(allres,90)),
                           median=float(np.median(allres)),p90_gradient=float(np.percentile(allnorm,90))))
    rank=np.argmin([v['maximum']+.5*v['p90']+.12*v['median'] for v in report])
    return np.array(report[rank]['rotation']),report


def common(B,x):
    co=x.reshape(3,B.n).T
    return np.stack([d@co for d in B.fields])


def kronrows(b,arr):
    return sparse.hstack([bm.mul(b,arr[:,i]) for i in range(3)],format='csr')


def difference_bounds(B,Jd,J0,Jt,C,Q,x,eps,nkeep):
    P0=cap.tangent(J0)@C;P=cap.tangent(Jt)@C;D=cap.tangent(Jd)@C
    H=Q.T@P-P0;E=tr(P)@P-tr(P0)@P0
    L=tr(P0)@P0+tr(P0)@D+tr(D)@P0
    exact=E+tr(H)@D+tr(D)@H
    out=[];rhs=[];peak=0
    for sg in (-1,1):
        ev,V=np.linalg.eigh(sg*exact-eps*L);err=ev[:,1];ids=np.argsort(err)[-nkeep:]
        v=V[ids,:,1];u=(C[ids]@v[:,:,None])[:,:,0]
        coeff=2*((sg*H[ids]-eps*P0[ids])@v[:,:,None])[:,:,0]
        b=bm.mul(B.fields[1][ids],u[:,0])+bm.mul(B.fields[2][ids],u[:,1])
        row=kronrows(b,coeff)
        out.append(row);rhs.append(row@x-err[ids]);peak=max(peak,float(err.max()))
    return sparse.vstack(out,format='csr'),np.concatenate(rhs),peak


def geometry(B,J,pm,pn,Q,x,r,limit):
    k,V,P,g,N=prev.shape.principal(J);blocks=[];rhs=[]
    for sg,side in [(-1,0),(1,1)]:
        idx=np.argsort(sg*k[:,side])[-8:];v=V[idx,:,side]
        v0,v1=v.T;y=(P[idx]@v[:,:,None])[:,:,0]
        a=J[3,idx]*v0[:,None]**2+2*J[4,idx]*(v0*v1)[:,None]+J[5,idx]*v1[:,None]**2
        ga=np.linalg.solve(g[idx],tr(P[idx])@a[:,:,None])[:,:,0]
        _,bs,bu,bss,bsu,buu=[m[idx] for m in B.fields]
        dv=bm.mul(bs,v0)+bm.mul(bu,v1)
        cov=bm.mul(bss,v0**2)+bm.mul(bsu,2*v0*v1)+bm.mul(buu,v1**2)-bm.mul(bs,ga[:,0])-bm.mul(bu,ga[:,1])
        row=sg*(kronrows(cov,N[idx]@Q)-kronrows(dv,2*k[idx,side,None]*(y@Q)))
        blocks.append(row);rhs.append(limit-sg*k[idx,side]+row@x)
    balls=prev.prev.elastic.balls;_,pos,normals=balls.frame(J,pm,pn)
    gap,pair=balls.pairs(pos,normals,r,9);i,j=pair.T
    b=pos[i]-pos[j]+r*(normals[i]+normals[j]);length=np.linalg.norm(b,axis=1);w=b/length[:,None]
    def side_rows(ids,sg):
        good=np.flatnonzero(ids<len(P));ii=ids[good]
        t=np.linalg.solve(g[ii],tr(P[ii])@w[good,:,None])[:,:,0]
        dd=bm.mul(B.fields[1][ii],t[:,0])+bm.mul(B.fields[2][ii],t[:,1])
        part=sg*kronrows(B.fields[0][ii],w[good]@Q)-r*kronrows(dd,N[ii]@Q)
        insert=sparse.csr_matrix((np.ones(len(good)),(good,np.arange(len(good)))),shape=(len(ids),len(good)))
        return insert@part
    row=-side_rows(i,1)-side_rows(j,-1)
    blocks.append(row);rhs.append(length-2*r+row@x)
    return sparse.vstack(blocks,format='csr'),np.concatenate(rhs),float(abs(k).max()),float(gap)


def difference_regularizer(plan,B):
    nr=plan['radial']+3;na=plan['angular'];a=np.ones(nr-2)
    L=sparse.diags([a,-2*a,a],[0,1,2],shape=(nr-2,nr))
    row=np.repeat(np.arange(na),3);col=(row+np.tile([-1,0,1],na))%na
    U=sparse.csr_matrix((np.tile([1.,-2.,1.],na),(row,col)),shape=(na,na))
    M=sparse.vstack([sparse.kron(L,sparse.eye(na)),sparse.kron(sparse.eye(nr),U)])
    if M.shape[1]!=B.n:raise ValueError('basis shape')
    M=sparse.kron(sparse.eye(3),M,format='csr')
    return sparse.vstack([M,-M],format='csr')


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048)
    X=cap.base.Movie.load('input/movie-0.npz')
    zs=[prev.loadz(f'parent/final-six-{i}.npz') for i in range(4)]
    q,ranking=choose_clock(zs)
    report=dict(parent=47503768811,clock=q.tolist(),pointwise_clock_fits=ranking,steps=[],trials=[],final=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    save()
    plan=cfg['plan'];r=cfg['target_reach'];eps=cfg['design_error']
    data=[]
    for z in zs:
        B=five.outer_basis(X,z['s'],z['u'],plan)
        im=np.flatnonzero(z['times']==.5)[0];J0=z['world'][im];P0=cap.tangent(J0)
        G=tr(P0)@P0
        if np.max(abs(G-z['reference']))>2e-10:raise ArithmeticError('input midpoint mismatch')
        C=tr(np.linalg.inv(np.linalg.cholesky(G)))
        data.append((B,im,J0,C))
    B=data[0][0];nv=3*B.n;x=np.zeros(nv);solutions=[]
    reg=difference_regularizer(plan,B)
    def slack(m,v):return sparse.hstack([m,sparse.csr_matrix(np.full((m.shape[0],1),v))],format='csr')
    A=[slack(reg,0.)];right=[np.full(reg.shape[0],cfg['second_difference'])]
    for rep in range(cfg['exchanges']):
        stats=[]
        for z,(B,im,J0,C) in zip(zs[:3],data[:3]):
            d=common(B,x);times=z['times']
            for it in sorted(set(range(0,len(times),cfg['stride']))|{len(times)-1,im}):
                Q=rigid(times[it],q);j=z['world'][it]
                m,b,v=difference_bounds(B,d,J0,j,C,Q,x,eps,cfg['peaks'])
                g,h,k,gap=geometry(B,j+d@Q.T,z['poles'][it],z['pole_normals'][it],Q,x,r,cfg['bend_design'])
                A.extend([slack(m,-1.),slack(g,0.)]);right.extend([b,h]);stats.append([v,k,gap])
        MA=sparse.vstack(A,format='csr');rb=np.concatenate(right)
        res=linprog(np.r_[np.zeros(nv),1.],A_ub=MA,b_ub=rb,
                    bounds=[(-cfg['coefficient'],cfg['coefficient'])]*nv+[(-eps,1.)],
                    method='highs',options=dict(time_limit=95.))
        rec=dict(iteration=rep,cuts=len(rb),nonzeros=MA.nnz,read=np.max(stats,axis=0).tolist(),status=res.status)
        report['steps'].append(rec);save()
        if not res.success:break
        x=.80*res.x[:-1]+.20*x
        rec['relaxed_objective']=float(res.fun)
        solutions.append(x.copy());np.savez_compressed(out/'completed-affine-models.npz',controls=np.stack(solutions),clock=q)
        print('COMMON_ROTATED_FINITE_STEP',json.dumps(rec),flush=True);save()
    def measure(z,datum,coef,idx):
        B,im,J0,C=datum;d=common(B,coef);P0=cap.tangent(J0+d);G=tr(P0)@P0;vals=[]
        for it in idx:
            j=z['world'][it]+d@rigid(z['times'][it],q).T
            e=float(abs(cap.metric_info(j,G)[0]-1).max());k=float(abs(prev.shape.principal(j)[0]).max())
            gap=float(prev.prev.pair_gap(j,z['poles'][it],z['pole_normals'][it],r));vals.append([e,k,gap])
        return np.max(vals,axis=0).tolist()
    trial_ids=[sorted(set(range(0,len(z['times']),cfg['trial_stride']))|{len(z['times'])-1,len(z['times'])//2}) for z in zs[:3]]
    zero=np.zeros(nv);parent=[measure(z,b,zero,idx) for z,b,idx in zip(zs[:3],data[:3],trial_ids)]
    best=max(k[0] for k in parent);keep=zero;report['baseline']=parent
    for it in (sorted({len(solutions)//2,len(solutions)-1}) if solutions else []):
        for amp in cfg['scales']:
            co=amp*solutions[it]
            vals=[measure(z,b,co,idx) for z,b,idx in zip(zs[:3],data[:3],trial_ids)]
            e,k,gap=np.max(vals,axis=0);report['trials'].append([it,amp,vals]);save()
            if e<best-1e-7 and k<cfg['bend_accept'] and gap<1e-8:
                best=e;keep=co.copy();report['accepted']=[it,amp]
                np.savez_compressed(out/'accepted-common-field.npz',controls=keep.reshape(3,-1).T,clock=q)
            print('COMMON_ROTATED_TRIAL',it,amp,vals,flush=True)
    for j,(z,(B,im,J0,C)) in enumerate(zip(zs,data)):
        d=common(B,keep);p=cap.tangent(J0+d);z['reference']=tr(p)@p
        for it,t in enumerate(z['times']):z['world'][it]+=d@rigid(t,q).T
        block=prev.prev.field.Block(z,cfg,1)
        detail=block.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        detail['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),r))
        report['final'].append(detail)
        np.savez_compressed(out/f'final-six-{j}.npz',**z);save()
        print('COMMON_ROTATED_FULL',j,json.dumps(detail),flush=True)
    report['max_component']=float(abs(keep).max());report['max_control_norm']=float(np.linalg.norm(keep.reshape(3,-1),axis=0).max());save()


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
