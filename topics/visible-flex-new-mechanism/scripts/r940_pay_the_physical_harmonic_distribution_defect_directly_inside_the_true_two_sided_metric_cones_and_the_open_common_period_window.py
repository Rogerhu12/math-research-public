"""Minimax the largest actual registered positive-measure discrepancy under both full tensor and contact constraints."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,block_diag,hstack,vstack,load_npz
from scipy.optimize import linprog
from local_world_exchange import fixed_constraints
from intrinsic_reduced_world import reduced_columns
from common_invariant_step import forward_forms,true_velocity
from sparse_cartesian_world import SiteRows
from coupled_physical_world import CoupledPhysicalWorld
from canonical_joint_normal import report



class MissingMetric:
    def __init__(self,path,world_columns):
        d=np.load(path/'extra-real-held-time-and-material-whitened-torus-metric-rows.npz')
        ix=d['time_index'];t=d['times'][ix];k=d['knot_time'];p=d['site_index']
        self.ix=ix;self.A=d['A'];self.jac=d['jacobian'];self.nm=self.jac.shape[-1]-3
        self.left=np.clip(np.searchsorted(k,t,side='right')-1,0,len(k)-2)
        w=(t-k[self.left])/(k[self.left+1]-k[self.left]);self.w=w*w*(3-2*w)
        self.dchart=d['target_chart'][p];self.dH=d['target_shared'][:,p]
        self.world_columns=world_columns
        self.epsilon=float(abs(np.linalg.eigvalsh(self.A)-1).max())

    def constraints(self,x,starts,sc,sh,e0):
        loc=np.array([P[:self.nm]@x[starts[i]:starts[i+1]] for i,P in enumerate(self.world_columns)])
        ax=(1-self.w[:,None])*loc[self.left]+self.w[:,None]*loc[self.left+1]
        packed=np.einsum('nli,ni->nl',self.jac[:,:,:self.nm],ax)+self.jac[:,:,self.nm:]@x[sc:sc+3]
        dA=packed[:,[0,1,1,2]].reshape(-1,2,2)
        dtarget=x[sh]*self.dchart+np.tensordot(x[sc:sc+3],self.dH,axes=1)
        out=[];rhs=[];mx=0.
        for sign in (-1.,1.):
            er=sign*(self.A+dA-np.eye(2))-(sign+e0)*dtarget-(e0+x[-2])*np.eye(2)
            ev,V=np.linalg.eigh(er);val=ev[:,1];mx=max(mx,float(val.max()))
            ids=np.argsort(-val)[:150]
            im=np.array([np.flatnonzero(self.ix==i)[np.argmax(val[self.ix==i])] for i in np.unique(self.ix)])
            ids=np.unique(np.r_[ids,im]);v=V[ids,:,1];row=np.zeros((len(v),len(x)))
            v3=np.column_stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))
            raw=sign*np.einsum('nl,nli->ni',v3,self.jac[ids])
            for k,P in enumerate(self.world_columns):
                for side,bary in ((0,1-self.w[ids]),(1,self.w[ids])):
                    pos=np.flatnonzero(self.left[ids]+side==k)
                    if len(pos):row[pos,starts[k]:starts[k+1]]+=(raw[pos,:self.nm]@P[:self.nm])*bary[pos,None]
            row[:,sc:sc+3]=raw[:,self.nm:]
            ray=lambda mat:np.einsum('ni,nij,nj->n',v,mat[ids],v)
            for k in range(3):row[:,sc+k]-=(sign+e0)*ray(self.dH[k])
            row[:,sh]=-(sign+e0)*ray(self.dchart);row[:,-2]=-1.
            out.append(row);rhs.extend(e0-sign*(ray(self.A)-1.))
        return mx,out,rhs


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    raw=dict(np.load(p/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz'))
    chart=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    ep=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
    m=dict(np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz'))
    extra=np.load(p/'new-three-shared-harmonic-period-and-area-responses.npz')
    window=next(v for v in json.loads((p/'uniform-open-three-common-invariant-window-and-free-initial-diameter.json').read_text())['rows'] if v['all_pass'])
    cap=float(bank['cap']);G,z,tt,shape=bank['gram'],bank['sites'],bank['times'],tuple(bank['shape'])
    n=len(tt);nw=3*np.prod(shape)+3
    g,chart_var,props=forward_forms(raw,chart,z)
    Q=np.linalg.inv(np.linalg.cholesky(g));Qt=Q.swapaxes(1,2);A=Q@G@Qt
    dChart=Q@chart_var@Qt;dS=np.array([Q@v@Qt for v in props]);e0=float(abs(np.linalg.eigvalsh(A)-1).max())
    original=np.c_[raw['xyz'].transpose(0,3,1,2).reshape(n,-1),raw['return_derivative']]
    phases=[];projs=[];returns=[];af=[];ar=[]
    derivative=m['derivative'];w=m['w'];seen=m['computed'];res=m['residual'];scale=float(abs(res).max())
    for i in range(n):
        base=p/f'sparse-actual-phase-{i:02d}'
        a=dict(np.load(str(base)+'-metric-frame-and-global-multipliers.npz'));geo=load_npz(str(base)+'-focal-chord-diameter.npz')
        st=SiteRows.restore(a['q'],a['Y'],shape,a['affine']);phases.append((st,a,geo))
        ids=np.flatnonzero((m['knots_index']==i)|(m['knots_index']+1==i))
        ww=derivative[ids].reshape(-1,nw-3);ww=ww[np.max(abs(ww),axis=1)>0]
        Arow=np.pad(np.vstack((ww.real,ww.imag)),((0,0),(0,3))) if len(ww) else None
        proj,_=reduced_columns(st,a,geo,A[i],Q,shape,keep=9,waves=Arow)
        # Retain the physically validated parent direction even if it lies outside the new spectral subspace.
        v=np.column_stack([original[i],proj]);U,s,_=np.linalg.svd(v,full_matrices=False);v=U[:,s>1e-9]
        R=np.zeros((nw,3));R[-3:]=np.linalg.inv(a['eq'][:,-3:]);returns.append(R);projs.append(v)
        af.append(np.moveaxis(np.array([true_velocity(st,a,k,Q) for k in v.T]),0,1))
        ar.append(np.array([true_velocity(st,a,k,Q) for k in R.T]))
    ar=np.moveaxis(np.array(ar),1,0)
    held=MissingMetric(p,projs)
    e0=max(e0,held.epsilon)
    sizes=[v.shape[1] for v in projs];starts=np.r_[0,np.cumsum(sizes)]
    sc=int(starts[-1]);sh=sc+3;dx=sh+1;ny=dx+5
    # Coordinates: independent physical node blocks, 3 shared invariants, 1 genuine chart direction,
    # endpoint harmonic shifts, physical diameter budget, complete tensor error and character envelope.
    P=hstack([block_diag(projs,format='csr'),csr_matrix(np.vstack(returns)),csr_matrix((n*nw,6))],format='csr')
    last=np.zeros((4,ny));last[:,dx:dx+4]=np.eye(4)
    lift=vstack([P,csr_matrix(last)],format='csr')
    world=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    M,b,eq,_,_=fixed_constraints(ep,phases,cap,world,nw,0)
    matrix=[M@lift,P,-P];rhs=[b,np.tile(np.r_[np.full(nw-3,.0035),np.full(3,.018)],n),
                             np.tile(np.r_[np.full(nw-3,.0035),np.full(3,.018)],n)]
    ids=np.arange(np.prod(shape)).reshape(shape);smooth=[]
    for a in (0,1):
        v=np.column_stack([np.roll(ids,1,a).ravel(),ids.ravel(),np.roll(ids,-1,a).ravel()])
        smooth.append(csr_matrix((np.tile([1.,-2.,1.],len(v)),(np.repeat(np.arange(len(v)),3),v.ravel())),shape=(len(v),len(v))))
    ds=vstack(smooth,format='csr');sm=hstack([block_diag([ds]*3),csr_matrix((3*ds.shape[0],3))])
    ss=block_diag([sm]*n,format='csr')@P;matrix.extend((ss,-ss));rhs.extend([np.full(ss.shape[0],.0045)]*2)
    D=[];offsets=[]
    for j in range(len(m['k'])):
        ids=np.flatnonzero(seen[:,j]);nons=np.ones(len(w),bool);nons[ids]=False
        if np.any(w[nons]>0):raise ArithmeticError('partial center response')
        dj=np.zeros((len(w),ny),complex)
        for i in ids:
            k=int(m['knots_index'][i])
            for b0 in range(2):
                ix=k+b0
                dj[i,starts[ix]:starts[ix+1]]=m['knots_weights'][i,b0]*(derivative[i,j]@projs[ix][:-3])
            dj[i,sc:sc+3]=extra['derivative'][i,j]
        D.extend((dj[ids]-w@dj)/scale);offsets.extend(res[ids,j]/scale)
    D=np.asarray(D);offsets=np.asarray(offsets)
    fixed=vstack(matrix,format='csr');br=np.concatenate(rhs);matrix=[fixed];rhs=[br]
    lim=[window[k] for k in ('half_H00','half_H01','half_log_area')]
    bounds=[(None,None)]*sc+[(-x,x) for x in lim]+[(0.,1.)]+[(-.002,.002)]*2+[(-.0015,.002),(-.06,-.00025),(.4,1.05)]
    x=np.zeros(ny);x[-1]=1.;obj=np.zeros(ny);obj[-1]=1.;obj[-2]=.01
    best=None;history=[]
    for it in range(36):
        wf=offsets+D@x
        idx=np.arange(len(wf));directions=wf/np.maximum(abs(wf),1.e-25)
        W=np.real(directions[:,None].conj()*D);W[:,-1]=-1.
        matrix.append(csr_matrix(W));rhs.append(-np.real(directions.conj()*offsets))
        ds=x[sh]*dChart+np.tensordot(x[sc:sc+3],dS,axes=1)
        da=np.array([np.tensordot(v,x[starts[i]:starts[i+1]],axes=(1,0)) for i,v in enumerate(af)])
        da+=np.tensordot(x[sc:sc+3],ar,axes=(0,0))
        excess=0.;extra_rows=[];extra_rhs=[]
        for sign in (-1.,1.):
            er=sign*(A+da-np.eye(2))-(sign+e0)*ds-(e0+x[-2])*np.eye(2)
            ev,V=np.linalg.eigh(er);val=ev[...,1];excess=max(excess,float(val.max()))
            arg=np.argmax(val,axis=0);sc0=val[arg,np.arange(len(z))];pp=np.argsort(-sc0)[:190];time=arg[pp]
            pp=np.r_[pp,np.argmax(val,axis=1)];time=np.r_[time,np.arange(n)]
            for t in range(n):
                ids=pp[time==t]
                if not len(ids):continue
                v=V[t,ids,:,1];rows=np.zeros((len(ids),ny))
                rows[:,starts[t]:starts[t+1]]=sign*np.einsum('ni,nlij,nj->nl',v,af[t][ids],v)
                for i in range(3):
                    rows[:,sc+i]=np.einsum('ni,nij,nj->n',v,sign*ar[i,t,ids]-(sign+e0)*dS[i,ids],v)
                rows[:,sh]=-(sign+e0)*np.einsum('ni,nij,nj->n',v,dChart[ids],v)
                rows[:,-2]=-1.;extra_rows.append(rows)
                extra_rhs.extend(e0-sign*(np.einsum('ni,nij,nj->n',v,A[t,ids],v)-1.))
        he,hr,hb=held.constraints(x,starts,sc,sh,e0)
        excess=max(excess,he);extra_rows.extend(hr);extra_rhs.extend(hb)
        metric=e0+x[-2]+excess;wval=float(abs(wf).max())
        event=dict(it=it,work_epoch=float(x[-2]),metric_upper=metric,computed_wave_relative=wval,unpriced_baseline_relative=float(np.max(np.where(seen,0,abs(res)))/scale))
        history.append(event)
        if it and metric<=e0-1.e-5 and (best is None or wval<best[0]):
            best=wval,x.copy(),metric
            a=raw.copy();nodes=np.asarray([(projs[t]@x[starts[t]:starts[t+1]]) for t in range(n)])
            a['xyz']=nodes[:,:-3].reshape(n,3,*shape).transpose(0,2,3,1);a['return_derivative']=nodes[:,-3:]
            a['extra_chart_coefficients']=a['extra_chart_coefficients']*x[sh]
            a['shared_period_area_increment']=x[sc:sc+3];a['relative_cap']=x[dx+2];a['endpoint_translation_increment']=x[dx:dx+2]
            np.savez_compressed(out/'common-period-and-area-released-time-local-shape-direction.npz',**a)
        print('direct physical positive harmonic minimax under full intrinsic sample',event,flush=True)
        if it and excess<=1e-7 and wval<=x[-1]+1e-6:break
        matrix.append(csr_matrix(np.vstack(extra_rows)));rhs.append(np.asarray(extra_rhs))
        sol=linprog(obj,A_ub=vstack(matrix,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds,method='highs',
                    options=dict(time_limit=100.,primal_feasibility_tolerance=4e-8))
        if not sol.success:
            print('minimax solver status',sol.status,sol.message,flush=True);break
        x=sol.x
    result=dict(initial_metric=e0,baseline_wave=scale,history=history,retained=best is not None,
                linear_measured_wave=(best[0]*scale if best else None),metric=(best[2] if best else None),
                all_time_observed_mode_count=len(D))
    report(out,'direct-minimax-of-the-actual-positive-area-wave-under-complete-sampled-geometry-and-metric.json',result)
    print('physical minimax final',result['retained'],result['linear_measured_wave'],result['metric'],flush=True)


if __name__=='__main__':main()
