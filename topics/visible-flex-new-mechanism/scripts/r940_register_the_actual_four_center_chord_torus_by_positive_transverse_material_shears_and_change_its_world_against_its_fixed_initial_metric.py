"""Move the accepted four-center torus and its material coordinates against its actual fixed initial metric."""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import json

import numpy as np
from flint import ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

import multiple_surface_chord_controls as old
import returned_actual_moving_initial_hull as parent
from affine_conformal_rows import Periods
from actual_moving_initial_torus_inside_its_old_convex_hull import blend, DEN
from finite_cylindrical_world_cones import spectrum
from full_normal_chord_prices import chords
from physical_conormal_world import focal
from selected_real_four_center_world import ID, ZIP

OUT='joint_anchored_material_ridges_and_moving_chords_relative_to_the_selected_four_center_initial_tensor.json'
PAR='time_dependent_material_ridges_and_three_physical_chord_mixtures_of_the_fixed_initial_torus.npz'
CDEN=2**34
KEYS=np.asarray([(1,0),(0,1),(1,1),(1,-1)], dtype=int)
HARMONICS=4
WIDTH=1./128
MODES=1+2*HARMONICS
NC=len(KEYS)*MODES+3


class Chart:
    def __init__(self,anchors):
        # Repeated or nearly coincident projected marks are covered by open plateaus.
        # Their separation never appears in a denominator.
        self.projections=[np.unique((anchors@k)%1.) for k in KEYS]

    def terms(self,q,j):
        k=KEYS[j]
        u=q@k
        dist=(u[:,None]-self.projections[j][None]+.5)%1.-.5
        x=np.clip((abs(dist)-WIDTH)/WIDTH,0.,1.)
        masks=x**3*(10.-15.*x+6.*x*x)
        dm=30.*x*x*(1.-x)**2*np.sign(dist)/WIDTH
        mask=np.ones(len(q));slope=np.zeros(len(q))
        for m,d in zip(masks.T,dm.T):
            slope=slope*m+mask*d
            mask=mask*m
        f=2*np.pi*np.arange(1,HARMONICS+1);angle=u[:,None]*f
        C=np.column_stack([np.ones(len(q)),np.cos(angle),np.sin(angle)])
        D=np.column_stack([np.zeros(len(q)),-f*np.sin(angle),f*np.cos(angle)])
        return C*mask[:,None],D*mask[:,None]+C*slope[:,None]

    def directions(self,q):
        for j,k in enumerate(KEYS):
            C,D=self.terms(q,j)
            yield j*MODES,k,np.array([-k[1],k[0]]),C,D

    def apply(self,q,coef):
        z=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
        for j,(a,b) in enumerate(KEYS):
            k=np.array([a,b]);d=np.array([-b,a])
            C,D=self.terms(z,j);w=coef[j*MODES:(j+1)*MODES]
            f=C@w;df=D@w
            J+=((J@k)*df[:,None])[:,:,None]*d
            z+=f[:,None]*d
        return z%1.,J


def clock(clock,t):
    j=int(np.clip(np.searchsorted(clock,t,'right')-1,0,len(clock)-2))
    u=(t-clock[j])/(clock[j+1]-clock[j])
    return j, np.array([1-u,u])


