"""Vary the physical torus, the common density, and the shared periods on the held two-jet contact bank."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,load_npz,vstack
from common_invariant_step import forward_forms,true_velocity
from local_world_exchange import fixed_constraints
from entire_target_chart import field
from coupled_physical_world import CoupledPhysicalWorld
from sparse_cartesian_world import SiteRows
from canonical_joint_normal import material,report


def basis(z,k):
    theta=(2*np.pi)*(z@k.T)
    return np.column_stack((np.cos(theta),np.sin(theta)))


def split(nodes,t):
    left=np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2)
    f=(t-nodes[left])/(nodes[left+1]-nodes[left])
    return left,f*f*(3-2*f)


def target_chart(c,z):
    q=z.copy()
    for d in c['chart_layers']:
        v,_=field(q,c['chart_frequencies'],d);q+=v
    return q


def pack(a):
    return a[...,([0,0,1]),([0,1,1])]


def quadratic(v):
    return np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]


def add_pair_nodes(rows,ids,j,f,raw,world,n):
    # raw is the physical-site covector before the shared period retraction.
    for d in range(len(world)):
        for side,w in ((0,1-f),(1,f)):
            coefficient=w*np.einsum('ni,ni->n',raw,world[d,j+side,:raw.shape[-1]])
            rows[ids,d*n+j+side]+=coefficient


class Data:
    def __init__(self,p):
        self.raw=dict(np.load(p/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz'))
        second=dict(np.load(p/'common-period-and-area-released-time-local-shape-direction.npz'))
        self.c=dict(np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz'))
        bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
        held=np.load(p/'extra-real-held-time-and-material-whitened-torus-metric-rows.npz')
        self.geo=np.load(p/'missing-true-held-torus-focal-and-oriented-contact-rows.npz')
        self.ep=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
        self.mo=np.load(p/'full-temporal-positive-physical-area-measure-and-its-compact-torus-shape-responses.npz')
        self.me=np.load(p/'new-three-shared-harmonic-period-and-area-responses.npz')
        self.z=held['sites'];self.n0=len(bank['sites']);self.cap=float(bank['cap'])
        self.t=bank['times'];n=self.n=len(self.t);self.shape=tuple(bank['shape'])
        self.nm=3*np.prod(self.shape);nw=self.nm+3
        self.world=np.array([np.c_[d['xyz'].transpose(0,3,1,2).reshape(n,-1),d['return_derivative']] for d in (self.raw,second)])
        # Add real smooth directions from the measured near-contact and spectral cones.
        # The extra columns depend on the local curved shape and cover their entire spatial support.
        g=self.geo;jt=g['times'][g['time_index']];ht=held['times'][held['time_index']]
        K1,K2=np.meshgrid(np.arange(self.shape[0]),np.arange(self.shape[1]),indexing='ij')
        filt=(1+3*np.sin(np.pi*K1/self.shape[0])**2+3*np.sin(np.pi*K2/self.shape[1])**2)**-1.5
        def smooth(rows):
            v=rows.reshape(-1,3,*self.shape)
            return np.fft.ifft2(np.fft.fft2(v,axes=(-2,-1))*filt,axes=(-2,-1)).real.reshape(-1,self.nm)
        lifted=[]
        rawgj=g['jacobian'];rg=g['value'];kin=g['kind'];hg=held['A'];hh=held['jacobian']
        for i,t in enumerate(self.t):
            width=max(t-self.t[max(0,i-1)],self.t[min(n-1,i+1)]-t)
            gi=np.flatnonzero(abs(jt-t)<=width+.00000001);hi=np.flatnonzero(abs(ht-t)<=width+.00000001)
            blocks=[]
            for kind in (0,1):
                ids=gi[kin[gi]==kind]
                if len(ids):
                    ids=ids[np.argsort(-rg[ids])[:40]]
                    blocks.append(smooth(rawgj[ids,:self.nm]))
            lam,U=np.linalg.eigh(hg[hi]);score=np.max(abs(lam-1),axis=1)
            ii=np.argsort(-score)[:80];sid=hi[ii];vv=U[ii,:,np.argmax(abs(lam[ii]-1),axis=1)]
            metric_rows=np.einsum('nk,nki->ni',quadratic(vv),hh[sid,:,:self.nm])
            blocks.append(smooth(metric_rows))
            A=np.vstack([v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-12) for v in blocks])
            _,sing,V=np.linalg.svd(A,full_matrices=False);P=smooth(V[:5])
            maxabs=np.max(abs(P),axis=1)
            if np.min(maxabs)<=1e-12:raise ArithmeticError('degenerate measured geometry basis')
            P=.0024*P/maxabs[:,None]
            a=np.load(p/f'sparse-actual-phase-{i:02d}-metric-frame-and-global-multipliers.npz')
            ret=-np.linalg.solve(a['eq'][:,-3:],a['eq'][:,:self.nm]@P.T).T
            lifted.append(np.c_[P,ret])
        self.world=np.concatenate((self.world,np.array(lifted).swapaxes(0,1)),axis=0)
        self.nd=len(self.world)
        self.k=self.c['density_frequencies'];self.nc=len(self.c['density_coefficients'])
        self.d0=self.nd*n;self.sc=self.d0+self.nc;self.chart=self.sc+3;self.translation=self.chart+1
        self.capcol=self.translation+2;self.eps=self.capcol+1;self.wave=self.eps+1;self.size=self.wave+1
        g,ch,props=forward_forms(self.raw,self.c,self.z)
        Q=np.linalg.inv(np.linalg.cholesky(g));Qt=Q.swapaxes(1,2)
        self.chartD=pack(Q@ch@Qt);self.sharedD=pack(np.array([Q@a@Qt for a in props]))
        self.q=target_chart(self.c,self.z)
        gz=material((97,101),.273);self.grid=gz
        self.gridPhi=basis(gz,self.k);u=self.gridPhi@self.c['density_coefficients']
        self.Z=float(np.exp(u).mean());self.mean=np.exp(u)@self.gridPhi/(np.exp(u).sum())
        self.phi=basis(self.q,self.k)-self.mean
        G=bank['gram'];A=Q[:self.n0]@G@Qt[:self.n0]
        self.A=pack(np.concatenate([A.reshape(-1,2,2),held['A']]))
        self.site=np.r_[np.tile(np.arange(self.n0),n),held['site_index']]
        self.time=np.r_[np.repeat(self.t,self.n0),held['times'][held['time_index']]]
        self.Jbig=held['jacobian']
        self.Wmat=[];self.Rmat=[];self.phases=[]
        self.P=np.zeros((n*nw+4,self.size))
        for i,t in enumerate(self.t):
            stem=p/f'sparse-actual-phase-{i:02d}'
            a=dict(np.load(str(stem)+'-metric-frame-and-global-multipliers.npz'))
            st=SiteRows.restore(a['q'],a['Y'],self.shape,a['affine'])
            self.phases.append((st,a,load_npz(str(stem)+'-focal-chord-diameter.npz')))
            ret=np.zeros((nw,3));ret[-3:]=np.linalg.inv(a['eq'][:,-3:])
            self.Wmat.append([pack(true_velocity(st,a,v,Q[:self.n0])) for v in self.world[:,i]])
            self.Rmat.append([pack(true_velocity(st,a,v,Q[:self.n0])) for v in ret.T])
            for d in range(self.nd): self.P[i*nw:(i+1)*nw,d*n+i]=self.world[d,i]
            self.P[i*nw:(i+1)*nw,self.sc:self.sc+3]=ret
        self.P[-4:-2,self.translation:self.translation+2]=np.eye(2);self.P[-2,self.capcol]=1
        self.Wmat=np.array(self.Wmat).transpose(0,2,3,1).reshape(-1,3,self.nd)
        self.Rmat=np.array(self.Rmat).transpose(0,2,3,1).reshape(-1,3,3)
        self.threshold=np.max(abs(np.linalg.eigvalsh(self.A[:,[0,1,1,2]].reshape(-1,2,2))-1))
        L,wr,_,_,_=fixed_constraints(self.ep,self.phases,self.cap,
                  CoupledPhysicalWorld(p,'verified_endpoint_compensation'),nw,0)
        self.M=[csr_matrix(L@self.P)];self.b=[wr]
        self.add_geometry()
        self.add_intrinsic()
        self.prepare_waves()

    def add_geometry(self):
        g=self.geo;j,f=split(self.t,g['times'][g['time_index']]);raw=g['jacobian']
        n=len(j);row=np.zeros((n,self.size));ids=np.arange(n)
        add_pair_nodes(row,ids,j,f,raw[:,:self.nm],self.world,self.n)
        row[:,self.sc:self.sc+3]=raw[:,self.nm:]
        cap=np.where(g['kind']==2,-1,g['value']);row[:,self.capcol]=cap
        upper=np.where(g['kind']==2,1,.9998)-g['value']
        self.M.append(csr_matrix(row));self.b.append(upper)

    def add_intrinsic(self):
        # K = (sum frequency_weight*coeff*basis) Z exp(-u)/(2A), at coordinates of the fixed flat torus.
        c=self.c;k=self.k;H=c['H'];a,b=H[0];fac=(2*np.pi)**2
        dh=(np.array([[1.,0.],[0.,-(1+b*b)/a**2]]),np.array([[0.,1.],[1.,2*b/a]]))
        weight=lambda m:np.tile(fac*np.einsum('pi,ij,pj->p',k,m,k),2)
        phi=self.gridPhi;v=c['density_coefficients'];ww=weight(H);P=phi@(v*ww)
        Z=self.Z;rho=c['area']*np.exp(phi@v)/Z
        alpha=(self.cap/10.)**2/(2*rho);kr=alpha*P
        # Preserve a feasible margin if the parent already sits next to the focal limit.
        limit=max(.985,float(np.max(abs(kr)))+.00002)
        d=np.zeros((len(phi),self.size));d[:,self.d0:self.sc]=alpha[:,None]*(phi*ww-P[:,None]*(phi-self.mean))
        for h in (0,1):d[:,self.sc+h]=alpha*(phi@(v*weight(dh[h])))
        d[:,self.sc+2]=-kr;d[:,self.capcol]=2*kr
        self.M.extend([csr_matrix(d),csr_matrix(-d)]);self.b.extend([limit-kr,limit+kr])
        self.curvature_work=float(np.max(abs(kr)))

    def prepare_waves(self):
        m=self.mo;w=m['w'];seen=m['computed'];res=m['residual'];self.scale=float(abs(res).max())
        self.waveD=[];self.offsets=[]
        for h in range(len(m['k'])):
            ids=np.flatnonzero(seen[:,h]);missing=np.ones(len(w),bool);missing[ids]=False
            if np.any(w[missing]>0):raise ArithmeticError('missing a true mixture support response')
            D=np.zeros((len(w),self.size),complex)
            for i in ids:
                j=m['knots_index'][i]
                for d in range(self.nd):
                    for s in range(2):
                        D[i,d*self.n+j+s]=m['knots_weights'][i,s]*(m['derivative'][i,h]@self.world[d,j+s,:self.nm])
                D[i,self.sc:self.sc+3]=self.me['derivative'][i,h]
            self.waveD.extend((D[ids]-w@D)/self.scale);self.offsets.extend(res[ids,h]/self.scale)
        self.waveD=np.asarray(self.waveD);self.offsets=np.asarray(self.offsets)

    def tensor_delta(self,x):
        n=self.n;old=n*self.n0
        alpha=x[:self.d0].reshape(self.nd,n)
        first=np.einsum('npkd,dn->npk',self.Wmat.reshape(n,self.n0,3,self.nd),alpha).reshape(-1,3)
        first+=self.Rmat@x[self.sc:self.sc+3]
        j,f=split(self.t,self.time[old:])
        q=np.einsum('dn,dni->ni',alpha,self.world[:,:,:self.nm])
        q=(1-f[:,None])*q[j]+f[:,None]*q[j+1]
        second=np.einsum('nki,ni->nk',self.Jbig[:,:,:self.nm],q)+self.Jbig[:,:,self.nm:]@x[self.sc:self.sc+3]
        da=np.vstack([first,second])
        dt=x[self.chart]*self.chartD+np.einsum('i,ijk->jk',x[self.sc:self.sc+3],self.sharedD)
        density=self.phi@x[self.d0:self.sc];dt+=density[:,None]*[1,0,1]
        return da,dt[self.site]

    def active_rows(self,ids,v,sign,e0):
        old=self.n*self.n0;z=self.site[ids];v3=quadratic(v)
        row=np.zeros((len(ids),self.size));a=np.flatnonzero(ids<old);b=np.flatnonzero(ids>=old)
        if len(a):
            i=ids[a];t=i//self.n0
            for d in range(self.nd):row[a,d*self.n+t]=sign*np.einsum('np,np->n',v3[a],self.Wmat[i,:,d])
            row[a,self.sc:self.sc+3]=sign*np.einsum('nk,nki->ni',v3[a],self.Rmat[i])
        if len(b):
            j,f=split(self.t,self.time[ids[b]]);r=np.einsum('nk,nki->ni',v3[b],self.Jbig[ids[b]-old])
            add_pair_nodes(row,b,j,f,sign*r[:,:self.nm],self.world,self.n)
            row[b,self.sc:self.sc+3]=sign*r[:,self.nm:]
        row[:,self.d0:self.sc]=-(sign+e0)*self.phi[z]
        row[:,self.chart]=-(sign+e0)*np.einsum('ni,ni->n',v3,self.chartD[z])
        for h in range(3):
            row[:,self.sc+h]-=(sign+e0)*np.einsum('ni,ni->n',v3,self.sharedD[h,z])
        row[:,self.eps]=-1
        return row,e0-sign*(np.einsum('ni,ni->n',v3,self.A[ids])-1.)

    def solve(self,prefix):
        n=self.n;x=np.zeros(self.size);x[self.wave]=1;e0=self.threshold
        objective=np.zeros(self.size);objective[self.eps]=1;objective[self.wave]=.08
        bounds=[(-.2,.7)]*(2*n)+[(-.42,.42)]*((self.nd-2)*n)+[(-.0018/(1+np.linalg.norm(k)**2),.0018/(1+np.linalg.norm(k)**2)) for k in np.tile(self.k,(2,1))]
        bounds += [(-1/512,1/512)]*2+[(-1/256,1/256),(-.8,1.)]+[(-.0005,.0005)]*2+[(-.0015,.0015),(-.08,.001),(.5,1.)]
        if len(bounds)!=len(x):raise AssertionError('inconsistent decision variable count')
        fixed=vstack(self.M,format='csr');fr=np.concatenate(self.b);self.M=[fixed];self.b=[fr]
        history=[];best=None
        for it in range(24):
            da,dt=self.tensor_delta(x);wave=self.offsets+self.waveD@x;actualwave=float(abs(wave).max())
            maximum=0.
            for sign in (-1.,1.):
                er=sign*(self.A+da-[1,0,1])-(sign+e0)*dt-(e0+x[self.eps])*np.array([1,0,1])
                E,V=np.linalg.eigh(er[:,[0,1,1,2]].reshape(-1,2,2));largest=E[:,1];maximum=max(maximum,float(largest.max()))
                label=np.argpartition(largest,-240)[-240:]
                for k in np.unique(self.time):
                    ii=np.flatnonzero(self.time==k);label=np.r_[label,ii[np.argmax(largest[ii])]]
                ids=np.unique(label);row,br=self.active_rows(ids,V[ids,:,1],sign,e0)
                self.M.append(csr_matrix(row));self.b.append(br)
            v=wave/np.maximum(abs(wave),1.e-18);wr=(v[:,None].conj()*self.waveD).real;wr[:,self.wave]=-1
            self.M.append(csr_matrix(wr));self.b.append(-(v.conj()*self.offsets).real)
            metric=e0+x[self.eps]+maximum;cost=metric+.08*actualwave
            rv=float(np.max(fixed@x-fr))
            history.append([it,metric,actualwave,rv])
            if it and metric<e0 and actualwave<1 and rv<3e-7 and (best is None or cost<best[0]):
                best=cost,metric,actualwave
                a=self.raw.copy();physical=np.einsum('dn,dni->ni',x[:self.d0].reshape(self.nd,n),self.world)
                a['xyz']=physical[:,:self.nm].reshape(n,3,*self.shape).transpose(0,2,3,1);a['return_derivative']=physical[:,-3:]
                a['shared_period_area_increment']=x[self.sc:self.sc+3];a['relative_cap']=x[self.capcol]
                a['extra_chart_coefficients']=a['extra_chart_coefficients']*x[self.chart]
                a['density_increment']=x[self.d0:self.sc].copy();a['endpoint_translation_increment']=x[self.translation:self.translation+2]
                np.savez_compressed(prefix/'new-common-density-and-returned-physical-torus-direction.npz',**a)
            print('joint physical torus and full conformal density',history[-1],flush=True)
            if it and maximum<1e-7 and actualwave<=x[self.wave]+1e-7:break
            sol=linprog(objective,A_ub=vstack(self.M,format='csr'),b_ub=np.concatenate(self.b),bounds=bounds,method='highs',
                        options=dict(time_limit=140.,primal_feasibility_tolerance=4e-8))
            if not sol.success:
                print('actual joint solve terminated',sol.message,flush=True);break
            x=sol.x
        return dict(retained=best is not None,best=best,history=history,original=e0,
            actual_geometry_rows=len(self.geo['value']),full_density_coefficients=self.nc,independent_physical_clock_blocks=self.nd*self.n,
            fixed_intrinsic_work_curvature=self.curvature_work,full_metric_matrices=len(self.A),physical_wave_rows=len(self.waveD))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    data=Data(p);result=data.solve(out)
    report(out,'simultaneously-returned-physical-torus-density-periods-and-contact-measurement.json',result)
    print('complete physical and variable conformal density direction',result['retained'],result['best'],flush=True)

if __name__=='__main__':main()
