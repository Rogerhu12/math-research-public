"""Exchange real Cartesian shape directions against the complete tensor, nonlocal chords, signed motion, and intrinsic mode obstructions."""
import json
from pathlib import Path
import numpy as np
from scipy.ndimage import spline_filter
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import geometry as E
from canonical_family import CanonicalWorld
from canonical_normal_response import NormalResponse
from canonical_geometry_rays import GeometryConstraints
from canonical_path_rate import integrated_velocities
from covector_world import material
from complete_primal import price_all
from shared_covector import signed
from return_jets import PeriodAreaReturn,Retract,invariants,variation
from mode_quotient import FREQUENCIES
from scaled_waves import scale_at,unit_hodge
from strip_minimax import price as character_price
from projected_world_cones import potential_pairs

SH=(41,47)
INTEGRATION=(67,73)
B=np.array([.068,-.047,.031])
K=np.array([(i,j) for i in range(5) for j in range(-4,5) if i>0 or j>0],int)


def as_coeff(v):
    return np.stack([spline_filter(v[...,i],order=5,mode='grid-wrap') for i in range(3)],axis=2)


def moment(o):
    x=o.U.reshape(-1,2);w=o.density.ravel();w=w/w.sum()
    return w@np.exp(2j*np.pi*x@K.T)


def at_coeff(t,ts,coeff):
    j=min(len(ts)-2,max(0,int(np.searchsorted(ts,t,side='right')-1)))
    a=(t-ts[j])/(ts[j+1]-ts[j]);a=a*a*(3-2*a)
    return (1-a)*coeff[j]+a*coeff[j+1]


class Station:
    def __init__(self,world,t,shape=INTEGRATION):
        self.t=float(t);self.world=world;self.shape=shape
        self.Z=material(shape,0.);self.W=world.jets(self.t,self.Z)
        self.op=PeriodAreaReturn(self.W,np.zeros_like(self.W),B,1.,shape)
        _,self.harmonic=invariants(self.W,shape)
        self.min_response=self.op.smin

    def column(self,points,F,spline):
        raw=E.Basis(self.Z,*SH,2).jets(spline)
        c=-self.op.R@variation(self.harmonic,raw,self.shape)
        _,U=Retract(F,B,1.).apply(np.zeros(6),c[:,None])
        return E.Basis(points,*SH,2).jets(spline)+U[0]

    def correction(self,spline,step):
        raw=E.Basis(self.Z,*SH,2).jets(spline)
        return self.op.return_to_target(self.W+step*raw,B,1.)

    def evaluate(self,F,delta,step,c):
        return Retract(F+step*delta,B,1.).apply(c)


def basis(world,t,small,W,mid):
    rho=np.sqrt(np.linalg.det(W[:,1:3]@W[:,1:3].swapaxes(1,2))).reshape(*SH)
    _,o=invariants(W,SH)
    response=NormalResponse(W.reshape(*SH,6,3),np.linalg.inv(o.H),o.D)
    err=np.log(rho)-mid
    ell=err/max(abs(err).max(),1e-6)
    x,y=small.T
    loads=[err,ell**3,ell*np.abs(ell)**5]
    for a,b in FREQUENCIES:
        phi=np.exp(2j*np.pi*(a*x+b*y)).reshape(SH)
        loads.extend([rho*phi.real/rho.mean(),rho*phi.imag/rho.mean()])
    weight=(response.ky**2).sum(-1)
    geometry=GeometryConstraints(W,world.cap*world.lam/10,limit=32)
    centers=[]
    for ix in geometry.ix[np.argsort(-abs(geometry.curvature))]:
        if all(np.linalg.norm((small[ix]-z+.5)%1-.5)>.15 for z in centers):
            centers.append(small[ix])
            if len(centers)==2:break
    if len(geometry.signed_chord):
        lengths=np.linalg.norm(W[geometry.j,0]-W[geometry.i,0],axis=1)
        eligible=np.flatnonzero(lengths>world.cap*world.lam/10)
        j=eligible[np.argmax(abs(geometry.signed_chord[eligible]))] if len(eligible) else np.argmax(abs(geometry.signed_chord))
        centers.extend([small[geometry.i[j]],small[geometry.j[j]]])
    while len(centers)<4:centers.append(small[(137*(len(centers)+1))%len(small)])
    seeds=[]
    for j,p in enumerate(loads):
        k=(3.6 if j%3==0 else 5.5)
        v=response.adjoint(p)
        h=np.fft.ifft2(np.fft.fft2(v)/(1+weight/k**2)**2).real
        seeds.append(h)
    for j,center in enumerate(centers[:4]):
        delta=(small-center+.5)%1-.5;width=.10 if j<2 else .14
        seeds.append(np.exp(-np.sum(np.sin(np.pi*delta)**2,axis=1)/(np.pi*width)**2).reshape(SH))
    spl=[]
    for h in seeds:
        h=response.project(h);dr,Y,dY,dG=response.apply(h,True)
        size=np.linalg.norm(Y,axis=-1).max()
        if size<1e-9:Y*=0
        else:Y/=size
        spl.append(as_coeff(Y))
    return np.asarray(spl),response.check(77203+int(100*t))