class Movie:
    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text())
        if b['run']!=ID or b['sha256']!=ZIP:
            raise ArithmeticError('unexpected four-center physical parent')
        class ParentPath:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps(dict(run=parent.ID,sha256=parent.ZIP)))
                return path/k
            def __getattr__(self,k):return getattr(path,k)
            def __fspath__(self):return str(path)
        self.A=parent.Source(ParentPath())
        r=json.loads((path/old.OUTPUT).read_text())
        with np.load(path/old.COEFF) as z:
            self.centers=z['centers'].copy();self.width=float(z['width']);self.old_time=z['clock'].copy()
            self.bank=z['coef'].copy();self.sel=int(z['selected'])
            if int(z['denominator'])!=DEN:raise ArithmeticError('different physical coefficient denominator')
        if self.sel!=r['selected'] or self.sel!=2 or self.A.world!=r['source']:
            raise ArithmeticError('different selected coefficient array')
        digest=hashlib.sha256(self.A.world.encode()+self.centers.tobytes()+np.asarray([self.width]).tobytes()+
                              self.old_time.tobytes()+self.bank[self.sel].tobytes()).hexdigest()
        if digest!=r['new_world']:raise ArithmeticError('changed four-center physical field')
        self.record=r;self.sha=digest
        self.W=old.MovingSegments(self.A,self.centers)
        self.chart=Chart(self.A.protected)
        self.choices=[0]
        vectors=(self.bank-self.bank[self.sel]).reshape(len(self.bank),-1).astype(float)
        for _ in range(2):
            Q,_=np.linalg.qr(vectors[self.choices].T,mode='reduced')
            residual=vectors-(vectors@Q)@Q.T
            lengths=np.linalg.norm(residual,axis=1);lengths[self.choices+[self.sel]]=-1.
            self.choices.append(int(np.argmax(lengths)))
        self.qhshape=(21,23);self.qh=old.points(self.qhshape)
        hits=np.asarray(r['sites'])[r['independent_ids'].index(self.sel)]
        self.clock=np.unique(np.r_[0.,1.,hits[:,0],self.A.hot_times,self.old_time[::3],self.A.ts[::24]])
        self.zero=np.zeros(NC)
        self.hits=hits
        self.mark=r['signed_marks']
        self.image=r['image_lower']

    def weights(self,t,a):
        c=blend(self.old_time,self.bank[self.sel],t)
        D=np.asarray([blend(self.old_time,self.bank[i],t)-c for i in self.choices])
        return c+a[-3:]@D

    def coefficient(self,C,t):
        j,a=clock(self.clock,t)
        return (a@C[j:j+2])/CDEN

    def limits(self,t):
        limits=[(-.004,.004)]*(len(self.zero)-3)+[(0.,1.)]*3
        if t==0.:return [(0.,0.)]*len(self.zero)
        if t==1.:limits[-3:]=[(0.,0.)]*3
        return limits

    def registered(self,t,q,a):
        if np.any(a[:-3]):
            z,J=self.chart.apply(q,a)
        else:z,J=q,None
        X,T,n,N=self.W.field(t,z,self.width).shape(self.weights(t,a))
        return (X,T,n,N) if J is None else (X,J@T,n,J@N)

    def compare(self,t,q,a):
        T=self.registered(t,q,a)[1]
        return T@T.swapaxes(1,2)

    def physical(self,t,q,a):
        return self.W.field(t,q,self.width,False).shape(self.weights(t,a))

    def raw_shapes(self,t,q,registered=True):
        field=self.W.field(t,q,self.width,registered)
        return [field.shape(blend(self.old_time,self.bank[i],t))[1] for i in [self.sel,*self.choices]]


def kin(M,t,q,H):
    raw=M.raw_shapes(t,q);T=raw[0]
    ev,L,U,vectors=spectrum(T,H)
    ans=[]
    for side,sgn in ((0,-1.),(1,1.)):
        ids=np.argsort(ev[:,side])[-32:]
        v=(L[ids].swapaxes(1,2)@vectors[ids,:,side:side+1])[...,0]
        Tv=np.einsum('ni,nik->nk',v,T[ids])
        d=np.empty((len(ids),len(M.zero)))
        pos=q[ids];eta=2**-17
        delta=[]
        for axis in np.eye(2):
            allq=np.vstack(((pos-eta*axis)%1.,(pos+eta*axis)%1.))
            tang=M.registered(t,allq,M.zero)[1]
            minus,plus=np.split(tang,2)
            vv=np.einsum('ni,nik->nk',v,(plus-minus)/(2*eta))
            delta.append(2*np.einsum('na,na->n',Tv,vv))
        Gv=np.einsum('nik,nk->ni',T[ids],Tv)
        for start,k,e,C,D in M.chart.directions(pos):
            d[:,start:start+C.shape[1]]=(np.stack(delta,axis=1)@e)[:,None]*C+(
                2*(Gv@e)*(v@k))[:,None]*D
        for i,T1 in enumerate(raw[1:]):
            W=np.einsum('ni,nik->nk',v,T1[ids]-T[ids])
            d[:,-3+i]=2*np.einsum('nk,nk->n',Tv,W)
        ans.append((ev[ids,side],sgn*d))
    return ans


