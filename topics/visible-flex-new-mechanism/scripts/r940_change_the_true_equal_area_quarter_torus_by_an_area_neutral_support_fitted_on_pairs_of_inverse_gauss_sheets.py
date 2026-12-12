"""Fit one area-neutral support to multiple real Gauss sheets, then reprice both frozen metrics."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from flint import arb,ctx
import run_projected_complete_cubic_world_on_the_returned_equal_area_quarter as base
import shared_support_differential_on_two_true_gauss_sheets as pair

DEN=2**28
OUT='two_sheet_support_moves_on_the_actual_equiareally_normalized_quarter_torus.json'
PAR='all_time_dyadic_spherical_supports_for_the_common_area_quarter_torus.npz'


class Phase:
    def __init__(self,m,t,ash):
        self.m=m;self.t=float(t);self.st=m.state(self.t)
        self.s=float(m.d.sref) if t==0 else m.d.scale(m.base(self.st,ash)[:,1:3])
    def at_basis(self,B):
        return pair.surface(self.s*self.m.deform(self.m.d.raw(self.st[0],B),self.st[1]))
    def raw(self,q):
        return self.at_basis(base.model.reg.Basis(q,*base.model.reg.SH,2))
    def registered(self,q):
        st=self.st[0][0];c,K,b,s,a,L=st;W=self.m.W
        u,V=base.model.op.chart.chart(q,a,W.kx,W.ky)
        z,J,_=W.M.material(u,self.t,c)
        X,T,N,DN=self.raw(z);D=V@J
        if np.any(np.linalg.det(D)<=0):raise ArithmeticError('nonpositive material map on support proposal')
        return X,D@T,N,D@DN


def frozen(phase,q):
    T=phase.registered(q)[1]
    return T@T.swapaxes(1,2)


def tensor_rows(T,U,W,top):
    Z=W@T;G=Z@Z.swapaxes(1,2);ev,Q=np.linalg.eigh(G)
    d=W[None]@U;out=[]
    for col,sg in ((0,-1),(1,1)):
        val=sg*(ev[:,col]-1);ind=val.argsort()[-top:]
        v=Q[ind,:,col];z=np.einsum('ni,nic->nc',v,Z[ind]);u=np.einsum('ni,knic->knc',v,d[:,ind])
        out.extend(zip(sg*2*np.einsum('nc,knc->nk',z,u),val[ind]))
    return out


def contact_rows(X,T,n,dn,U,V,r,top=12):
    G=T@T.swapaxes(1,2);b=-T@dn.swapaxes(1,2);w=np.linalg.inv(np.linalg.cholesky(G))
    ev,Q=np.linalg.eigh(w@((b+b.swapaxes(1,2))/2)@w.swapaxes(1,2));R=[]
    tree=cKDTree(X);ids=np.arange(len(X))
    for col,sg in ((0,-1),(1,1)):
        val=sg*r*ev[:,col]-1.;ind=val.argsort()[-top:]
        v=(w[ind].swapaxes(1,2)@Q[ind,:,col,None])[...,0]
        z=np.einsum('ni,nic->nc',v,T[ind]);p=np.einsum('ni,nic->nc',v,dn[ind]);u=np.einsum('ni,knic->knc',v,V[:,ind])
        delta=np.einsum('nc,knc->nk',-sg*r*p-2*z,u)
        R.extend(zip(delta,np.maximum(0.,val[ind])-val[ind]))
        near=tree.query(X+sg*r*n,k=2)[1];j=np.where(near[:,0]!=ids,near[:,0],near[:,1])
        chord=X[j]-X;dd=np.sum(chord*chord,axis=1)
        if np.any(dd<=0):raise ArithmeticError('duplicate geometry site')
        val=sg*2*r*np.sum(chord*n,axis=1)/dd-1.;ix=val.argsort()[-top:]
        delta=np.einsum('nc,knc->nk',2*sg*r*n[ix]-2*chord[ix],U[:,j[ix]]-U[:,ix])/dd[ix,None]
        R.extend(zip(delta,np.maximum(0.,val[ix])-val[ix]))
    return R


def program(metric,geometry,sheets,trust,relative):
    k=len(metric[0][0]);H=[];c=[]
    for row,y in metric:H.append(np.r_[row,-1.,0.]);c.append(-y)
    for row,upper in geometry:H.append(np.r_[row,0.,0.]);c.append(upper)
    for row,y in sheets:
        for s in (-1.,1.):
            H.append(np.r_[s*row,0.,-1.]);c.append(s*y)
    fit=linprog(np.r_[np.zeros(k),1.,relative],A_ub=np.asarray(H),b_ub=c,
                 bounds=[(-trust,trust)]*k+[(0,None),(0,None)],method='highs')
    return (np.rint(DEN*fit.x[:k]).astype(np.int64) if fit.success else np.zeros(k,np.int64)),int(fit.status)


def update_surface(data,feat,coeff):
    x,T,n,dN=data;dx,dT=feat.apply(coeff,dN)
    return x+dx,T+dT,n,dN


def main():
    ctx.prec=165;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    m=base.Movie(p)
    if np.any(m.C):raise ArithmeticError('this source binds the attained normalized parent with no extra centered field')
    W=m.W;ts=W.M.ts;target_time=Phase(m,0.,(43,47))
    own=lambda q:frozen(target_time,q)
    axes,degree=pair.modes();nodes=np.unique(np.r_[np.linspace(0.,1.,17),ts[315],ts[1],ts[-2]])
    sh=(31,35);q=base.model.fit.points(sh);g0=own(q)
    terminal=Phase(m,1.,(53,59));labels=np.asarray(m.d.endpoint['labels'],int)
    fixedq=base.model.prev.aff.epcheck.points((25,29))[labels]
    terminal_chord=np.asarray(W.ep['terminal_chord_labels'],float)
    X,_,N,_=terminal.registered(fixedq);C,_,N2,_=terminal.raw(terminal_chord)
    marks=np.vstack((N,N2))
    # Both terminal label sets and the original image-chord endpoints carry an exact
    # support mask, defined by their actual terminal normals. The initial field is zero.
    dy=lambda z:np.array([arb(int(a))/base.model.DEN for a in z.ravel()],object).reshape(z.shape)
    original=m.d.old.points(m.d.endpoint['marks'][1],dy(m.d.coeff[-1]))
    chord=m.d.old.points(m.d.endpoint['chord'],dy(m.d.coeff[-1]))
    audit=max(np.max(abs(X/terminal.s-original.astype(float))),np.max(abs(C/terminal.s-chord.astype(float))))
    if audit>4e-7:raise ArithmeticError(('terminal material or image witness was reindexed',audit))
    controls=[];sessions=[];radius=np.nextafter(float((arb(m.parent_witness['D'])/10).upper()),np.inf)
    settings=[(0,.0007,.06),(0,.0025,.2),(1,.0007,.06),(1,.0025,.2),(2,.0014,.18)]
    cube_basis=lambda x:base.model.reg.Basis(x,*base.model.reg.SH,2)
    qh=base.model.fit.points((39,43));BA=cube_basis(qh)
    ids=np.arange(len(W.q))[::4];held=W.W[ids];ownw=np.linalg.inv(np.linalg.cholesky(own(W.q[ids])))
    for j,t in enumerate(nodes):
        f=Phase(m,t,(45,51));da=f.at_basis(BA);P,row=pair.Features(da[2],axes,degree,marks).area_projection(da[1],da[3])
        X,T,N,dn=f.registered(q);z=np.linalg.solve(np.linalg.cholesky(g0),T);e=np.linalg.eigvalsh(z@z.swapaxes(1,2))
        order=np.max(abs(e-1),axis=1).argsort()[::-1]
        pairs=pair.find_pairs(f.registered,own,q,order)
        y=f.registered(W.q[ids]);basis=pair.Features(y[2],axes,degree,marks)
        U,V=basis.columns(y[3],P);lines=[tensor_rows(y[1],V,w,22) for w in (held,ownw)]
        ga=f.at_basis(BA);mu=pair.Features(ga[2],axes,degree,marks)
        pos,tan=mu.columns(ga[3],P)
        geo=contact_rows(*ga,pos,tan,radius)
        sheet=[]
        for n,F,D,B,rec in pairs:
            phi=pair.Features(n[None],axes,degree,marks)
            _,u=phi.columns(F[None],P)
            C=u[:,0]@F.T
            lhs=pair.vector(D@C+C@D).T;rhs=pair.vector(B)
            scale=max(.2,np.linalg.norm(D)**2,np.linalg.norm(B))
            sheet.extend(zip(lhs/scale,rhs/scale))
        # Finite-difference the actual Gauss-support differential on a regular
        # material chart and check the area-neutral row at this quadrature.
        test=P@np.eye(len(P))[:,j%len(P)]
        if np.linalg.norm(row@test)>3e-11*max(1.,np.linalg.norm(row)):raise ArithmeticError('lost projected area')
        differential_error=None
        if j in (0,len(nodes)//2,len(nodes)-1):
            direction=np.array([.6,-.8]);step=2**-18
            all_displacements,all_derivatives=mu.apply(test,ga[3])
            i=int(np.linalg.norm(all_derivatives,axis=(1,2)).argmax())
            def shifted(z):
                data=f.raw(z);features=pair.Features(data[2],axes,degree,marks)
                return features.apply(test,data[3])[0][0]
            plus=shifted((qh[i:i+1]+step*direction)%1.)
            minus=shifted((qh[i:i+1]-step*direction)%1.)
            predicted=direction@all_derivatives[i]
            differential_error=float(np.linalg.norm((plus-minus)/(2*step)-predicted)/max(1.,np.linalg.norm(predicted)))
            if differential_error>2e-5:raise ArithmeticError(('true spherical support differential',t,differential_error))
        fields=[];stats=[]
        for choice,tr,weight in settings:
            eq=lines[choice] if choice<2 else [*lines[0],*lines[1]]
            raw,code=program(eq,geo,sheet,tr,weight)
            fields.append(raw if j else np.zeros_like(raw));stats.append(code)
        controls.append(fields);sessions.append(dict(time=float(t),regular_sheet_pairs=[a[-1] for a in pairs],physical_difference_error=differential_error,status=stats))
    control=np.asarray(controls).swapaxes(0,1)
    trials=[np.zeros_like(control[0])];desc=[[-1,0]]
    for j,A in enumerate(control):
        for div in (1,2,4,8,16):
            v=np.rint(A/div).astype(np.int64)
            if not any(np.array_equal(v,z) for z in trials):trials.append(v);desc.append([j,div])
    trials=np.asarray(trials)
    np.savez_compressed(out/PAR,source=base.ID,knots=nodes,proposals=control,denominator=DEN,axes=axes,degree=degree,
        keys=desc,terminal_material=fixedq,terminal_chord=terminal_chord)
    S=dict(finished=False,source=base.ID,source_zip=base.ZIP,proof=m.parent_witness,terminal_identity_error=float(audit),
        settings=settings,all_pairs=sum(len(a['regular_sheet_pairs']) for a in sessions),sessions=sessions,keys=desc)
    save=lambda:(out/OUT).write_text(json.dumps(S));save()
    def evaluate(schedule,indices,B,ash,candidates,collect):
        ntr=len(trials);peaks=np.zeros((ntr,4));geos=np.zeros((ntr,3));oriented=np.ones(ntr)
        firstW=np.linalg.inv(np.linalg.cholesky(own(W.q[indices])))
        for jj,t in enumerate(schedule):
            phase=Phase(m,t,ash);ga=phase.at_basis(B);fa=pair.Features(ga[2],axes,degree,marks)
            # The coefficient projector is defined by the true raw-area integral.
            # Full prices refine its quadrature independently of the proposal solve.
            aa=phase.raw(base.model.fit.points(ash));pp,_=pair.Features(aa[2],axes,degree,marks).area_projection(aa[1],aa[3])
            w=phase.registered(W.q[indices]);fw=pair.Features(w[2],axes,degree,marks);cache={}
            for k in candidates:
                raw=base.model.op.interpolate(t,nodes,trials[k])/DEN;key=raw.tobytes()
                if key not in cache:
                    coeff=pp@raw;X,T,N,DN=update_surface(ga,fa,coeff)
                    z=update_surface(w,fw,coeff)[1]
                    vv=np.r_[base.model.core.spectrum(W.W[indices]@z),base.model.core.spectrum(firstW@z)]
                    gg=pair.geometry(X,T,N,DN,radius)
                    signed_ratio=np.sum(np.cross(T[:,0],T[:,1])*N,axis=1)/np.linalg.norm(np.cross(ga[1][:,0],ga[1][:,1]),axis=1)
                    cache[key]=(vv,gg,float(signed_ratio.min()))
                v,g,sg=cache[key];peaks[k]=np.maximum(peaks[k],v);geos[k]=np.maximum(geos[k],g);oriented[k]=min(oriented[k],sg)
            if collect and (jj+1)%45==0:S.update(priced=jj+1,peaks=peaks.tolist(),contacts=geos.tolist());save()
        return peaks,geos,oriented
    coarse_times=np.unique(np.r_[nodes,ts[::9],(nodes[:-1]+nodes[1:])/2,(np.arange(47)+.431)/47])
    pc,gc,oc=evaluate(coarse_times,ids,cube_basis(base.model.fit.points((29,33))),(35,39),range(len(trials)),False)
    eligible=[k for k in range(1,len(trials)) if gc[k].max()<1.012 and oc[k]>0]
    score=lambda z:np.maximum(z[:,::2],z[:,1::2])
    small=score(pc);ranks=[sorted(eligible,key=lambda k:small[k,j]) for j in (0,1)]
    fine=[0]
    for i in range(3):
        for vals in ranks:
            if i<len(vals) and vals[i] not in fine:fine.append(vals[i])
    S.update(coarse_times=len(coarse_times),coarse_peaks=pc.tolist(),coarse_contacts=gc.tolist(),full=fine);save()
    gr=np.unique(np.r_[ts,nodes,(ts[:-1]+ts[1:])[::2]/2,W.view['geometry_times'][::2],W.view['price_times'][::3],
                         (np.arange(107)+.793)/107])
    pf,gf,of=evaluate(gr,np.arange(len(W.q)),W.gf,(51,57),fine,True)
    feasible=[k for k in fine if k and gf[k].max()<1 and of[k]>0];prices=score(pf)
    ranks=[sorted([k for k in feasible if prices[k,j]<prices[0,j]-1e-9],key=lambda k:prices[k,j]) for j in (0,1)]
    selected=[z[0] if z else None for z in ranks]
    checks=sorted(set([0,*[k for k in selected if k is not None]]))
    htimes=np.unique(np.r_[nodes,ts[::7],ts[315],ts[-1],(np.arange(53)+.677)/53]);law=np.zeros((len(checks),len(htimes),4));sh=(41,47);qh=base.model.fit.points(sh);BH=cube_basis(qh)
    for j,t in enumerate(htimes):
        phase=Phase(m,t,(53,59));a=phase.at_basis(BH);fs=pair.Features(a[2],axes,degree,marks)
        aa=phase.raw(base.model.fit.points((53,59)));P,_=pair.Features(aa[2],axes,degree,marks).area_projection(aa[1],aa[3])
        for kk,k in enumerate(checks):
            raw=base.model.op.interpolate(t,nodes,trials[k])/DEN
            X,T,_,_=update_surface(a,fs,P@raw);law[kk,j]=base.model.core.laws(np.concatenate((X[:,None],T),axis=1),1.,sh)
    laws={k:dict(range=np.ptp(a,axis=0).tolist(),terminal=(a[-1]-a[0]).tolist(),at315=(a[np.searchsorted(htimes,ts[315])]-a[0]).tolist()) for k,a in zip(checks,law)}
    S.update(finished=True,full_times=len(gr),metric_sites=len(W.q),geometry_sites=len(W.gf.x),peaks=pf.tolist(),
             contacts=gf.tolist(),orientation=of.tolist(),selection=selected,laws=laws,harmonic_times=len(htimes));save()
    print('area-neutral supports on actual inverse Gauss sheets',S['all_pairs'],len(gr),pf[0],gf[0],selected,
          [(k,pf[k].tolist(),gf[k].tolist(),laws[k]) for k in checks],flush=True)

if __name__=='__main__':main()