def report(out,name,data):
    def serial(v):
        if isinstance(v,np.ndarray):return v.tolist()
        if isinstance(v,np.generic):return v.item()
        raise TypeError(type(v).__name__)
    (out/name).write_text(json.dumps(data,default=serial))


def main(start_material="accepted_archived"):
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    pick=json.loads(Path('canonical_world_selection.json').read_text())
    world=CanonicalWorld(previous,pick['source']);cap=world.lam*world.cap
    ts=np.linspace(0,1,15);small=material(SH,0.)
    bank=np.load(previous/'canonical-normal-density-physical-shape-directions.npz')
    if str(bank['source'])!=pick['source'] or not np.array_equal(ts,bank['time']):
        raise ValueError('saved physical directions have a different source or time variable')
    raw=bank['base_six'];shape=bank['cartesian']
    augmented=(previous/'augmented-physical-contact-harmonic-and-signed-differentials.npz').exists()
    if augmented:
        ext=np.load(previous/'complete-simultaneous-density-normal-world-steps.npz')
        if str(ext['source'])!=world.source or not np.array_equal(ts,ext['time']):raise ArithmeticError('full-field direction identity')
        shape=np.concatenate([shape,np.moveaxis(ext['coeff'],0,1)/.035],axis=1)
    import simultaneous_material as mat
    nt,nphys=shape.shape[:2];nmat=mat.VARIABLES if augmented else 0
    nw=nphys+nmat
    diagnostics=json.loads((previous/'complete-canonical-normal-response-and-velocity-comparison.json').read_text())['phase_controls']
    for i in (0,len(ts)//2,len(ts)-1):
        z=np.arange(0,len(small),max(1,len(small)//14))
        if abs(world.jets(ts[i],small[z])-raw[i,z]).max()>2e-9:
            raise ArithmeticError('saved normal fields disagree with their physical parent')
    from canonical_input_chart import positive_chart
    chart=positive_chart(previous,world,start_material)
    chart_derivative_audit=[]
    if augmented:
        for t in (0.,.5,1.):
            q,J=chart(t,(small[::101]+np.array([.017,.026]))%1.)
            chart_derivative_audit.append(mat.check(lambda v:world.jets(t,v),q,J))
    charted=[]
    for t in ts:
        q,J=chart(t,small);Wq=world.jets(t,q);T=J.swapaxes(1,2)@Wq[:,1:3]
        charted.append((q,J,Wq,T))
    GG=np.array([v[-1]@v[-1].swapaxes(1,2) for v in charted])
    base,H=price_all(GG,18);Q=np.linalg.inv(np.linalg.cholesky(H));e0=base['whole_table_primal_epsilon']
    A=Q@GG@Q.swapaxes(1,2);ev,vec=np.linalg.eigh(A)
    sev=np.maximum(1-ev[...,0],ev[...,1]-1);select=np.flatnonzero(sev.max(0)>e0-.10)
    if len(select)<80:select=np.argsort(-sev.max(0))[:80]
    initial_sites=select.copy()
    if augmented:select=np.arange(len(small))
    derivative_blocks=[]
    nz=len(select);phase_columns=nt*nw+3*nz+np.arange(2);nr=nt*nw+3*nz+3;last=nr-1
    rowid=[];colid=[];entries=[];rhs=[];kinds=[];geometric_value=[]
    def row(indices,values,bound,kind='metric',value=0.):
        values=np.asarray(values).ravel();indices=np.asarray(indices,int).ravel()
        if len(values)!=len(indices):raise ValueError('row dimension')
        rowid.extend([len(rhs)]*len(values));colid.extend(indices);entries.extend(values);rhs.append(float(bound))
        kinds.append(kind);geometric_value.append(value)
    physical=np.load(previous/('augmented-physical-contact-harmonic-and-signed-differentials.npz' if augmented else
                               'actual-canonical-physical-contact-harmonic-and-signed-differentials.npz'))
    if str(physical['source'])!=world.source or not np.array_equal(ts,physical['time']):
        raise ValueError('physical constraints and saved world/time do not agree')
    all0=physical['sampled_geometry'][:,:2].tolist();initial_diameter=float(physical['sampled_geometry'][0,2])
    maxgeo=max(np.max(all0),initial_diameter);macro=physical['marks'];endpoint=physical['moments']
    jmoment=physical['moment_jacobian']
    if nmat:jmoment=np.pad(jmoment,((0,0),(0,nmat),(0,0)))
    jmacro=physical['motion_jacobian'];spl_offsets=physical['row_offsets']
    for i,t in enumerate(ts):
        iw=np.arange(i*nw,(i+1)*nw);q,J,Wq,physical_tangent=charted[i]
        pull=E.Basis(q,*SH,2);_,affine=Retract(Wq,B,1.).apply(np.zeros(6),physical['affine_response'][i].T)
        dg=[]
        for c,extra in zip(shape[i],affine):
            v=pull.jets(c)+extra;vT=J.swapaxes(1,2)@v[:,1:3];dd=physical_tangent@vT.swapaxes(1,2)
            dg.append(Q@(dd+dd.swapaxes(1,2))@Q.swapaxes(1,2))
        dg=np.array(dg)
        if nmat:dg=np.concatenate([dg,mat.normalized_gram_columns(Wq,q,J,Q)])
        if augmented:derivative_blocks.append(dg)
        section=slice(spl_offsets[i],spl_offsets[i+1]);dgeo=physical['contact_jacobian'][section]
        for j,ip in enumerate(select):
            if augmented and sev[i,ip]<e0-.14:continue
            for col,sign in ((0,-1),(1,1)):
                deficit=sign*(ev[i,ip,col]-1)
                if deficit<e0-.14:continue
                n=vec[i,ip,:,col];v=np.einsum('a,jab,b->j',n,dg[:,ip],n)
                vH=(sign+e0)*np.array([n[0]**2,2*n[0]*n[1],n[1]**2])
                row(np.r_[iw,nt*nw+3*j+np.arange(3),last],np.r_[sign*v,-vH,-1.],e0-deficit)
        for u,J in zip(physical['contact_values'][section],dgeo):
            if u>.945:row(iw[:nphys],J,max(.9992-u,0.),'geometry',u)
        print('actual local Cartesian density directions and both signed contact derivatives',i,len(dgeo),all0[-1],flush=True)
    if augmented:
        guards=np.load(previous/'additional-nonlinear-gate-exchange-for-both-true-normal-directions.npz')
        if str(guards['source'])!=world.source:raise ArithmeticError('wrong transported physical constraints')
        for g,indices in enumerate(guards['columns']):
            indices=(indices//nphys)*nw+indices%nphys
            j0,j1=guards['offset'][g:g+2]
            for u,x in zip(guards['values'][j0:j1],guards['rows'][j0:j1]):
                row(indices,x,max(.99915-u,0.),'geometry',u)
        print('independent failed-space and failed-time physical constraints retained',len(guards['values']),flush=True)
    from additional_signed_witnesses import improve
    cloud=np.vstack([world.labels,material((91,97),.713)])
    mapped=[chart(t,cloud)[0] for t in (0.,1.)]
    endpoints=[world.jets(t,z)[:,0] for t,z in zip((0.,1.),mapped)]
    measures,witness_prices=improve(endpoints[0],endpoints[1],world.rec,cap)
    ids=np.unique(np.concatenate([v['labels'] for v in measures]));extra_labels=cloud[ids]
    for rec in measures:rec['labels']=np.searchsorted(ids,rec['labels'])
    macro=[];jmacro=[]
    for ei,(t,i) in enumerate(((0.,0),(1.,nt-1))):
        q=mapped[ei][ids];F=world.jets(t,q);phi=E.Basis(q,*SH,2)
        _,aff=Retract(F,B,1.).apply(np.zeros(6),physical['affine_response'][i].T)
        endpoint_columns=np.array([(phi.jets(c)+aa)[:,0] for c,aa in zip(shape[i],aff)])
        if nmat:endpoint_columns=np.concatenate([endpoint_columns,mat.position_columns(F,q)])
        macro.append(F[:,0]);jmacro.append(endpoint_columns)
    report(out,'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json',
           dict(seed_and_improved=witness_prices,material_sites=extra_labels,measures=measures))
    print('independent optimized signed witnesses on the actual full material chart',witness_prices,flush=True)
    vi=np.r_[np.arange(nw),np.arange((nt-1)*nw,nt*nw)]
    for rec in measures:
        ids=np.asarray(rec['labels']);w=np.asarray(rec['weights']);w=w/w.sum()
        p,q=macro[0][ids],macro[1][ids];p=p-w@p;q=q-w@q
        l,_,r=np.linalg.svd((p.T*w)@q);rot=(l*np.array([1.,1.,rec['sign']*np.linalg.det(l@r)]))@r
        y=q-p@rot;norm=np.sqrt(w@(y*y).sum(1));f=w[:,None]*y/(norm*cap)
        x0=np.einsum('pi,hpi->h',-f@rot.T,jmacro[0][:,ids])
        x1=np.einsum('pi,hpi->h',f,jmacro[1][:,ids])
        row(vi,-np.r_[x0,x1],norm/cap-.30002,'motion')
    old3=np.array([np.flatnonzero((K==k).all(1)|(K==-np.asarray(k)).all(1))[0] for k in FREQUENCIES])
    amps=np.abs(endpoint[1])-np.abs(endpoint[0])
    for j in old3:
        d0=np.real(jmoment[0][:,j]*np.conj(endpoint[0][j]))/max(abs(endpoint[0][j]),1e-12)
        d1=np.real(jmoment[1][:,j]*np.conj(endpoint[1][j]))/max(abs(endpoint[1][j]),1e-12)
        row(vi,np.sign(amps[j])*np.r_[-d0,d1],1e-8,'amplitude')

    # Track one common translation for all forty complex endpoint characters.
    # The affine repair keeps both marked periods at their original endpoint values.
    H0=unit_hodge(Station(world,0.).harmonic.H);H1=unit_hodge(Station(world,1.).harmonic.H)
    scale=scale_at(K,H0,H1,0.)
    wave=character_price(K,endpoint[1],endpoint[0],scale)
    unit=np.exp(2j*np.pi*(K@wave['translation']))
    residual=(unit*endpoint[1]-endpoint[0])/scale
    budget=wave['upper']
    axes=(1.,-1.,1j,-1j)
    for j,(z,weight,k) in enumerate(zip(residual,scale,K)):
        dz=np.r_[-jmoment[0][:,j],unit[j]*jmoment[1][:,j],
                 2j*np.pi*unit[j]*endpoint[1,j]*k]/weight
        directions=axes if abs(z)<1e-12 else (*axes,z/abs(z))
        for direction in directions:
            row(np.r_[vi,phase_columns],(np.conj(direction)*dz).real/budget,
                1.00000002-(np.conj(direction)*z).real/budget,'joint endpoint character')
    nrconstraints=len(rhs)
    M=coo_matrix((entries,(rowid,colid)),shape=(nrconstraints,nr)).tocsr()
    sign=np.zeros(nr);sign[-1]=1.
    bounds=[(-.009,.009)]*(nt*nw)+[(-.030,.030)]*(3*nz)+[(-.025,.025)]*2+[(-.06,.03)]
    # Freeze inactive local target increments. New spectral witnesses release
    # the same point's three coefficients, shared by all physical times.
    if nmat:
        for it in range(nt):
            for im in range(nmat):
                bounds[it*nw+nphys+im]=(-.008,.008)
    if augmented:
        opened=np.zeros(len(small),bool);opened[initial_sites]=True
        opened|=np.max(sev,axis=0)>e0-.14
        for ip in np.flatnonzero(~opened):
            for k in range(3):bounds[nt*nw+3*ip+k]=(0.,0.)
    sol=linprog(sign,A_ub=M,b_ub=rhs,bounds=bounds,method='highs')
    exchange_log=[]
    if augmented and sol.success and maxgeo<=1:
        derivatives=np.asarray(derivative_blocks)
        for exchange in range(6):
            X=sol.x;coeff=X[:nt*nw].reshape(nt,nw)
            increment=np.einsum('td,tdpij->tpij',coeff,derivatives)
            local=X[nt*nw:nt*nw+3*nz].reshape(nz,3)
            delta=np.empty((nz,2,2))
            delta[:,0,0]=local[:,0];delta[:,1,1]=local[:,2]
            delta[:,0,1]=delta[:,1,0]=local[:,1]
            candidates=[]
            for orientation in (-1.,1.):
                residual=(orientation*(A+increment-np.eye(2))
                          -(orientation+e0)*delta[None]
                          -(e0+X[last])*np.eye(2))
                eigenvalues,eigenvectors=np.linalg.eigh(residual)
                worst=eigenvalues[...,1]
                # One strongest direction for each material site and sign
                # keeps the tail of the spectrum from exhausting the exchange.
                time_id=np.argmax(worst,axis=0)
                for ip in np.flatnonzero(worst[time_id,np.arange(nz)]>2e-7):
                    it=int(time_id[ip])
                    candidates.append((float(worst[it,ip]),it,int(ip),orientation,
                                       eigenvectors[it,ip,:,1].copy()))
            candidates.sort(key=lambda item:-item[0])
            exchange_log.append(dict(round=exchange,linear_delta=float(X[last]),
                                     largest_residual=candidates[0][0] if candidates else 0.,
                                     violating_site_signs=len(candidates),active_sites=int(opened.sum())))
            if not candidates or exchange==5:break
            for violation,it,ip,orientation,n in candidates[:320]:
                if not opened[ip]:
                    opened[ip]=True
                    for h in range(3):bounds[nt*nw+3*ip+h]=(-.030,.030)
                iw=np.arange(it*nw,(it+1)*nw)
                v=np.einsum('a,jab,b->j',n,derivatives[it,:,ip],n)
                target_row=(orientation+e0)*np.array([n[0]**2,2*n[0]*n[1],n[1]**2])
                level=orientation*(n@A[it,ip]@n-1.)
                row(np.r_[iw,nt*nw+3*ip+np.arange(3),last],
                    np.r_[orientation*v,-target_row,-1.],e0-level)
            nrconstraints=len(rhs)
            M=coo_matrix((entries,(rowid,colid)),shape=(nrconstraints,nr)).tocsr()
            sol=linprog(sign,A_ub=M,b_ub=rhs,bounds=bounds,method='highs')
            if not sol.success:break
    mode='complete metric'
    if maxgeo>1 or not sol.success:
        from scipy.sparse import hstack,vstack,csr_matrix
        gmask=np.array(kinds)=='geometry';mmask=np.array(kinds)=='motion'
        A1=hstack([M[gmask,:nt*nw],-np.ones((gmask.sum(),1))],format='csr')
        A2=hstack([M[mmask,:nt*nw],csr_matrix((mmask.sum(),1))],format='csr')
        limit=[(-.014,.014)]*(nt*nw)+[(0.,maxgeo+.005)]
        if nmat:
            for it in range(nt):
                for im in range(nmat):limit[it*nw+nphys+im]=(0.,0.)
        if maxgeo>1 and max(all0[0]+all0[-1]+[initial_diameter])<.999:
            for j in vi:limit[j]=(0.,0.)
        sol=linprog(np.r_[np.zeros(nt*nw),1.],A_ub=vstack([A1,A2],format='csr'),
                    b_ub=np.r_[-np.asarray(geometric_value)[gmask],np.asarray(rhs)[mmask]],bounds=limit,method='highs')
        mode='geometry first'
    head=dict(selected=pick,start_material=start_material,mode=mode,linear_status=sol.message,success=sol.success,physical_columns=nt*nphys,material_columns=nt*nmat,material_derivative_audit=chart_derivative_audit,
              inequalities=nrconstraints,independent_targets=nz,training_base=base,training_geometry=all0,
              linearized_full_spectrum_exchange=exchange_log,initial_diameter_fraction=initial_diameter,initial_signed_witnesses=witness_prices,initial_all_character_price=budget,initial_character_translation=wave["translation"])
    report(out,'canonical-normal-density-direction-and-geometric-constraints.json',head)
    if not sol.success:
        print('actual geometry, two signed motions, and harmonic obstructions have no common linear step',head,flush=True)
        return
    c=sol.x[:nt*nw].reshape(nt,nw)
    moved=np.einsum('tj,tjxyk->txyk',c[:,:nphys],shape);head['linear_delta']=float(sol.fun)
    rechart=c[:,nphys:]
    if nmat:
        positive=1-mat.derivative_bound(rechart)
        if positive.min()<=0:raise ArithmeticError('The two continuous circle maps have lost strict monotonicity')
        head['all_time_scalar_coordinate_derivative_lowers']=positive.tolist()
        head['all_time_material_jacobian_lower']=float(positive.prod())
    head['maximum_physical_control']=float(np.max(abs(c[:,:nphys])))
    np.savez_compressed(out/'actual-continuous-canonical-torus-world-increment.npz',time=ts,coeff=moved,weights=c,material=rechart,diameter_cap=cap)
    print('feasible actual shape linear model under the complete registered tensor',head,flush=True)
    times=np.unique(np.r_[ts,(np.arange(37)+.379)/37])
    test=material((43,53),.683)
    checks=material((75,87),.353)
    hold_shape=(77,89);hgrid=material(hold_shape,0.)
    trial=np.array([0.,1/64,1/32,1/16,.125,.375,.75,1.]);allG=[[] for _ in trial];allgeo=[[] for _ in trial]
    allmom=[[] for _ in trial];allH=[[] for _ in trial];endpts=[[] for _ in trial];diam=[[] for _ in trial]
    for jt,t in enumerate(times):
        st=Station(world,t);curve=at_coeff(t,ts,moved)
        is_end=t==0 or t==1
        registered=np.vstack([test,world.labels,extra_labels]) if is_end else test
        reference,initial_J=chart(t,registered)
        material_coeff=at_coeff(t,ts,rechart) if nmat else None
        images=[];transforms=[]
        for h in trial:
            if nmat:
                image,J=mat.chart(reference,initial_J,h*material_coeff)
            else:
                image,J=reference,initial_J
            images.append(image);transforms.append(J)
        # Each candidate's physical surface is priced on identical world labels.
        # Only material derivatives and the two registered endpoint witnesses
        # use the corresponding actual composition.
        independent=np.vstack([checks,hgrid])
        F=world.jets(t,independent);V=E.Basis(independent,*SH,2).jets(curve)
        images=np.asarray(images)
        flat=images.reshape(-1,2)
        mapped_F=world.jets(t,flat).reshape(len(trial),len(registered),6,3)
        mapped_V=E.Basis(flat,*SH,2).jets(curve).reshape(mapped_F.shape)
        split=len(checks)
        for j,h in enumerate(trial):
            cc,res,its=st.correction(curve,h);Y=st.evaluate(F,V,h,cc)
            Ymat=st.evaluate(mapped_F[j],mapped_V[j],h,cc)
            T=transforms[j][:len(test)].swapaxes(1,2)@Ymat[:len(test),1:3]
            allG[j].append(T@T.swapaxes(1,2))
            geo=GeometryConstraints(Y[:split],cap/10,cap if is_end else None,3)
            allgeo[j].append([geo.max_curvature,geo.full_sampled_chord_upper])
            vals,o=invariants(Y[split:],hold_shape);allmom[j].append(moment(o))
            allH[j].append([*vals,o.H[1,1],float(abs(res).max()),its,st.min_response,float(np.linalg.norm(cc))])
            if is_end:
                endpts[j].append(Ymat[len(test):,0])
                diam[j].append(cap*float(geo.diameter.max()))
        if (jt+1)%6==0 or jt+1==len(times):
            np.savez_compressed(out/'ongoing-independent-canonical-normal-shape-evaluations.npz',
                                time=times[:jt+1],geometry=np.array(allgeo),moment=np.array(allmom),invariant=np.array(allH))
            print('independent whole physical normal steps evaluated at floating time nodes',jt+1,len(times),flush=True)
    rows=[]
    for j,step in enumerate(trial):
        G=np.array(allG[j]);geo=np.array(allgeo[j]);mom=np.array(allmom[j]);hh=np.array(allH[j])
        tensor,Htarget=price_all(G,20)
        m0=np.array(signed(*[datum[:len(world.labels)] for datum in endpts[j]],world.rec))/cap
        m1=np.array(signed(*[datum[len(world.labels):] for datum in endpts[j]],measures))/cap
        mark=np.maximum(m0,m1)
        d=np.abs(np.abs(mom[-1])-np.abs(mom[0]))
        def matrix(ix):return unit_hodge(np.array([[hh[ix,0],hh[ix,1]],[hh[ix,1],hh[ix,3]]]))
        scale=scale_at(K,matrix(0),matrix(-1),0.)
        pairs=potential_pairs(mom,K,scale,12)
        waves=[character_price(K,mom[i],mom[k],scale_at(K,matrix(k),matrix(i),0.))['upper'] for i,k in pairs]
        rowdata=dict(step=step,full_tensor=tensor,terminal_full_character=character_price(K,mom[-1],mom[0],scale)['upper'],largest_selected_character=max(waves),
              curvature=float(geo[:,0].max()),ordered_ball=float(geo[:,1].max()),
              diameters=diam[j],signed=mark,original_witness=m0,supplemental_witness=m1,actual_three_amplitudes=d[old3],maximum_endpoint_amplitude=float(d.max()),
              endpoint_amplitude_1_minus1=d[np.flatnonzero((K==(1,-1)).all(1))[0]],
              independent_H_and_logarea_ranges=np.ptp(hh[:,:4],axis=0),max_nonlinear_return=float(hh[:,4].max()),
              min_response=float(hh[:,6].min()),max_return_parameters=float(hh[:,7].max()),
              work_diameter_cap=cap,held=(len(times),len(test),len(checks)))
        rows.append(rowdata)
        np.savez_compressed(out/f'canonical-true-normal-world-candidate-{j}.npz',time=times,sites=test,target=Htarget,
                            k=K,physical_moments=mom,geometry=geo,invariants=hh)
        report(out,'canonical-normal-response-physical-fields-and-complete-held-tensors.json',dict(model=head,held=rows,fd=diagnostics))
        print('actual corrected normal world, two signed motions and complete independent tensor',rowdata,flush=True)

    passing=[j for j,r in enumerate(rows) if j and max(r['curvature'],r['ordered_ball'])<1
             and r['diameters'][0]<=cap and min(r['signed'])>.3
             and r['full_tensor']['whole_table_primal_epsilon']<rows[0]['full_tensor']['pairwise_or_crossing_lower_epsilon']
             and r['terminal_full_character']<rows[0]['terminal_full_character']-1e-9
             and max(r['actual_three_amplitudes']-rows[0]['actual_three_amplitudes'])<2e-6]
    if passing:
        from spatial_target import SpatialTarget
        j=min(passing,key=lambda k:rows[k]['full_tensor']['whole_table_primal_epsilon'])
        GG=np.array(allG[j]);mask=np.arange(len(test))%3!=1
        obs=np.unique(np.r_[0,np.arange(1,len(times),2),len(times)-1])
        tk=SpatialTarget(test[mask],GG[obs][:,mask],shape=(13,15))
        result=tk.fit();result['all_sites_and_times']=tk.evaluate(test,GG)
        report(out,'explicit-positive-shared-metric-of-the-accepted-joint-torus.json',result)
        np.savez_compressed(out/'explicit-positive-shared-metric-of-the-accepted-joint-torus.npz',
                            control=tk.C,frame=tk.frame_controls,shape=tk.shape,candidate=j)
        print('one global positive spatial tensor on the retained nonlinear physical surface',result,flush=True)


if __name__=='__main__':
    main()