def invariant(T,shape,probes):
    p=Periods(T.reshape(*shape,2,3))
    return np.log(np.r_[np.einsum('mi,ij,mj->m',probes,p.H,probes),p.density.mean()])


def harmonic_rows(M,t,probes):
    raw=M.raw_shapes(t,M.qh,False);base=raw[0]
    v=invariant(base,M.qhshape,probes);step=2**-14
    d=np.zeros((len(v),len(M.zero)))
    for i,T in enumerate(raw[1:]):
        D=T-base
        d[:,-3+i]=(invariant(base+step*D,M.qhshape,probes)-invariant(base-step*D,M.qhshape,probes))/(2*step)
    return v,d


def propose(M,q,times):
    H=M.compare(0.,q,M.zero);nt=len(M.clock);nc=len(M.zero);dim=nt*nc+2
    rows=[];cols=[];data=[];rhs=[]
    def add(t,D,c,e=None):
        j,w=clock(M.clock,t)
        for row,offset in zip(D,c):
            m=len(rhs);rhs.append(float(-offset))
            ids=np.flatnonzero(row)
            for node,weight in enumerate(w):
                cols.extend(((j+node)*nc+ids).tolist());rows.extend([m]*len(ids))
                data.extend((row[ids]*weight).tolist())
            if e is not None:
                rows.append(m);cols.append(dim-e);data.append(-1.)
    T=M.raw_shapes(0.,M.qh,False)[0];P=Periods(T.reshape(*M.qhshape,2,3))
    probes=np.array([[1.,0.],[0.,1.],[2**-.5,2**-.5],[2**-.5,-2**-.5]])@np.linalg.inv(np.linalg.cholesky(P.H))
    h0=invariant(T,M.qhshape,probes)
    density_ref=M.density_rows(0.)[0] if hasattr(M,'density_rows') else None
    for t in times:
        for e,J in kin(M,t,q,H):
            add(t,J,e,2)
        v,J=harmonic_rows(M,t,probes)
        for sign in (1.,-1.):add(t,sign*J,sign*(v-h0),1)
        if density_ref is not None:
            v,J=M.density_rows(t)
            for sign in (1.,-1.):add(t,sign*J,sign*(v-density_ref),1)
    for t in M.clock:
        d=np.zeros((1,nc));d[0,-3:]=1.
        add(t,d,np.array([-1.]))
    A=coo_matrix((data,(rows,cols)),shape=(len(rhs),dim)).tocsr()
    bounds=[]
    for t in M.clock:
        bounds.extend(M.limits(t))
    proposals=[];diag=[]
    for hweight in (.0,.28):
        objective=np.zeros(dim);objective[-2:]=[1.,hweight]
        r=linprog(objective,A_ub=A,b_ub=rhs,bounds=bounds+[(0.,2.),(0.,3.)],method='highs')
        if not r.success:
            diag.append(dict(success=False,message=r.message))
            continue
        X=r.x[:-2].reshape(nt,nc);X[:,-3:]=np.maximum(0.,X[:,-3:])
        X[:,-3:]/=np.maximum(1.,X[:,-3:].sum(1))[:,None]
        for s in (1.,.5,.25):
            C=np.rint(s*X*CDEN).astype(np.int64)
            C[:,-3:]=np.floor(s*X[:,-3:]*CDEN).astype(np.int64)
            proposals.append(C)
        diag.append(dict(success=True,peak=float(r.x[-2]),period=float(r.x[-1]),hweight=hweight))
    if not proposals:return np.empty((0,nt,nc),np.int64),diag
    bank=np.unique(np.stack(proposals),axis=0)
    if np.any(bank[:,0]) or (not getattr(M,'free_terminal',False) and np.any(bank[:,-1,-3:])) or np.min(bank[:,:,-3:])<0 or np.max(bank[:,:,-3:].sum(2))>CDEN:
        raise ArithmeticError('restored endpoint or physical hull budget')
    return bank,diag


