"""Separate the shape time factors, the uniform intrinsic invariants, and the single comparison coordinate chart."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,load_npz
from scipy.optimize import linprog
from entire_target_chart import TargetChart,field,rigorous_lipschitz
from local_world_exchange import fixed_constraints
from all_time_positive_shape_gate import full_time_density
from sparse_cartesian_world import SiteRows
from coupled_physical_world import CoupledPhysicalWorld
from canonical_joint_normal import report


def forward_forms(data,control,z):
    c=control
    H=c['H'];M=np.linalg.inv(H)
    T=TargetChart(c['density_frequencies'],c['density_coefficients'],M,c['area'],c['normalizer'])
    q=z.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    for v in c['chart_layers']:
        vel,D=field(q,c['chart_frequencies'],v);q+=vel;J=(np.eye(2)+D)@J
    u,gu=T.values(q);rho=T.density_scale*np.exp(u);Jt=J.swapaxes(1,2)
    g=rho[:,None,None]*(Jt@M@J)
    a,b=H[0];M0=np.array([[1,0],[0,-(1+b*b)/(a*a)]]);M1=np.array([[0,1],[1,2*b/a]])
    props=[-rho[:,None,None]*(Jt@M@v@M@J) for v in (M0,M1)]+[g]
    vel,D=field(q,data['extra_chart_frequency'],data['extra_chart_coefficients'])
    e=(D@J).swapaxes(1,2)@M@J
    chart=rho[:,None,None]*(e+e.swapaxes(1,2))+np.sum(gu*vel,axis=1)[:,None,None]*g
    return g,chart,props


def extra_waves(d,measure):
    w=measure['w'];err=measure['residual'];take=measure['selected'];norm=float(abs(err).max())
    waves=[]
    for j in range(len(measure['k'])):
        ids=np.flatnonzero(take[:,j]);D=d[:,j]-w@d[:,j]
        for unit in (np.ones(len(ids),complex),-np.ones(len(ids),complex),1j*np.ones(len(ids)),
                     -1j*np.ones(len(ids)),err[ids,j]/np.maximum(abs(err[ids,j]),1.e-25)):
            waves.extend((unit[:,None].conj()*D[ids]).real/norm)
    return np.array(waves)


def true_velocity(st,pr,d,Q):
    T=Q@pr['J'].swapaxes(1,2)
    Y=T@pr['Y'][:,1:3];V=T@st.eval_coeff(d)[:,1:3]
    v=V@Y.swapaxes(1,2)
    return v+v.swapaxes(1,2)



def pack_matrix(v):
    return v[..., [0,1,1,2]].reshape(*v.shape[:-1],2,2)


class HeldSites:
    def __init__(self,path,raw):
        d=np.load(path/'extra-real-held-time-and-material-whitened-torus-metric-rows.npz')
        ids=d['site_index'];time=d['times'][d['time_index']];knots=d['knot_time']
        self.q=d['time_index'];self.J=d['jacobian'];self.A=d['A']
        self.lo=np.clip(np.searchsorted(knots,time,side='right')-1,0,len(knots)-2);self.hi=self.lo+1
        w=(time-knots[self.lo])/(knots[self.hi]-knots[self.lo]);w=w*w*(3-2*w)
        pc=raw['xyz'].transpose(0,3,1,2).reshape(len(knots),-1);nm=pc.shape[1]
        self.left=(1-w)[:,None,None]*pack_matrix(np.einsum('nlj,nj->nl',self.J[:,:,:nm],pc[self.lo]))
        self.right=w[:,None,None]*pack_matrix(np.einsum('nlj,nj->nl',self.J[:,:,:nm],pc[self.hi]))
        self.physical=pack_matrix(np.moveaxis(self.J[:,:,nm:],-1,0))
        self.target=d['target_shared'][:,ids];self.chart=d['target_chart'][ids]
        self.epsilon=float(abs(np.linalg.eigvalsh(self.A)-1).max())

    def inspect(self,x,n,e0):
        col=n+1
        delta=x[self.lo,None,None]*self.left+x[self.hi,None,None]*self.right+np.tensordot(x[col:col+3],self.physical,axes=1)
        target=x[n]*self.chart+np.tensordot(x[col:col+3],self.target,axes=1)
        rr=[];bb=[];worst=0.
        for sign in (-1.,1.):
            err=sign*(self.A+delta-np.eye(2))-(sign+e0)*target-(e0+x[-1])*np.eye(2)
            eig,U=np.linalg.eigh(err);eps=eig[:,1];worst=max(worst,float(eps.max()))
            ids=np.argsort(-eps)[:210]
            im=np.array([np.flatnonzero(self.q==i)[np.argmax(eps[self.q==i])] for i in np.unique(self.q)])
            ids=np.unique(np.r_[ids,im]);v=U[ids,:,1]
            mat=np.zeros((len(ids),len(x)));irow=np.arange(len(ids))
            def proj(t):return np.einsum('ni,nij,nj->n',v,t[ids],v)
            mat[irow,self.lo[ids]]=sign*proj(self.left)
            mat[irow,self.hi[ids]]=sign*proj(self.right)
            mat[:,n]=-(sign+e0)*proj(self.chart)
            for h in range(3):mat[:,col+h]=proj(sign*self.physical[h]-(sign+e0)*self.target[h])
            mat[:,-1]=-1.;rr.append(mat);bb.extend(e0-sign*(proj(self.A)-1.))
        return worst,rr,bb


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    raw=dict(np.load(p/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz'))
    cmp=dict(np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz'))
    bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    ep=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
    m=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
    invariant=np.load(p/'new-three-shared-harmonic-period-and-area-responses.npz')
    window=json.loads((p/'uniform-open-three-common-invariant-window-and-free-initial-diameter.json').read_text())['rows']
    window=next(v for v in window if v['all_pass'])
    parent=json.loads((p/'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json').read_text())
    world=CoupledPhysicalWorld(p,'verified_endpoint_compensation')
    tt=bank['times'];n=len(tt);shape=tuple(bank['shape']);G=bank['gram'];cap=float(bank['cap'])
    pc=np.c_[raw['xyz'].transpose(0,3,1,2).reshape(n,-1),raw['return_derivative']]
    nw=pc.shape[1];ny=n+8;col=n+1
    # α_0…α_{n-1}, comparison-chart step, common H00/H01/log A,
    # two terminal harmonic translations, true diameter variation, tensor error.
    P=np.zeros((nw*n+4,ny));P[-4:,-4:]=np.eye(4)
    g,ch,props=forward_forms(raw,cmp,bank['sites'])
    Q=np.linalg.inv(np.linalg.cholesky(g));Qt=Q.swapaxes(1,2)
    A=Q@G@Qt;dH=Q@ch@Qt;dS=np.array([Q@v@Qt for v in props])
    held=HeldSites(p,raw)
    e0=max(held.epsilon,float(np.max(abs(np.linalg.eigvalsh(A)-1))))
    phases=[];dA=[];dR=[]
    for i,t in enumerate(tt):
        base=p/f'sparse-actual-phase-{i:02d}'
        a=dict(np.load(str(base)+'-metric-frame-and-global-multipliers.npz'))
        st=SiteRows.restore(a['q'],a['Y'],shape,a['affine']);phases.append((st,a,load_npz(str(base)+'-focal-chord-diameter.npz')))
        v=np.zeros((nw,3));v[-3:]=np.linalg.inv(a['eq'][:,-3:])
        P[i*nw:(i+1)*nw,i]=pc[i];P[i*nw:(i+1)*nw,col:col+3]=v
        dA.append(true_velocity(st,a,pc[i],Q));dR.append([true_velocity(st,a,k,Q) for k in v.T])
    dA,dR=np.array(dA),np.moveaxis(np.array(dR),1,0)
    M,rhs,eq,_,_=fixed_constraints(ep,phases,cap,world,nw,0)
    residual=eq@P
    if np.max(abs(residual[:,col:col+3]-np.tile(np.eye(3),(n,1))))>2e-7 or np.max(abs(residual[:,:n]))>2e-7:
        raise ArithmeticError('actual shared invariant columns in different gauges')
    if not np.array_equal(m['times'],invariant['times']) or not np.array_equal(m['k'],invariant['k']):
        raise ArithmeticError('harmonic bank mismatch')
    wave,wr=full_time_density(p,tt,nw,nw*n+4)
    wrate=wave@P;wrate[:,col:col+3]=extra_waves(invariant['derivative'],m)
    L=np.vstack([M@P,wrate]);rhs=np.r_[rhs,wr]
    inferred=[];alphamax=np.ones(n)
    for j,row in enumerate(parent['rows']):
        r=np.load(p/f'actual-complete-local-torus-world-step-{j}.npz');inferred.append((float(r['step']),r['time'],r['geometry']))
    rawtime=inferred[0][1]
    for i,t in enumerate(rawtime):
        valid=[h for h,s,geo in inferred if np.max(geo[i])<=.99995]
        if max(valid,default=0)>=.999:continue
        a=int(np.clip(np.searchsorted(tt,t,side='right')-1,0,n-2))
        z=(t-tt[a])/(tt[a+1]-tt[a]);z=z*z*(3-2*z)
        rr=np.zeros(ny);rr[a:a+2]=[1-z,z];L=np.vstack([L,rr])
        rhs=np.r_[rhs,max(.025,1.1*max(valid,default=0))]
    lim=[window[k] for k in ('half_H00','half_H01','half_log_area')]
    bounds=[(-.20,1.)]*n+[(-1.,1.)]+[(-v,v) for v in lim]+[(-.003,.003)]*2+[(-.0015,min(.002,window['cap_relative_upper'])),(-.10,.01)]
    obj=np.zeros(ny);obj[-1]=1.;x=np.zeros(ny);history=[];best=(np.inf,None)
    for it in range(38):
        delta=x[:n,None,None,None]*dA+np.tensordot(x[col:col+3],dR,axes=(0,0))
        target=x[n]*dH+np.tensordot(x[col:col+3],dS,axes=(0,0))
        add=[];br=[];worst=0.
        for sign in (-1.,1.):
            err=sign*(A+delta-np.eye(2))-(sign+e0)*target-(e0+x[-1])*np.eye(2)
            ev,V=np.linalg.eigh(err);val=ev[...,1];worst=max(worst,float(val.max()))
            jj=np.argmax(val,axis=0);score=val[jj,np.arange(len(jj))];pp=np.argsort(-score)[:240];ti=jj[pp]
            ii=np.argmax(val,axis=1);pp=np.r_[pp,ii];ti=np.r_[ti,np.arange(n)];v=V[ti,pp,:,1]
            mat=np.zeros((len(pp),ny));mat[np.arange(len(pp)),ti]=sign*np.einsum('ni,nij,nj->n',v,dA[ti,pp],v)
            mat[:,n]=-(sign+e0)*np.einsum('ni,nij,nj->n',v,dH[pp],v)
            for h in range(3):
                mat[:,col+h]=np.einsum('ni,nij,nj->n',v,sign*dR[h,ti,pp]-(sign+e0)*dS[h,pp],v)
            mat[:,-1]=-1
            add.append(mat);br.extend(e0-sign*(np.einsum('ni,nij,nj->n',v,A[ti,pp],v)-1))
        new_excess,new_rows,new_right=held.inspect(x,n,e0)
        worst=max(worst,new_excess);add.extend(new_rows);br.extend(new_right)
        safe=float(x[-1]+worst)
        if safe<best[0]:best=safe,x.copy()
        history.append([it,e0+safe,worst])
        if it and worst<2e-8:break
        L=np.vstack([L,*add]);rhs=np.r_[rhs,br]
        sol=linprog(obj,A_ub=L,b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:break
        x=sol.x
    margin,x=best
    raw['xyz']=raw['xyz']*x[:n,None,None,None];raw['return_derivative']*=x[:n,None]
    raw['extra_chart_coefficients']*=x[n];raw['relative_cap']=x[-2];raw['endpoint_translation_increment']=x[-4:-2]
    raw['shared_period_area_increment']=x[col:col+3]
    np.savez_compressed(out/'common-period-and-area-released-time-local-shape-direction.npz',**raw)
    row=dict(initial=e0,full_linear_bound=e0+margin,phase_factors=x[:n],chart=x[n],
             common_period_area=x[col:col+3],cap_relative=x[-2],history=history,
             positive_center_linear_excess=float(np.max(wrate@x-wr)),certified_intrinsic_window=lim,extra_held_site_times=len(held.A),held_baseline=held.epsilon)
    report(out,'joint-shared-period-area-and-variable-time-physical-torus-factors.json',row)
    print('actual centered tensor, genuine common periods, area and complete world directions',row,flush=True)


if __name__=='__main__':main()
