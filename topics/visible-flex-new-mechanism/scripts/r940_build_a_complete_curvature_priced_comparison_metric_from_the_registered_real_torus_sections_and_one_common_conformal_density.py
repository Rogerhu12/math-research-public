"""Fit one area-normalized continuous target from a convex combination of actual registered section metrics and one smooth conformal factor."""
from pathlib import Path
import hashlib,json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from flint import arb
from affine_conformal_rows import DEN,SH,Basis,Periods,points,mix,rational_jets,time_row
from one_embedded_registered_section_as_reference import ordered_shear
from positive_registered_final_world import layer
from selected_embedded_reference import load_world,bank
from registered_torus_changed_physical_proof import accepted
from real_quadratic_world_trial import sample_H
from embedded_affine_candidate import eigs
from constant_area_parallel_repair import report

WEIGHT=2**29
DENSITY=2**32
WAVES=np.array([(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(2,1),(1,2),(2,-1),(1,-2)])
SECTIONS=(0,1,2,16,24,72,100,128,140,144,168,192,230,260,292,-1)

def marked_jets(K,ts,j,g,q,area,affine=None):
    t=ts[j];z=q.copy();J=np.repeat(np.eye(2)[None],len(q),axis=0);U=np.zeros((len(q),2,2,2))
    for nodes,coefs in g['extra']:
        i,a=time_row(nodes,t);layer(z,J,U,np.tensordot(a,coefs[i:i+2],axes=1)/g['chart_den'],g['locks'],t)
    for c in g['chart']['layers']:
        ordered_shear(z,J,U,mix(g['chart']['nodes'],t,c)/g['chart']['denominator'])
    C=g['c'];ordered_shear(z,J,U,mix(C['time'],t,C['chart'][g['ix']])/int(C['chart_denominator']))
    z+=mix(g['f']['shift_time'],t,g['f']['registered_shift']);m=g['maps'];i,a=time_row(m['knots'],t)
    b=a@(m['centers'][i:i+2]/int(m['denominator']));P=K[j]/DEN
    Z=rational_jets(Basis(z,*SH,2).jets(P),b);Y=rational_jets(area.jets(P),b)
    if affine is not None:
        L=np.linalg.cholesky(affine);Z=Z@L;Y=Y@L
    factor=np.sqrt(g['astar']/np.mean(np.linalg.norm(np.cross(Y[:,1],Y[:,2]),axis=1)))
    Z*=factor
    T=J@Z[:,1:3]
    A=np.einsum('pia,pabk,pjb->pijk',J,Z[:,[3,4,4,5]].reshape(-1,2,2,3),J)+np.einsum('pija,pak->pijk',U,Z[:,1:3])
    return np.concatenate((T,A[:,0,0,None],A[:,0,1,None],A[:,1,1,None]),axis=1)

def density_basis(q):
    wave=2*np.pi*WAVES
    phase=q@wave.T
    c=np.cos(phase);s=np.sin(phase)
    freq=np.r_[wave,wave]
    B=np.concatenate((c,s),axis=1);D=np.concatenate((-s,c),axis=1)[:,:,None]*freq[None]
    DD=-B[:,:,None,None]*freq[None,:,:,None]*freq[None,:,None,:]
    return B,D,DD

def norm_area(G):return np.sqrt(np.linalg.det(G))

class SectionMetric:
    def __init__(self,W,q):
        self.W=W;self.q=q;self.B,self.dB,self.ddB=density_basis(q)
    def value(self,w,c,scale):
        V=np.tensordot(w,self.W,axes=1);G=V[:,:2,:2];U=np.linalg.inv(G)
        C=V[:,:2,2:];gamma=U@C;N=V[:,2:,2:]-C.swapaxes(1,2)@gamma
        K0=(N[:,0,2]-N[:,1,1])/np.linalg.det(G)
        ds=np.einsum('pja,j->pa',self.dB,c)
        dds=np.einsum('pjab,j->pab',self.ddB,c)
        gb=np.einsum('pak,pa->pk',gamma,ds)
        cov=dds-gb[:,[0,1,1,2]].reshape(-1,2,2)
        scalar=scale*np.exp(2*(self.B@c))
        K=(K0-np.sum(U*cov,axis=(1,2)))/scalar
        return scalar[:,None,None]*G,K,(G,U,C,gamma,N,K0,ds,cov,scalar)
    def area(self,w,c,A):
        G=np.tensordot(w,self.W[:,:,:2,:2],axes=1);U=np.linalg.inv(G)
        rho=norm_area(G)*np.exp(2*(self.B@c));scale=A/rho.mean();mu=rho/rho.sum()
        gradw=-.5*np.einsum('p,pij,mpij->m',mu,U,self.W[:,:,:2,:2])
        gradc=-2*np.einsum('p,pj->j',mu,self.B)
        return scale,np.r_[gradw,gradc]
    def jac(self,w,c,scale,dls,ids,full=False):
        metric,K,terms=self.value(w,c,scale)
        G,U,C,gamma,N,K0,ds,cov,scalar=(x[ids] for x in terms);K=K[ids]
        W=self.W[:,ids];m=len(w);B=self.B[ids]
        logs=np.broadcast_to(dls[:,None],(len(dls),len(ids))).copy()
        logs[m:]+=2*B.T
        dg=logs[:,:,None,None]*metric[ids]
        dg[:m]+=scalar[None,:,None,None]*W[:,:,:2,:2]
        if not full:return dg
        dG=W[:,:,:2,:2];dC=W[:,:,:2,2:];dgamma=U@(dC-dG@gamma)
        dN=W[:,:,2:,2:]-dC.swapaxes(-1,-2)@gamma-gamma.swapaxes(-1,-2)@dC+gamma.swapaxes(-1,-2)@dG@gamma
        dK0=(dN[:,:,0,2]-dN[:,:,1,1])/np.linalg.det(G)[None]-K0[None]*np.sum(U*dG,axis=(-1,-2))
        dcov=-np.einsum('mpak,pa->mpk',dgamma,ds)[:,:,[0,1,1,2]].reshape(m,len(ids),2,2)
        dlap=np.sum(U*dcov-(U@dG@U)*cov,axis=(-1,-2))
        dw=(dK0-dlap)/scalar[None]-K[None]*logs[:m]
        bcov=self.ddB[ids]-np.einsum('pak,pja->pjk',gamma,self.dB[ids])[:,:,[0,1,1,2]].reshape(len(ids),-1,2,2)
        dc=-np.einsum('pab,pjab->jp',U,bcov)/scalar[None]-K[None]*logs[m:]
        return dg,np.vstack((dw,dc))

def section_table(seed,K,ts,g,gs,M,area,q):
    jets=[marked_jets(seed,ts,144,gs,q,area,M)]
    jets.extend(marked_jets(K,ts,j,g,q,area) for j in SECTIONS)
    J=np.stack(jets);return SectionMetric(J@J.swapaxes(-1,-2),q),J[0]

def period_table(G,shape):
    L=np.linalg.cholesky(G);T=np.concatenate((L,np.zeros((len(G),2,1))),axis=-1)
    return Periods(T.reshape(*shape,2,3))

def scores(G,time,metric,base,shape,radius):
    H,K,_=metric
    lo,hi=eigs(G,H);val=np.maximum(1-lo,hi-1)
    ph=period_table(H[:np.prod(shape)],shape);U=np.linalg.inv(np.linalg.cholesky(ph.H))
    dist=np.max(np.abs(np.log(np.linalg.eigvalsh(U@base@U.T))))
    return np.array([val.max(),dist,np.max(abs(K))*radius**2]),ph,(lo,hi)

def period_jac(period,dg):
    U=period.inverse.reshape(-1,2,2);D=period.D.reshape(-1,2,2);rho=period.density.ravel()
    tr=np.sum(U*dg,axis=(-1,-2));der=.5*tr[:,:,None,None]*U-U@dg@U
    return np.mean(rho[None,:,None,None]*(D.swapaxes(-1,-2)@der@D),axis=1)

def proposal(M,A,w,c,Gram,allH,shape,astar,radius,trust):
    scale,dls=A.area(w,c,astar);state=M.value(w,c,scale)
    scores0,ph,(lo,hi)=scores(Gram,None,state,allH,shape,radius);H,K,terms=state
    n=len(w)+len(c);rows=[];rhs=[];nq=int(np.prod(shape))
    for side,r in [(-1,lo),(1,hi)]:
        score=side*(r-1);tm=score.argmax(axis=0);pv=score[tm,np.arange(len(tm))]
        ix=np.argsort(-pv)[:200];dg=M.jac(w,c,scale,dls,ix)
        for a,k in enumerate(ix):
            vals,vec=eigh(Gram[tm[k],k],H[k]);idx=0 if side<0 else 1
            v=vec[:,idx];d=-side*vals[idx]*np.einsum('i,pij,j->p',v,dg[:,a],v)
            rows.append(np.r_[d,-1,0]);rhs.append(-pv[k])
    dH=period_jac(ph,M.jac(w,c,scale,dls,np.arange(nq)))
    for ref in allH:
        val,v=eigh(ref,ph.H)
        for k in (0,1):
            sg=-1 if val[k]<1 else 1;grad=-sg*np.einsum('i,pij,j->p',v[:,k],dH,v[:,k])
            rows.append(np.r_[grad,0,-1]);rhs.append(-sg*np.log(val[k]))
    ix=np.argsort(-abs(K))[:155];_,dk=M.jac(w,c,scale,dls,ix,True)
    for i,j in enumerate(ix):
        for sg in (-1,1):
            rows.append(np.r_[sg*radius**2*dk[:,i],0,0]);rhs.append(max(.82,scores0[2]-.001)-sg*radius**2*K[j])
    lim=[(max(-a,-trust),min(1-a,trust)) for a in w]
    lim+= [(max(-.045-a,-.012*trust/.16),min(.045-a,.012*trust/.16)) for a in c]
    sol=linprog(np.r_[np.zeros(n),1.,.34],A_ub=np.asarray(rows),b_ub=rhs,
                A_eq=np.r_[np.ones(len(w)),np.zeros(len(c)+2)][None],b_eq=[0.],bounds=lim+[(0,None),(0,None)],method='highs')
    return sol,scores0

def quantized(w,c,d,gain):
    ww=np.maximum(0,np.rint((w+gain*d[:len(w)])*WEIGHT).astype(np.int64))
    ww[np.argmax(ww)]+=WEIGHT-int(ww.sum())
    if ww.min()<0 or int(ww.sum())!=WEIGHT:raise ArithmeticError('invalid convex combination')
    cc=np.rint((c+gain*d[len(w):])*DENSITY).astype(np.int64)
    return ww/WEIGHT,cc/DENSITY

def input_world():
    p=Path('previous');seed,ts,gs,older_times=load_world()
    g=dict(gs);g['extra']=list(gs['extra'])
    successors=('actual_successive_registered_world_steps_from_the_429_control_integrable_torus_parent.json',
                'independent_physical_torus_step_with_one_frozen_affine_surface_metric_and_both_of_its_marked_harmonic_coordinates.json')
    if any((p/n).exists() for n in successors):
        from actual_integrable_successor_validator import load_actual
        (K,ts,maps,proof),identity,parent=load_actual()
        if (p/successors[1]).exists():
            data=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')
            g['extra']=[(ts,data['material_ticks']),*g['extra']]
    else:
        K,ts,maps,proof,tag=accepted()
        parent=json.loads((p/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
        if tag!='integrable_periodic_spatial_controls' or any(hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=h for j,h in parent['physical_hashes'].items()):
            raise ArithmeticError('changed 429 input')
        identity=dict(target='429 periodic moving world',material='previous anchored positive layers')
    ref=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    if int(ref['section'])!=144 or float(ref['time'])!=ts[144]:raise ArithmeticError('physical static reference')
    M=ref['physical_tensor']/int(ref['denominator'])
    return seed,K,ts,g,gs,M,proof,identity,older_times

def check(M,A,astar,reference):
    m=len(M.W);w=np.zeros(m);w[0]=1;c=np.zeros(M.B.shape[1])
    k,dl=A.area(w,c,astar);G,K,_=M.value(w,c,k)
    J=reference;N=np.cross(J[:,0],J[:,1]);rho=np.linalg.norm(N,axis=-1)
    B=np.sum(J[:,2:]*(N/rho[:,None])[:,None,:],axis=2)
    physical=(B[:,0]*B[:,2]-B[:,1]**2)/(rho**2*k)
    if max(abs(K-physical))>2e-6:raise ArithmeticError(('single embedded section curvature check',max(abs(K-physical))))
    w.fill(1/m);rng=np.random.default_rng(94281);c=1e-3*rng.normal(size=len(c))
    wd=rng.normal(size=m);wd-=wd.mean();wd/=abs(wd).max()
    cd=.02*rng.normal(size=len(c));delta=np.r_[wd,cd];ix=np.arange(0,len(M.q),max(1,len(M.q)//47))
    k,dl=A.area(w,c,astar);jg,jk=M.jac(w,c,k,dl,ix,True)
    shape=(29,35);nq=int(np.prod(shape))
    ph=period_table(M.value(w,c,k)[0][:nq],shape)
    jh=period_jac(ph,M.jac(w,c,k,dl,np.arange(nq)))
    states=[];hstep=2e-5
    for sign in (-1,1):
        ww=w+sign*hstep*wd;cc=c+sign*hstep*cd;sc,_=A.area(ww,cc,astar)
        F,KK,_=M.value(ww,cc,sc);states.append((F[ix],KK[ix],period_table(F[:nq],shape).H))
    errs=[]
    for j,D in enumerate((jg,jk,jh)):
        left=(states[1][j]-states[0][j])/(2*hstep);right=np.tensordot(delta,D,axes=1)
        errs.append(float(np.max(abs(left-right))/max(1.,np.max(abs(left)),np.max(abs(right)))))
    if max(errs)>2e-5:raise ArithmeticError(('full metric, intrinsic curvature, marked harmonic differential',errs))
    return dict(one_embedded_gauss_max=float(max(abs(K-physical))),centered_full_directions=errs)

def main():
    seed,K,ts,g,gs,M,proof,identity,oldtimes=input_world()
    area=Basis(points((105,115),.487),*SH,1)
    radius=float(arb(proof['initial_physical_diameter']).upper())/10
    wg=(29,35);nh=np.prod(wg);q=np.vstack((points(wg),points((39,45),.327),g['q'][::3]))
    wc,ref=section_table(seed,K,ts,g,gs,M,area,q)
    A,_=section_table(seed,K,ts,g,gs,M,area,points((81,89),.417))
    train=np.unique(np.r_[ts[::4],ts[list(SECTIONS)],(np.arange(61)+.623)/61])
    G=bank(K,ts,g,q,area,train)
    ht=np.unique(np.r_[ts[::8],ts[list(SECTIONS)],0.,1.])
    htable=sample_H(K,ts,ht,Basis(points(wg),*SH,1),wg)
    audit=check(wc,A,g['astar'],ref);print('actual registered product section and full intrinsic shape differential',audit,flush=True)
    w=np.zeros(len(wc.W));w[0]=1.;c=np.zeros(wc.B.shape[1]);chosen=[(w.copy(),c.copy())];hist=[]
    for it in range(10):
        sol,prev=proposal(wc,A,w,c,G,htable,wg,g['astar'],radius,max(.035,.21*(.85**it)))
        step=dict(previous=prev.tolist(),status=sol.message,trials=[])
        if not sol.success:hist.append(step);break
        best=None
        for gain in (1.,.5,.25,.125,.0625):
            nw,nc=quantized(w,c,sol.x[:-2],gain);scale,_=A.area(nw,nc,g['astar'])
            score,_,_=scores(G,train,wc.value(nw,nc,scale),htable,wg,radius)
            step['trials'].append([gain,*score.tolist()])
            if score[0]<prev[0]-1e-6 and score[1]<prev[1]+1e-6 and score[2]<max(.82,prev[2]-.0001):
                val=score[0]+.34*score[1]
                if best is None or val<best[0]:best=(val,gain,nw,nc)
        if best is None:hist.append(step);break
        _,gain,w,c=best;step['accepted']=gain;hist.append(step);chosen.append((w.copy(),c.copy()))
        print('fixed product target finite training step',it,step,flush=True)
    shape=(45,49);q2=np.vstack((points(shape),points((53,61),.751),g['q']))
    wide,_=section_table(seed,K,ts,g,gs,M,area,q2)
    aw,_=section_table(seed,K,ts,g,gs,M,area,points((111,125),.741))
    held=np.unique(np.r_[ts,oldtimes,(np.arange(107)+.145)/107])
    gbank=bank(K,ts,g,q2,area,held)
    ht2=np.unique(np.r_[ts[::4],ht,(np.arange(53)+.117)/53])
    h2=sample_H(K,ts,ht2,Basis(points(shape),*SH,1),shape)
    prices=[];metrics=[]
    for w,c in chosen:
        sc,_=aw.area(w,c,g['astar']);state=wide.value(w,c,sc)
        score,ph,_=scores(gbank,held,state,h2,shape,radius)
        prices.append(score.tolist());metrics.append(ph.H.tolist())
    qualified=[j for j,v in enumerate(prices) if j and v[0]<prices[0][0]-1e-6 and v[1]<prices[0][1] and v[2]<max(.82,prices[0][2]-.0001)]
    j=min(qualified,key=lambda i:prices[i][0]+.34*prices[i][1]) if qualified else 0
    w,c=chosen[j];o=Path('world');o.mkdir(exist_ok=True)
    np.savez_compressed(o/'one_fixed_product_section_comparison_tensor_with_an_area_normalized_conformal_density.npz',
        sections=np.asarray(SECTIONS),wave_vectors=WAVES,weight_denominator=WEIGHT,density_denominator=DENSITY,
        weights=np.rint(w*WEIGHT).astype(np.int64),density=np.rint(c*DENSITY).astype(np.int64),
        weight_history=np.rint(np.asarray([z[0] for z in chosen])*WEIGHT).astype(np.int64),
        density_history=np.rint(np.asarray([z[1] for z in chosen])*DENSITY).astype(np.int64),
        finite_prices=prices,target_periods=metrics,held_times=held,checked_material=q2,physical_controls_SHA256=np.asarray(hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()))
    summary=dict(moving_identity=identity,physical_diameter_upper=10*radius,curvature_normalizer=radius**2,area='same as the physical initial area by one complete integral',
        first_reference='static section 144 of the earlier one-eighth world after its declared affine change',registered_sections=SECTIONS,
        initial_training_audit=audit,training=hist,independent_prices=prices,independent_target_H=metrics,selected=j,
        held_material=len(q2),held_times=len(held),held_harmonic_times=len(ht2),area_grid=[111,125],max_current_world_class_error_unaffected=True)
    report(o,'an_area_normalized_static_product_section_metric_on_the_actual_complete_registered_torus_family.json',summary)
    print('independent complete three-Gram, marked class and normalized intrinsic curvature',j,prices,metrics[j],len(q2),len(held),identity,flush=True)
if __name__=='__main__':main()