def check_rows(M):
    t=.613
    q=np.vstack((M.hits[:,1:],M.centers,old.points((7,9),.217)))
    H=M.compare(0.,q,M.zero)
    groups=kin(M,t,q,H)
    T=M.registered(t,q,M.zero)[1];side,L,_,vec=spectrum(T,H)
    a=M.zero.copy();a[:-3]=np.sin(np.arange(len(a)-3)+.3)*.01;a[-3:]=[.21,-.13,.07]
    step=2**-15
    minus=M.compare(t,q,-step*a);plus=M.compare(t,q,step*a)
    dG=(plus-minus)/(2*step)
    errors=[]
    for index,(_,J) in enumerate(groups):
        ids=np.argsort(side[:,index])[-32:]
        v=(L[ids].swapaxes(1,2)@vec[ids,:,index:index+1])[...,0]
        fd=(2*index-1)*np.einsum('ni,nij,nj->n',v,dG[ids],v)
        errors.append(float(np.max(abs(J@a-fd))))
    z,J=M.chart.apply(M.A.protected,a)
    periodic=z-M.A.protected;periodic-=np.rint(periodic)
    if np.max(abs(periodic))>2e-14 or np.max(abs(np.linalg.det(J)-1))>2e-13:
        raise ArithmeticError('registered macro landmarks moved')
    if max(errors)>2e-3:raise ArithmeticError(('full material and world directional rows',errors))
    return errors


def price(M,C,times,q,feet,H):
    worst=np.zeros(5);sites=np.zeros((5,3));periods=np.zeros(2)
    h0=None
    for t in times:
        a=M.coefficient(C,t)
        _,T,_,N=M.registered(t,q,a)
        ev=spectrum(T,H)[0];v=ev.max(0);i=ev.argmax(0)
        f,ix=focal(T,N,limit=1);pk=float(M.A.r*np.sqrt(f[0]));where=q[ix[0]]
        vals=np.r_[v,pk,0.,0.];xy=np.vstack((q[i],where,np.zeros((2,2))))
        if feet is not None:
            X,U,n,N=M.physical(t,feet,a)
            f,ix=focal(U,N,limit=1);other=float(M.A.r*np.sqrt(f[0]))
            if other>vals[2]:vals[2]=other;xy[2]=feet[ix[0]]
            feetval,k=chords(X,n,M.A.r);vals[3:]=feetval[:2];xy[3:]=feet[k[:,0]]
            th=M.physical(t,M.qh,a)[1]
            P=Periods(th.reshape(*M.qhshape,2,3));area=P.density.mean()
            if h0 is None:h0=(P.H.copy(),area)
            periods=np.maximum(periods,[old.distances(P.H[None],h0[0])[0],abs(np.log(area/h0[1]))])
        enter=vals>worst;worst[enter]=vals[enter];sites[enter]=np.column_stack((np.full(5,t),xy))[enter]
    return worst,sites,periods


