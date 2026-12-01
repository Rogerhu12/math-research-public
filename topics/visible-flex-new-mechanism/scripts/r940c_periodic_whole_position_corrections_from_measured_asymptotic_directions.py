"""Whole-sphere, periodic C position fields fit to finite-width normal requests at truly curved material points."""
import numpy as np
from scipy.linalg import eigh
from r940c_space_time_hermite_corrections_on_the_marked_material_sphere import PeriodicHermite,tangent_frame
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import shape,velocity,width_risk
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class ValueKernel:
    clock_weight=PeriodicHermite.clock_weight
    position=PeriodicHermite.position
    def __init__(self,sphere,beta,width,clock,fixed):
        self.width=float(width);self.clock=float(clock);self.fixed_initial=bool(fixed)
        self.centres=[(x,tangent_frame(x)) for x in sphere];self.phases=np.asarray(beta)
        spatial=np.exp((sphere@sphere.T-1.)/self.width**2)
        timing=np.column_stack([self.clock_weight(self.phases,i) for i in range(len(beta))])
        K=spatial*timing;self.matrix=(K+K.T)*.5

    @measured('R940C_true_value_kernel_jet_at_all_physical_coordinates_with_no_source_derivative_columns')
    def value(self,S,beta,coef):
        if np.any(coef[:,1:]):raise ValueError('derivative source used in the value-only kernel')
        centres=np.stack([v[0] for v in self.centres]);width=self.width**-2
        clock=np.array([self.clock_weight(beta,j) for j in range(len(centres))])
        co=clock[:,None]*coef[:,0];live=np.flatnonzero(np.any(co,axis=1));out=np.zeros_like(S)
        if not len(live):return out
        co=co[live];at=centres[live].T;block=max(16,min(1024,88000//len(live)))
        for first in range(0,len(S),block):
            jet=S[first:first+block];n=len(jet);v=(jet.reshape(-1,3)@at).reshape(n,6,-1)
            k=np.exp((v[:,0]-1.)*width);local=out[first:first+n];local[:,0]=k@co
            local[:,1]=(k*width*v[:,1])@co;local[:,2]=(k*width*v[:,2])@co
            for h,(i,j) in enumerate(((1,1),(1,2),(2,2)),start=3):
                local[:,h]=(k*(width*v[:,h]+width**2*v[:,i]*v[:,j]))@co
        return out

    def fit_values(self,desired,budget):
        val,Q=eigh(self.matrix);ridge=max(1.e-8,2.e-6*val[-1])
        coeff=Q@((Q.T@desired)/(np.maximum(val,0.)+ridge)[:,None])
        norm2=float(np.sum(coeff*(self.matrix@coeff)))
        if not np.isfinite(norm2) or norm2< -1.e-8:raise ArithmeticError('indefinite true periodic positional norm')
        gain=min(1.,budget/max(np.sqrt(max(0.,norm2)),1.e-12))
        coeff*=gain;C=np.zeros((len(coeff),6,3));C[:,0]=coeff
        return C,gain*gain*max(0.,norm2),dict(ridge=ridge,nominal_RKHS_norm_budget=budget,
            scalar_kernel_eigenvalue_range=[float(val[0]),float(val[-1])],actual_radial_gain=gain,
            relative_request_residual=float(np.linalg.norm(self.matrix@coeff-gain*desired)/max(1.e-12,np.linalg.norm(gain*desired))))


def separated(sphere,ids,start,total):
    live=np.asarray(ids,int)
    if not len(live):return []
    result=[int(start if start in live else live[0])]
    distances=np.full(len(live),np.inf)
    for _ in range(1,min(total,len(live))):
        distances=np.minimum(distances,1.-sphere[live]@sphere[result[-1]])
        j=int(np.argmax(distances))
        if distances[j]<1.e-10:break
        result.append(int(live[j]))
    return result


@measured('R940C_genuine_whole_sphere_corrections_from_negative_Gauss_bands_in_the_physical_timed_shoulder')
def normal_fields(d,rec,D):
    phases=rec['phases'];chosen=np.unique(np.linspace(0,len(phases)-1,7,dtype=int))
    prepared=[]
    for pi in chosen:
        ph=phases[pi];j=int(ph['j']);b=2*np.pi*j/d.angles
        rows=[];extra=[]
        for p in ph['pairs'][:6]:
            i=site(d.names,d.material,p['source']);k=site(d.names,d.material,p['target'])
            rows.append((i,k,int(p['sign'])));extra.extend((i,k))
        ix=np.unique(np.r_[np.linspace(0,d.n-1,720,dtype=int),d.hot,extra,ph['active']]).astype(int)
        lookup={int(a):u for u,a in enumerate(ix)};mid=d.shift(ix,j)
        raw=d.base(ix,j);geo=shape(raw);K=geo[3]
        h=d.target(ix,j,False);L=np.linalg.inv(np.linalg.cholesky(h));T=L@raw[:,1:3]
        ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        rank=np.max(abs(ev-1.),axis=1)+.16*.1*D*np.max(abs(K),axis=1)
        use=np.isin(d.names[mid],['tube','upper','lower'])&(K[:,0]*K[:,1]<-1.e-5/D**2)
        centres=[]
        for a in np.argsort(-rank):
            if use[a] and all(np.linalg.norm(raw[a,0]-raw[c,0])>.16*D for c in centres):centres.append(int(a))
            if len(centres)==2:break
        if not centres:continue
        regs=[(lookup[a],lookup[c],s,d.orientation[a]) for a,c,s in rows]
        prepared.append((b,raw,geo,mid,regs,centres))
    if len(prepared)<2:return [],[dict(reason='fewer than two physical phases had a resolved hyperbolic band')]
    result=[];notes=[]
    for hand,fixed in ((1.,False),(-1.,False),(1.,True)):
        targets=[];sites=[];clocks=[];obs=[]
        for b,Y,geo,mid,reg,centres in prepared:
            if fixed and b==0.:continue
            names=d.names[mid];U=np.zeros((len(Y),3));reads=[]
            phase_gain=(.5*(1.-np.cos(b))+.23*np.sin(b)) if fixed else (.90*.5*(1.-np.cos(b))-.21)
            for j,c in enumerate(centres):
                stress,risk=width_risk(Y,geo,c,D,reg)
                width=(.24+.1*stress)*D;freq=2.-.55*stress
                V,stat=velocity(Y,geo,c,width,(.15-.045*stress)*D,hand*(-1)**j,freq,names==names[c])
                U+=(-1)**j*phase_gain*V
                reads.append(dict(material=(str(names[c]),*map(float,d.material[mid[c]])),risk=risk,normal_wave=stat))
            S=d.sphere[mid,0];v=np.linalg.norm(U,axis=1);live=np.flatnonzero(v>max(1.e-12,.035*v.max()))
            pos=separated(S,live,int(np.argmax(v)),18)
            others=separated(S,np.arange(len(S)),centres[0],13)
            ids=[]
            for i in [*centres,*pos,*others]:
                if not ids or np.max(S[ids]@S[i])<1.-1.e-10:ids.append(i)
            sites.extend(S[ids]);targets.extend(U[ids]);clocks.extend([b]*len(ids))
            obs.append(dict(phase=b,distinct_material_value_sites=len(ids),finite_width_readings=reads))
        if not sites:continue
        kernel=ValueKernel(np.asarray(sites),clocks,.32,.67,fixed)
        coeff,norm2,why=kernel.fit_values(np.asarray(targets),.58*D);alpha=1/kernel.width**2
        m1=np.sqrt(alpha);m2=np.sqrt(alpha+3*alpha**2);m3=np.sqrt(alpha+15*alpha**2+15*alpha**3)
        rr=dict(kind='fitted finite-width physical normal and tangential compensation',
            exactly_fixed_initial_body=fixed,spatial_width=kernel.width,periodic_time_width=kernel.clock,norm_squared=norm2,
            physical_samples=obs,fit=why,nominal_RKHS_norm_budget=.58*D,
            derivative_norm_model=[np.sqrt(norm2)*x for x in (1,m1,m2)],
            spatial_Hessian_variation_rate=np.sqrt(norm2)*(4.5*m3+2*m1/3),time_Hessian_variation_rate=np.sqrt(norm2)*m2/kernel.clock)
        result.append((kernel,coeff,rr));notes.append(rr)
    return result,notes


@measured('R940C_put_two_physical_wave_fields_and_a_broad_repair_into_the_same_true_periodic_sphere_basis')
def common_value_modes(rules,reference,reference_coef,budget):
    """Share exact native evaluation points and physical phases; the broad repair is fit by its actual positions."""
    free=[(kernel,co) for kernel,co,_ in rules if not kernel.fixed_initial]
    if not free:return None
    points=[];beta=[];table={};index=[]
    for ker,co in free:
        if ker.width!=free[0][0].width or ker.clock!=free[0][0].clock:
            raise ValueError('the physical modes need one common positive kernel')
        ii=[]
        for ((a,frame),b) in zip(ker.centres,ker.phases,strict=True):
            key=(*map(float,a),float(b))
            if key not in table:
                table[key]=len(points);points.append(a);beta.append(b)
            ii.append(table[key])
        index.append(ii)
    kernel=ValueKernel(np.asarray(points),beta,free[0][0].width,free[0][0].clock,False)
    modes=[];norms=[]
    for (ker,co),ids in zip(free,index,strict=True):
        c=np.zeros((len(points),6,3));np.add.at(c[:,0],np.asarray(ids),co[:,0])
        modes.append(c);norms.append(np.sqrt(max(0.,float(np.sum(c[:,0]*(kernel.matrix@c[:,0]))))))
    sites=np.zeros((len(points),6,3));sites[:,0]=points
    targets=np.zeros((len(points),3))
    for b in np.unique(beta):
        ix=np.flatnonzero(kernel.phases==b)
        targets[ix]=reference.value(sites[ix],float(b),reference_coef)[:,0]
    repair,nn,fit=kernel.fit_values(targets,budget)
    modes.append(repair);norms.append(np.sqrt(nn))
    return kernel,np.stack(modes),np.asarray(norms),fit
