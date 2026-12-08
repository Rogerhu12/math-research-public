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


def main():
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    pick=json.loads(Path('canonical_world_selection.json').read_text())
    world=CanonicalWorld(previous,pick['source']);cap=world.lam*world.cap
    ts=np.linspace(0,1,15);small=material(SH,0.)
    raw=[world.jets(t,small) for t in ts]
    from canonical_input_chart import positive_chart
    chart=positive_chart(previous,world)
    charted=[]
    for t in ts:
        q,J=chart(t,small);Wq=world.jets(t,q);T=J.swapaxes(1,2)@Wq[:,1:3]
        charted.append((q,J,Wq,T))
    GG=np.array([v[-1]@v[-1].swapaxes(1,2) for v in charted])
    raw_metric=np.array([W[:,1:3]@W[:,1:3].swapaxes(1,2) for W in raw])
    logarea=.5*np.linalg.slogdet(raw_metric)[1]
    mid=(logarea.max(0)+logarea.min(0)).reshape(SH)/2
    base,H=price_all(GG,18);Q=np.linalg.inv(np.linalg.cholesky(H));e0=base['whole_table_primal_epsilon']
    shape=[];diagnostics=[]
    for t,W in zip(ts,raw):
        c,r=basis(world,t,small,W,mid);shape.append(c);diagnostics.append(r)
    rates,rate_info=integrated_velocities(raw,small,ts,SH)
    shape=np.concatenate([np.array(shape),rates],axis=1);nt,nw=shape.shape[:2]
    report(out,'nonrigid-speed-and-physical-metric-velocity-projection-on-the-canonical-family.json',rate_info)
    if max(r['adjoint'] for r in diagnostics)>2e-9:raise ArithmeticError(diagnostics)
    np.savez_compressed(out/'canonical-normal-density-physical-shape-directions.npz',time=ts,cartesian=shape)
    print('complete density response and its physical Cartesian realization',diagnostics,flush=True)
    A=Q@GG@Q.swapaxes(1,2);ev,vec=np.linalg.eigh(A)
    sev=np.maximum(1-ev[...,0],ev[...,1]-1);select=np.flatnonzero(sev.max(0)>e0-.10)
    if len(select)<80:select=np.argsort(-sev.max(0))[:80]
    nz=len(select);nr=nt*nw+3*nz+1;last=nr-1
    rowid=[];colid=[];entries=[];rhs=[];kinds=[];geometric_value=[]
    def row(indices,values,bound,kind='metric',value=0.):
        values=np.asarray(values).ravel();indices=np.asarray(indices,int).ravel()
        if len(values)!=len(indices):raise ValueError('row dimension')
        rowid.extend([len(rhs)]*len(values));colid.extend(indices);entries.extend(values);rhs.append(float(bound))
        kinds.append(kind);geometric_value.append(value)
    macro=[];endpoint=[];jmoment=[];jmacro=[];maxgeo=0.;all0=[];initial_diameter=0.
    positions=material((65,73),.549)
    for i,t in enumerate(ts):
        st=Station(world,t)
        iw=np.arange(i*nw,(i+1)*nw)
        W=raw[i];q,J,Wq,physical_tangent=charted[i]
        wg=world.jets(t,positions);end=t==0 or t==1
        ge=GeometryConstraints(wg,cap/10,cap if t==0 else None,100)
        all0.append([ge.max_curvature,ge.full_sampled_chord_upper]);maxgeo=max(maxgeo,*all0[-1],max(ge.diameter,default=0))
        if t==0:initial_diameter=max(ge.diameter,default=0)
        Fp=world.jets(t,world.labels) if end else None
        if end:
            endpoint.append(moment(st.harmonic));macro.append(Fp[:,0])
        dg=[];dgeo=[];jm=[];jv=[]
        for c in shape[i]:
            v=st.column(q,Wq,c);vT=J.swapaxes(1,2)@v[:,1:3]
            dd=physical_tangent@vT.swapaxes(1,2)
            dg.append(Q@(dd+dd.swapaxes(1,2))@Q.swapaxes(1,2))
            gv=st.column(positions,wg,c)
            if len(dgeo)==0 and i in (0,len(ts)//2,len(ts)-1):
                check=ge.check(gv)
                if check>4e-5:raise ArithmeticError(('complete active sphere and curvature differential',check))
                diagnostics[i]['physical_contact_differential']=check
            dgeo.append(ge.column(gv))
            if end:
                jv.append(st.column(world.labels,Fp,c)[:,0])
                mv=st.column(st.Z,st.W,c);h=2e-5
                qm=moment(invariants(st.W-h*mv,st.shape)[1]);qp=moment(invariants(st.W+h*mv,st.shape)[1])
                jm.append((qp-qm)/(2*h))
        dg=np.array(dg);dgeo=np.array(dgeo).T
        if end:jmacro.append(np.array(jv));jmoment.append(np.array(jm))
        for j,ip in enumerate(select):
            for col,sign in ((0,-1),(1,1)):
                deficit=sign*(ev[i,ip,col]-1)
                if deficit<e0-.14:continue
                n=vec[i,ip,:,col];v=np.einsum('a,jab,b->j',n,dg[:,ip],n)
                vH=(sign+e0)*np.array([n[0]**2,2*n[0]*n[1],n[1]**2])
                row(np.r_[iw,nt*nw+3*j+np.arange(3),last],np.r_[sign*v,-vH,-1.],e0-deficit)
        for u,J in zip(ge.values,dgeo):
            if u>.945:row(iw,J,max(.9989-u,-.0003),'geometry',u)
        print('actual local Cartesian density directions and both signed contact derivatives',i,len(dgeo),all0[-1],flush=True)
    vi=np.r_[np.arange(nw),np.arange((nt-1)*nw,nt*nw)]
    for rec in world.rec:
        ids=np.asarray(rec['labels']);w=np.asarray(rec['weights']);w=w/w.sum()
        p,q=macro[0][ids],macro[1][ids];p=p-w@p;q=q-w@q
        l,_,r=np.linalg.svd((p.T*w)@q);rot=(l*np.array([1.,1.,rec['sign']*np.linalg.det(l@r)]))@r
        y=q-p@rot;norm=np.sqrt(w@(y*y).sum(1));f=w[:,None]*y/(norm*cap)
        x0=np.einsum('pi,hpi->h',-f@rot.T,jmacro[0][:,ids])
        x1=np.einsum('pi,hpi->h',f,jmacro[1][:,ids])
        row(vi,-np.r_[x0,x1],norm/cap-.301,'motion')
    old3=np.array([np.flatnonzero((K==k).all(1)|(K==-np.asarray(k)).all(1))[0] for k in FREQUENCIES])
    amps=np.abs(endpoint[1])-np.abs(endpoint[0])
    for j in old3:
        d0=np.real(jmoment[0][:,j]*np.conj(endpoint[0][j]))/max(abs(endpoint[0][j]),1e-12)
        d1=np.real(jmoment[1][:,j]*np.conj(endpoint[1][j]))/max(abs(endpoint[1][j]),1e-12)
        row(vi,np.sign(amps[j])*np.r_[-d0,d1],1e-8,'amplitude')
    nrconstraints=len(rhs)
    M=coo_matrix((entries,(rowid,colid)),shape=(nrconstraints,nr)).tocsr()
    sign=np.zeros(nr);sign[-1]=1.
    bounds=[(-.009,.009)]*(nt*nw)+[(-.030,.030)]*(3*nz)+[(-.06,.03)]
    sol=linprog(sign,A_ub=M,b_ub=rhs,bounds=bounds,method='highs')
    mode='complete metric'
    if maxgeo>1 or not sol.success:
        from scipy.sparse import hstack,vstack,csr_matrix
        gmask=np.array(kinds)=='geometry';mmask=np.array(kinds)=='motion'
        A1=hstack([M[gmask,:nt*nw],-np.ones((gmask.sum(),1))],format='csr')
        A2=hstack([M[mmask,:nt*nw],csr_matrix((mmask.sum(),1))],format='csr')
        limit=[(-.014,.014)]*(nt*nw)+[(0.,maxgeo+.005)]
        if maxgeo>1 and max(all0[0]+all0[-1]+[initial_diameter])<.999:
            for j in vi:limit[j]=(0.,0.)
        sol=linprog(np.r_[np.zeros(nt*nw),1.],A_ub=vstack([A1,A2],format='csr'),
                    b_ub=np.r_[-np.asarray(geometric_value)[gmask],np.asarray(rhs)[mmask]],bounds=limit,method='highs')
        mode='geometry first'
    head=dict(selected=pick,mode=mode,linear_status=sol.message,success=sol.success,physical_columns=nt*nw,
              inequalities=nrconstraints,independent_targets=nz,training_base=base,training_geometry=all0,
              initial_diameter_fraction=initial_diameter)
    report(out,'canonical-normal-density-direction-and-geometric-constraints.json',head)
    if not sol.success:
        print('actual geometry, two signed motions, and harmonic obstructions have no common linear step',head,flush=True)
        return
    c=sol.x[:nt*nw].reshape(nt,nw)
    moved=np.einsum('tj,tjxyk->txyk',c,shape);head['linear_delta']=float(sol.fun)
    np.savez_compressed(out/'actual-continuous-canonical-torus-world-increment.npz',time=ts,coeff=moved,weights=c,diameter_cap=cap)
    print('feasible actual shape linear model under the complete registered tensor',head,flush=True)
    times=np.unique(np.r_[ts,(np.arange(37)+.379)/37])
    test=material((43,53),.683)
    checks=material((75,87),.353)
    hold_shape=(77,89);hgrid=material(hold_shape,0.)
    trial=np.array([0.,.125,.375,.75,1.]);allG=[[] for _ in trial];allgeo=[[] for _ in trial]
    allmom=[[] for _ in trial];allH=[[] for _ in trial];endpts=[[] for _ in trial];diam=[[] for _ in trial]
    for jt,t in enumerate(times):
        st=Station(world,t);curve=at_coeff(t,ts,moved)
        image,J=chart(t,test)
        coords=np.vstack([image,checks,hgrid,world.labels if t==0 or t==1 else np.empty((0,2))])
        F=world.jets(t,coords);V=E.Basis(coords,*SH,2).jets(curve)
        m1=len(test);m2=m1+len(checks);m3=m2+len(hgrid);is_end=(t==0 or t==1)
        for j,h in enumerate(trial):
            cc,res,its=st.correction(curve,h);Y=st.evaluate(F,V,h,cc)
            T=J.swapaxes(1,2)@Y[:m1,1:3];allG[j].append(T@T.swapaxes(1,2))
            geo=GeometryConstraints(Y[m1:m2],cap/10,cap if is_end else None,3)
            allgeo[j].append([geo.max_curvature,geo.full_sampled_chord_upper])
            vals,o=invariants(Y[m2:m3],hold_shape);allmom[j].append(moment(o))
            allH[j].append([*vals,o.H[1,1],float(abs(res).max()),its,st.min_response,float(np.linalg.norm(cc))])
            if is_end:
                endpts[j].append(Y[m3:,0])
                diam[j].append(float(geo.diameter.max()))
        if (jt+1)%6==0 or jt+1==len(times):
            np.savez_compressed(out/'ongoing-independent-canonical-normal-shape-evaluations.npz',
                                time=times[:jt+1],geometry=np.array(allgeo),moment=np.array(allmom),invariant=np.array(allH))
            print('independent whole physical normal steps evaluated at floating time nodes',jt+1,len(times),flush=True)
    rows=[]
    for j,step in enumerate(trial):
        G=np.array(allG[j]);geo=np.array(allgeo[j]);mom=np.array(allmom[j]);hh=np.array(allH[j])
        tensor,Htarget=price_all(G,20)
        mark=np.array(signed(*endpts[j],world.rec))/cap
        d=np.abs(np.abs(mom[-1])-np.abs(mom[0]))
        def matrix(ix):return unit_hodge(np.array([[hh[ix,0],hh[ix,1]],[hh[ix,1],hh[ix,3]]]))
        scale=scale_at(K,matrix(0),matrix(-1),0.)
        pairs=potential_pairs(mom,K,scale,12)
        waves=[character_price(K,mom[i],mom[k],scale_at(K,matrix(k),matrix(i),0.))['upper'] for i,k in pairs]
        rowdata=dict(step=step,full_tensor=tensor,terminal_full_character=waves[0],largest_selected_character=max(waves),
              curvature=float(geo[:,0].max()),ordered_ball=float(geo[:,1].max()),
              diameters=diam[j],signed=mark,actual_three_amplitudes=d[old3],maximum_endpoint_amplitude=float(d.max()),
              endpoint_amplitude_1_minus1=d[np.flatnonzero((K==(1,-1)).all(1))[0]],
              independent_H_and_logarea_ranges=np.ptp(hh[:,:4],axis=0),max_nonlinear_return=float(hh[:,4].max()),
              min_response=float(hh[:,6].min()),max_return_parameters=float(hh[:,7].max()),
              work_diameter_cap=cap,held=(len(times),len(test),len(checks)))
        rows.append(rowdata)
        np.savez_compressed(out/f'canonical-true-normal-world-candidate-{j}.npz',time=times,sites=test,target=Htarget,
                            k=K,physical_moments=mom,geometry=geo,invariants=hh)
        report(out,'canonical-normal-response-physical-fields-and-complete-held-tensors.json',dict(model=head,held=rows,fd=diagnostics))
        print('actual corrected normal world, two signed motions and complete independent tensor',rowdata,flush=True)


if __name__=='__main__':
    main()