def main(movie_factory=None):
    ctx.prec=192
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    M=(movie_factory or Movie)(p)
    q=old.unique_rows(np.vstack((M.centers,M.A.hot,M.A.required[::18],M.hits[:,1:],old.points((27,31),.271))))
    ts=np.unique(np.r_[M.clock,M.hits[:,0],M.A.hot_times,(np.arange(29)+.317)/29])
    fd=check_rows(M)
    bank,diagnostics=propose(M,q,ts)
    result=dict(source=M.sha,target='induced initial tensor of the selected four-center field',directions=diagnostics,finite_difference=fd,
                charts=getattr(M,'chart_description','four ordered time-dependent transverse shears with protected plateaus'),physical_alternatives=M.choices,
                signed=M.mark,image=M.image,diameter_upper=str(M.A.D),selected=-1)
    if hasattr(M,'station_response'):
        result['material_value_fixed_differential_response']=M.station_response()
    def save():
        old.report(out,OUT,result)
        np.savez_compressed(out/PAR,clock=M.clock,bank=bank,denominator=CDEN,selected=int(result['selected']),
                           parent_record=int(M.sel),physical_alternatives=M.choices,keys=KEYS,protected=M.A.protected)
    save()
    if not len(bank):
        result['finished']=True;save();return
    H=M.compare(0.,q,M.zero)
    coarse=[price(M,C,ts,q,None,H)[0].tolist() for C in bank]
    result['working_sides']=coarse
    # The original completed record retains the final hotspots. Their union with a new
    # staggered grid is repriced for both the parent and its proposed successors.
    r=M.record
    work=old.unique_rows(np.vstack((M.centers,M.A.hot,M.A.required[::16],old.points((25,29),.173))))
    hwork=old.unique_rows(np.vstack((work,M.A.hot,old.points((33,37),.527))))
    stage=np.asarray(r.get('coarse_sites',[]))
    if not len(stage):
        # The previous completed record keeps every accepted fine hotspot; the
        # preliminary coordinates are not members of its final archive.
        stage=np.asarray(r['sites'])
    fg=old.unique_rows(np.vstack((M.centers,M.A.hot,M.A.audit_feet,old.points((39,43),.589))))
    fine=old.unique_rows(np.vstack((hwork,M.A.required,stage.reshape(-1,3)[:,1:],fg,
                                   old.points((53,55),.349),M.hits[:,1:],old.points((37,41),.719))))
    t0=np.unique(np.r_[M.old_time,M.A.hot_times,M.A.ts[::9],(np.arange(31)+.273)/31])
    tt=np.unique(np.r_[M.old_time,t0,M.A.ts,M.A.clock,(M.old_time[1:]+M.old_time[:-1])/2,(np.arange(83)+.687)/83])
    H=M.compare(0.,fine,M.zero)
    zero=np.zeros_like(bank[0])
    base,base_foot,h0=price(M,zero,tt,fine,fg,H)
    result.update(baseline=base.tolist(),baseline_sites=base_foot.tolist(),baseline_periods=h0.tolist(),
                  grid=[len(tt),len(fine),len(fg)],independent=[])
    save()
    order=sorted(range(len(bank)),key=lambda i:max(coarse[i][:2]))
    for i in order[:2]:
        v,a,hm=price(M,bank[i],tt,fine,fg,H)
        result['independent'].append(dict(index=i,sides=v.tolist(),feet=a.tolist(),periods=hm.tolist()))
        picked=[w for w in result['independent'] if max(w['sides'][2:])<1. and max(w['sides'][:2])<max(base[:2])]
        if picked:result['selected']=int(min(picked,key=lambda w:max(w['sides'][:2]))['index'])
        save()
    if hasattr(M,'moment_audit'):
        charts={'parent':zero}
        if result['selected']>=0:charts['selected']=bank[result['selected']]
        result['measured_density_moment_spans']=M.moment_audit(charts,tt)
    result['finished']=True;save()
    print('fixed actual four-center tensor; joint integrable marker-preserving shears and changing physical chords',
          {k:result[k] for k in ('grid','baseline','baseline_periods','selected','independent')},flush=True)


if __name__=='__main__':
    main()
