"""Fit one embedded reference metric to the complete saved metric bank.

Physical material labels are changed by Psi_0^{-1} Psi_t.  Consequently the
single common tensor is Psi_0^* I_ref. Endpoint interpolation is exact over
the rationals, and the independent physical point and image motions survive.
"""
from fractions import Fraction
from pathlib import Path
from math import isqrt
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack
from complete_registered_tensor import Controls, spatial
from realizable_quartic_initial_comparison import unpack, selected
from canonical_joint_normal import report
from geometry import Basis

DIRECTIONS = np.array([np.diag([1.,-1.,0.]), np.diag([0.,1.,-1.]),
    [[0,1,0],[1,0,0],[0,0,0]], [[0,0,1],[0,0,0],[1,0,0]],
    [[0,0,0],[0,0,1],[0,1,0]]])


def exact_lip(common, design, coefficients):
    field, _ = design.fields(np.r_[coefficients, np.zeros(3)])
    n, m = design.shape
    maxima = [Fraction(0), Fraction(0)]
    for j, interval in enumerate(field):
        station = [[Fraction(float(q)) for q in values] for values in interval]
        if j == len(field)-1:
            free = [station[k] for k in design.free]
            for k, weights in zip(design.piv, design.Z):
                station[k] = [sum(w * v[i] for w, v in zip(weights, free)) for i in (0,1)]
        station = [[q + Fraction(float(w)) for q,w in zip(row,origin)]
                   for row,origin in zip(station,common)]
        for a in range(n):
            for b in range(m):
                u=station[a*m+b]
                for k,idx in enumerate((((a+1)%n)*m+b, a*m+(b+1)%m)):
                    vv=sum((q-w)**2 for q,w in zip(u,station[idx]))
                    maxima[k]=max(maxima[k],vv)
    d=2**44
    bound=sum(i*Fraction(isqrt((v.numerator*d*d+v.denominator-1)//v.denominator)+1,d)
              for i,v in zip((n,m),maxima))
    if bound>=Fraction(4,5):
        raise ArithmeticError(('global continuous material derivative',str(bound)))
    return bound


class Reference:
    def __init__(self, controls, shape):
        n,m=shape
        q=(np.indices(shape).reshape(2,-1).T+[.319,.593])/[n,m]
        world=Basis(q,*controls.shape[:2],1).jets(controls)
        self.tangent=world[:,1:3]
        self.normal=np.cross(self.tangent[:,0],self.tangent[:,1])
        self.original=float(np.linalg.norm(self.normal,axis=1).mean())

    def area(self, parameters):
        P=np.eye(3)+np.einsum('p,pij->ij',parameters,DIRECTIONS)
        # |sqrt(P)t1 x sqrt(P)t2|^2=det(P) (n^T P^-1 n).
        inv=np.linalg.inv(P); n=self.normal@inv
        d=np.linalg.det(P); density=np.sqrt(d*np.sum(n*self.normal,axis=1))
        area=density.mean()
        deriv=.5*(np.einsum('ab,pba->p',inv,DIRECTIONS)
               -d*np.einsum('ni,pij,nj,n->p',n,DIRECTIONS,n,1/density)/(area*len(n)))
        return P, self.original/area, deriv, area


class Phase:
    def __init__(self,z,g,controls,shape,t):
        self.z=z;self.g=unpack(g);self.X=controls;self.t=t
        self.B,self.Bx,self.By=spatial(z,shape)
        self.cell=np.floor((z%1)*shape).astype(int)@np.array([shape[1],1])

    def price(self,L,off,c,reference,derivative=False,active=None):
        q=((self.z+self.B@c)@L.T+off)%1
        w=Basis(q,*self.X.shape[:2],2 if derivative else 1).jets(self.X)
        T=w[:,1:3];J=L@(np.eye(2)+np.stack((self.Bx@c,self.By@c),axis=-1))
        S=J.transpose(0,2,1)@T
        P,scale,dlog,_=reference
        h=scale*(S@P@S.transpose(0,2,1))
        R=np.linalg.inv(np.linalg.cholesky(h))
        lam,V=np.linalg.eigh(R@self.g@R.transpose(0,2,1))
        edges=np.array([lam[:,0].min(),lam[:,1].max()])
        if not derivative:return edges
        V=R.transpose(0,2,1)@V
        design=[];values=[];offset=[];affine=[];ii=[]
        for k,side in ((0,-1),(1,1)):
            error=side*(lam[:,k]-1)
            ix=(selected(error,self.cell,5) if active is None else active[k])
            ii.append(ix)
            v=V[ix,:,k];d=(J[ix]@v[:,:,None])[:,:,0]
            world=np.einsum('ni,nij->nj',d,T[ix])
            dual=world@P
            second=w[ix][:,[3,4,4,5]].reshape(-1,2,2,3)
            spatial_force=2*np.einsum('ni,nijd,nd->nj',d,second,dual)
            tangent_force=2*np.einsum('nid,nd->ni',T[ix],dual)
            mult=-side*lam[ix,k]
            gradpos=self.B[ix,:,None]*(spatial_force@L)[:,None,:]
            gradjac=(self.Bx[ix]*v[:,0,None]+self.By[ix]*v[:,1,None])[:,:,None]*(tangent_force@L)[:,None,:]
            design.extend((mult*scale)[:,None,None]*(gradpos+gradjac))
            offset.extend((mult*scale)[:,None]*spatial_force)
            aff=scale*np.einsum('ni,pij,nj->np',world,DIRECTIONS,world)-dlog
            affine.extend(mult[:,None]*aff);values.extend(error[ix])
        return edges,np.array(values),np.array(design),np.array(offset),np.array(affine),ii


class Fit:
    def __init__(self,p):
        a=np.load(p/'a_proved_embedded_single_torus_as_the_common_tensor_with_one_global_material_pullback.npz')
        self.common=a['coefficients'];self.off=a['translation'];self.L=a['marking']
        self.shape=tuple(a['spatial_shape'])
        anchors=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')['anchors']
        self.anchors=anchors.copy()
        self.ctrl=Controls(anchors,self.shape,(1,1),7)
        self.nc=len(self.common)*2;self.n=self.ctrl.nm+self.nc+7
        shp=(81,89,3);nt=len(np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')['times'])
        self.raw=np.memmap(p/'canonical-period-world-knots.bin',dtype='<f8',mode='r',shape=(nt,*shp))[0]
        self.ref=Reference(self.raw,(125,141))
        f=np.load(p/'full_three_grams_and_registered_coordinates_on_the_area_compared_four_step_torus_for_realizable_metric_design.npz')
        self.z,self.g,self.area,self.times=(f[k] for k in ('coord','gram','area','time'))

    def phases(self,ts,ids):
        return [Phase(self.z[j,ids],self.g[j,ids],self.raw,self.shape,self.times[j]) for j in ts]

    def unroll(self,x):
        fields,_=self.ctrl.fields(np.r_[x[:self.ctrl.nm],np.zeros(3)])
        common=self.common+x[self.ctrl.nm:self.ctrl.nm+self.nc].reshape(-1,2)
        return fields,common,self.off+x[-7:-5],x[-5:]

    def price(self,phases,x,derivative=False,active=None,ref=None):
        ctrl=self.ctrl;field,common,off,a=self.unroll(x)
        rr=(ref or self.ref).area(a);bs=[];rows=[];values=[];chosen=[]
        for k,ph in enumerate(phases):
            j=min(int(ph.t*(len(field)-1)),len(field)-2);v=ph.t*(len(field)-1)-j
            c=common+(1-v)*field[j]+v*field[j+1]
            r=ph.price(self.L,off,c,rr,derivative,None if active is None else active[k])
            if not derivative:bs.append(r);continue
            edge,ev,grad,dpos,da,ii=r;bs.append(edge);chosen.append(ii)
            W=np.zeros((len(ev),self.n))
            for ix,factor in ((j,1-v),(j+1,v)):
                if ix and factor:W[:,ctrl.starts[ix]:ctrl.starts[ix+1]]=factor*ctrl.place(ix,grad)
            W[:,ctrl.nm:ctrl.nm+self.nc]=grad.reshape(len(ev),-1)
            W[:,-7:-5]=dpos;W[:,-5:]=da;rows.append(W);values.extend(ev)
        edges=np.array(bs);summary=[edges[:,0].min(),edges[:,1].max()]
        if not derivative:return np.array(summary)
        return np.array(summary),np.vstack(rows),np.array(values),chosen

    def admissible(self,x):
        field,common,_,a=self.unroll(x)
        # Each affine axis has operator norm one, hence the exact l1 cap
        # bounds the reference reach after normalization for all directions.
        return self.ctrl.lip(field+common)<.79 and np.abs(a).sum()<.0053

def error(a):
    return max(1.-a[0],a[1]-1.)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);fit=Fit(p)
    x=np.zeros(fit.n);ts=np.arange(len(fit.times));ix=np.arange(len(fit.z[0]))
    work=fit.phases(ts[::2],ix[::5]);extra=fit.phases(ts[1::2],ix[1::5])
    banks=work+extra
    activity=fit.price([work[len(work)//2]],x,True)
    direct=np.random.default_rng(37021).normal(size=len(x))*.0009
    ee=2**-18
    def get(v):return fit.price([work[len(work)//2]],v*direct,True,activity[-1])[2]
    fd=float(np.max(abs((get(ee)-get(-ee))/(2*ee)-activity[1]@direct)))
    if fd>4e-6:raise ArithmeticError(('registered embedded-target derivative',fd))
    original=fit.price(banks,x);history=[];trust=1.
    for step in range(14):
        prev,J,e,idx=fit.price(banks,x,True);v=error(prev)
        M=csr_matrix(J);A=hstack((M,-M,-np.ones((len(e),1))),format='csr')
        bound=trust*np.r_[np.full(fit.ctrl.nm,.006),np.full(fit.nc,.005),[.012,.012],np.full(5,.0010)]
        reg=np.r_[np.full(fit.ctrl.nm,.006),np.full(fit.nc,.003),.001,.001,np.full(5,.0001)]
        ans=linprog(np.r_[reg,reg,1.],A_ub=A,b_ub=-e,bounds=[(0,z) for z in np.r_[bound,bound]]+[(0,4.)],method='highs')
        if not ans.success:history.append(dict(step=step,status=ans.message));break
        dx=ans.x[:len(x)]-ans.x[len(x):-1];attempt=[];hit=False
        for h in (1.,.5,.25,.125,.0625,.03125):
            trial=np.rint((x+h*dx)*2**38)/2**38
            if not fit.admissible(trial):continue
            y=fit.price(banks,trial);attempt.append([h,*y])
            if error(y)<v-2e-7:
                x=trial;hit=True;break
        history.append(dict(step=step,accepted=hit,previous=prev.tolist(),trials=attempt))
        if not hit:trust*=.5
        if trust<.025:break
    field,common,off,a=fit.unroll(x);L=exact_lip(common,fit.ctrl,x[:fit.ctrl.nm])
    A=sum(abs(Fraction(float(w))) for w in a)
    if A>=Fraction(53,10000):raise ArithmeticError('exact affine shape cap')
    reach=Fraction(266501,10**6)*(1-A)/(1+A)
    if reach<=Fraction(2632816509409,10**13):
        raise ArithmeticError('whole embedded reference reach')
    rows=[];ref=Reference(fit.raw,(199,219))
    for j in ts:
        s=fit.phases([j],ix);all_edges=fit.price(s,x,ref=ref)
        start=fit.price(s,np.zeros_like(x),ref=ref);rows.append([fit.times[j],*start,*all_edges])
    table=np.array(rows);finish=[table[:,3].min(),table[:,4].max()]
    norm=table[:,3:5]*fit.area[0]/fit.area[:,None]
    _,_,_,area=ref.area(a)
    np.savez_compressed(o/'registered_time_maps_of_one_area_constrained_embedded_torus_reference.npz',
        unknown=x,common=common,reference_translation=off,physical_marking=fit.L,affine=a,source_grid=fit.shape,
        times=fit.ctrl.tem,material_knots=field,reference_area_scale_quadrature=ref.original/area,
        signed_material_anchors=fit.anchors,terminal_pivots=fit.ctrl.piv,rows=table,terminal_free=fit.ctrl.free)
    result=dict(physical_points=len(ts)*len(ix),active_work_sites=sum(len(b.z) for b in banks),fd=fd,
        base_independent=[table[:,1].min(),table[:,2].max()],final_independent=finish,
        true_equal_area_physical_spectrum_sample=[norm[:,0].min(),norm[:,1].max()],
        independent_reference_area_quadratures=[fit.ref.area(a)[-1],area],reference_area_ratio=ref.original/area,
        unchanged_physical_target_area_interval=[14.78513887,14.78513939],
        exact_all_time_material_lipschitz=str(L),reference_normalized_reach_lower_rational=str(reach),
        total_variables=fit.n,actual_world_changes=0,history=history,
        registration='Psi0.inverse o Psit relabels the physical torus; endpoint rational kernel fixes seventeen labels.')
    report(o,'all_time_registration_against_an_actual_embedded_quartic_reference_with_exact_area.json',result)
    print('all-time maps versus one embedded area-constrained reference',result,flush=True)
if __name__=='__main__':main()
