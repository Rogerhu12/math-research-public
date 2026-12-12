"""Fit opposite physical supports on separated material sheets of the actually returned torus."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import fit_the_true_equiareally_normalized_torus_by_a_single_spherical_support_on_multiple_gauss_sheets as earlier
import protected_material_cut_for_opposite_spherical_supports as cutlib
from returned_common_support_before_splitting_material_sheets import ID,ZIP

pair=earlier.pair
base=earlier.base
DEN=earlier.DEN
OUT='oppositely_signed_spherical_world_supports_on_the_returned_normalized_quarter_torus.json'
PAR='actual_time_controls_for_separated_material_sheets_of_the_equal_area_torus.npz'


class Body:
    def __init__(self,p):
        bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
        old,old_zip=base.ID,base.ZIP
        if (bound['run'],bound['sha256'])!=(ID,ZIP):raise ValueError('different physical predecessor')
        try:
            base.ID,base.ZIP=ID,ZIP
            self.movie=base.Movie(p)
        finally:base.ID,base.ZIP=old,old_zip
        self.rec=json.loads((p/earlier.OUT).read_text())
        if not self.rec['finished'] or self.rec['source']!=old or self.rec['source_zip']!=old_zip:
            raise ValueError('different area-normalized quarter used for the common-support fit')
        with np.load(p/earlier.PAR,allow_pickle=False) as a:
            if int(a['source'])!=old or int(a['denominator'])!=DEN:raise ValueError('different spherical basis')
            self.axes=a['axes'].copy();self.deg=a['degree'].copy();self.knots=a['knots'].copy()
            self.qmark=a['terminal_material'].copy();self.chord=a['terminal_chord'].copy()
            sel=self.rec['selection']
            self.pick=next((x for x in sel if x is not None),0)
            ind,div=a['keys'][self.pick]
            if [int(ind),int(div)]!=self.rec['keys'][self.pick]:raise ValueError('different common-support selection')
            fields=a['proposals']
            self.coeff=np.zeros_like(fields[0]) if ind<0 else np.rint(fields[ind]/div).astype(np.int64)
        t=earlier.Phase(self.movie,1.,(53,59))
        self.marks=np.vstack((t.registered(self.qmark)[2],t.raw(self.chord)[2]))


class Phase:
    def __init__(self,body,t,sh):
        self.body=body;self.t=float(t)
        self.old=earlier.Phase(body.movie,t,sh)
        v=base.model.op.interpolate(t,body.knots,body.coeff)/DEN
        self.c=None
        if np.any(v):
            d=self.old.raw(base.model.fit.points(sh))
            ff=pair.Features(d[2],body.axes,body.deg,body.marks)
            P,_=ff.area_projection(d[1],d[3]);self.c=P@v

    def map(self,q):
        c,K,b,s,a,L=self.old.st[0][0];W=self.body.movie.W
        u,V=base.model.op.chart.chart(q,a,W.kx,W.ky);z,J,_=W.M.material(u,self.t,c);D=V@J
        if np.any(np.linalg.det(D)<=0):raise ValueError('material chart is not positive at a physical site')
        return z,D

    def raw(self,q,B=None):
        d=self.old.raw(q) if B is None else self.old.at_basis(B)
        if self.c is None:return d
        ff=pair.Features(d[2],self.body.axes,self.body.deg,self.body.marks)
        return earlier.update_surface(d,ff,self.c)

    def registered(self,q):
        z,D=self.map(q);X,T,n,dn=self.raw(z)
        return z,(X,D@T,n,D@dn)


def feature(d,q,body,cut,cover):
    return cutlib.SignedFeatures(d[2],q,body.axes,body.deg,body.marks,cut,cover)


def program(metric,contact,laws,sheets,trust,ih,im):
    n=len(metric[0][0]);M=[];b=[]
    def row(v,y,k):
        extra=np.zeros(3)
        if k is not None:extra[k]=-1.
        M.append(np.r_[v,extra]);b.append(y)
    for v,price in metric:row(v,-price,0)
    for v,price in contact:row(v,price,None)
    for v,value in laws:
        for s in (-1,1):row(s*v,-s*value,1)
    for v,value in sheets:
        for s in (-1,1):row(s*v,s*value,2)
    result=linprog(np.r_[np.zeros(n),1.,ih,im],A_ub=M,b_ub=b,bounds=[(-trust,trust)]*n+[(0,None)]*3,method='highs')
    return result


def gauss_rows(record,phase,target,body,cut,cover,P):
    q=np.asarray(record['material']);raw,d=phase.registered(q)
    F=pair.frame(d[2][0]);B=target(q);one=pair.radii(d[1][0],d[3][0],B[0],F);two=pair.radii(d[1][1],d[3][1],B[1],F)
    if one is None or two is None:return []
    R,A=one;S,B=two;sign=cut.signs(raw);D=R-sign[0]*sign[1]*S
    if np.linalg.norm(d[2][0]-d[2][1])>1.e-7:return []
    mu=feature((None,None,d[2][:1],None),raw[:1],body,cut,cover)
    _,u=mu.columns(F[None],P);C=u[:,0]@F.T
    lhs=pair.vector(D@C+C@D).T;rhs=pair.vector(R@R-S@S-A+B)
    scale=max(.3,np.linalg.norm(R)**2+np.linalg.norm(S)**2,np.linalg.norm(A)+np.linalg.norm(B))
    return list(zip(lhs/scale,rhs/scale))


def physical_laws(tangent,delta,shape):
    law,stress=base.rows.PeriodicForms(tangent.reshape(*shape,2,3)).rows((1.,0.))
    if delta is None:return law[1:]
    x=np.einsum('pia,kpja->kpij',tangent,delta);dg=x+x.swapaxes(-1,-2)
    s=stress[1:].reshape(4,-1,2,2);jac=np.einsum('lpij,kpij->lk',s,dg)/len(tangent)
    return law[1:],jac


def main():
    earlier.ctx.prec=172;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    body=Body(p);m=body.movie;W=m.W
    phase=lambda t:Phase(body,t,(39,45))
    cut,cut_stats=cutlib.choose_cut(body.rec['sessions'],phase)
    initial=phase(0.);own=lambda q:earlier.frozen(initial.old,q)
    if np.any(body.coeff[0]):raise ValueError('stored initial support changes the fixed induced target')
    nodes=body.knots;sh=(35,39);sq=base.model.fit.points(sh);own_law=physical_laws(initial.raw(sq)[1],None,sh)
    ids=np.arange(len(W.q))[::4];wh=W.W[ids];wo=np.linalg.inv(np.linalg.cholesky(own(W.q[ids])))
    radius=np.nextafter(float(earlier.arb(m.parent_witness['D'])/10),np.inf)
    opts=[(0,.0008,.24,.05),(0,.002,.5,.12),(1,.0008,.2,.05),(1,.002,.5,.12)]
    rec=[];fields=[];pairs=body.rec['sessions']
    for j,t in enumerate(nodes):
        pp=phase(t);cover=cut.bounds(pp.old.raw);more=cut.bounds(pp.old.raw,16)
        d=pp.raw(sq);f=feature(d,sq,body,cut,cover);proj,area=f.area_projection(d[1],d[3])
        q,dw=pp.registered(W.q[ids]);fw=feature(dw,q,body,cut,cover)
        U,V=f.columns(d[3],proj);U0,V0=fw.columns(dw[3],proj)
        # Equilibrate physical stress rows across steep collars and protect the entire signed update.
        strength=np.maximum(1.,np.max(np.linalg.norm(V,axis=(2,3)),axis=1)/5.)
        P=proj/strength[None];U/=strength[:,None,None];V/=strength[:,None,None,None]
        V0/=strength[:,None,None,None]
        met=[earlier.tensor_rows(dw[1],V0,w,22) for w in (wh,wo)]
        contacts=earlier.contact_rows(*d,U,V,radius);val,jac=physical_laws(d[1],V,sh)
        laws=list(zip(jac,val-own_law))
        sheet=[]
        if abs(pairs[j]['time']-t)>1.e-14:raise ValueError('different time knots')
        for z in pairs[j]['regular_sheet_pairs']:sheet.extend(gauss_rows(z,pp,own,body,cut,cover,P))
        bank=[];codes=[]
        for route,trust,ih,im in opts:
            opt=program(met[route],contacts,laws,sheet,trust,ih,im)
            # The exact continuously varying area projector will be applied again at every interpolated time.
            raw=opt.x[:len(strength)]/strength if opt.success and j else np.zeros(len(strength))
            bank.append(np.rint(DEN*raw).astype(np.int64));codes.append(int(opt.status))
        derivative_error=None
        if j in (0,len(nodes)//2,len(nodes)-1):
            c=P[:,(3*j+2)%len(P)]
            pos,du=f.apply(c,d[3]);ii=int(np.linalg.norm(du,axis=(1,2)).argmax())
            direction=np.array([.6,-.8]);step=2**-19
            def test(sign):
                qq=(sq[ii:ii+1]+sign*step*direction)%1.
                data=pp.raw(qq);ff=feature(data,qq,body,cut,cover)
                return ff.apply(c,data[3])[0][0]
            fd=(test(1)-test(-1))/(2*step);exact=direction@du[ii]
            derivative_error=float(np.linalg.norm(fd-exact)/max(1.,np.linalg.norm(exact)))
            if derivative_error>5.e-5:raise ArithmeticError(('protected-cut spherical differential',derivative_error))
        rec.append(dict(time=float(t),world_differential_error=derivative_error,cut_energy_quadrature_difference=float(np.max(abs(cover[1]-more[1]))),
                        unconstrained_support_fraction=float(np.mean(abs(f.m)>.01)),sylvester_rows=len(sheet),
                        area_projector_residual=float(np.max(abs(area@P))),programs=codes))
        fields.append(bank)
    control=np.asarray(fields).swapaxes(0,1);trials=[np.zeros_like(control[0])];keys=[[-1,0]]
    for j,f in enumerate(control):
        for k in (1,2,4,8,16):
            a=np.rint(f/k).astype(np.int64)
            if not any(np.array_equal(a,y) for y in trials):trials.append(a);keys.append([j,k])
    trials=np.asarray(trials)
    np.savez_compressed(out/PAR,source=ID,denominator=DEN,controls=control,trial_keys=keys,knots=nodes,
                        cut_axis=cut.axis,cut_offset=cut.offset,cut_intervals=cut.intervals)
    S=dict(finished=False,source=ID,source_zip=ZIP,previous_choice=body.pick,common_support_sheet_cut=cut_stats,
           cut=[cut.axis,cut.offset],programs=rec,keys=keys,endpoint=m.parent_witness);save=lambda:(out/OUT).write_text(json.dumps(S));save()
    def price(times,qindex,qgeo,shape,trial_ids,law=False):
        peaks=np.zeros((len(trials),4));contacts=np.zeros((len(trials),3));orient=np.ones(len(trials))
        laws={k:[] for k in trial_ids};idx=np.asarray(qindex,dtype=int);w0=W.W[idx]
        w1=np.linalg.inv(np.linalg.cholesky(own(W.q[idx])));B=base.model.reg.Basis(qgeo,*base.model.reg.SH,2)
        qa=base.model.fit.points(shape);A=base.model.reg.Basis(qa,*base.model.reg.SH,2)
        largest=0.
        for j,t in enumerate(times):
            pp=Phase(body,t,shape)
            cover=cut.bounds(pp.old.raw,12)
            if j in (0,len(times)//2,len(times)-1):
                higher=cut.bounds(pp.old.raw,24);largest=max(largest,float(max(abs(higher[1]-cover[1]))))
            a=pp.raw(qa,A);fa=feature(a,qa,body,cut,cover);P,_=fa.area_projection(a[1],a[3])
            X=pp.raw(qgeo,B);gx=feature(X,qgeo,body,cut,cover)
            q,Y=pp.registered(W.q[idx]);fy=feature(Y,q,body,cut,cover);cache={}
            for k in trial_ids:
                coeff=base.model.op.interpolate(t,nodes,trials[k])/DEN
                key=coeff.tobytes()
                if key not in cache:
                    h=P@coeff
                    x,T,n,dn=earlier.update_surface(X,gx,h)
                    Q=earlier.update_surface(Y,fy,h)[1]
                    v=np.r_[base.model.core.spectrum(w0@Q),base.model.core.spectrum(w1@Q)]
                    g=pair.geometry(x,T,n,dn,radius)
                    o=np.min((np.cross(T[:,0],T[:,1])*n).sum(1)/np.linalg.norm(np.cross(X[1][:,0],X[1][:,1]),axis=1))
                    if law:
                        A1=earlier.update_surface(a,fa,h)[1]
                        ll=physical_laws(A1,None,shape).tolist()
                    else:ll=None
                    cache[key]=(v,g,float(o),ll)
                v,g,oo,ll=cache[key];peaks[k]=np.maximum(peaks[k],v);contacts[k]=np.maximum(contacts[k],g)
                orient[k]=min(orient[k],oo)
                if law:laws[k].append(ll)
            if not law and len(times)>450 and (j+1)%60==0:S.update(full_progress=[j+1,len(times),peaks.tolist(),contacts.tolist()]);save()
        return peaks,contacts,orient,laws,largest
    source_time=W.M.ts
    coarse=np.unique(np.r_[nodes,source_time[::9],(nodes[1:]+nodes[:-1])/2,(np.arange(43)+.589)/43])
    a,g,o,_,e=price(coarse,ids,base.model.fit.points((29,33)),(33,37),range(len(trials)))
    eligible=[i for i in range(1,len(trials)) if o[i]>0 and max(g[i])<1.009]
    ranks=[sorted(eligible,key=lambda i:max(a[i,2*k:2*k+2])) for k in (0,1)]
    fine=list(dict.fromkeys([0]+[v[j] for j in range(3) for v in ranks if j<len(v)]))
    S.update(coarse=dict(times=len(coarse),spectrum=a.tolist(),geometry=g.tolist(),cut_order_comparison=e),full=fine);save()
    times=np.unique(np.r_[nodes,source_time,(source_time[1:]+source_time[:-1])[::2]/2,W.view['geometry_times'][::2],
                           W.view['price_times'][::3],(np.arange(113)+.621)/113])
    ac,gc,oc,_,e=price(times,np.arange(len(W.q)),W.gf.x,(51,57),fine)
    feasible=[i for i in fine if i and oc[i]>0 and max(gc[i])<1.]
    ranks=[sorted((i for i in feasible if max(ac[i,2*k:2*k+2])<max(ac[0,2*k:2*k+2])-1.e-9),
                  key=lambda i:max(ac[i,2*k:2*k+2])) for k in (0,1)]
    selection=[v[0] if v else None for v in ranks]
    best_repair=min(feasible,key=lambda i:max(gc[i]),default=None)
    sample=list(dict.fromkeys([0]+[v for v in [*selection,best_repair] if v is not None]))
    times_law=np.unique(np.r_[nodes,source_time[::7],source_time[315],source_time[-1],(np.arange(59)+.713)/59])
    _,_,_,ll,_=price(times_law,ids[::8],base.model.fit.points((19,23)),(41,47),sample,True)
    laws={k:dict(ranges=np.ptp(v,axis=0).tolist(),terminal=(np.array(v[-1])-v[0]).tolist(),
                 at315=(np.array(v[np.searchsorted(times_law,source_time[315])])-v[0]).tolist()) for k,v in ll.items() if k in sample}
    S.update(finished=True,grids=[[len(times),len(W.q),len(W.gf.x)],[len(times_law),41,47]],
             spectrum=ac.tolist(),geometry=gc.tolist(),orientation=oc.tolist(),selection=selection,
             best_complete_geometry=best_repair,laws=laws,full_cut_order_difference=e);save()
    print('material-signed physical Gauss support on the returned torus',body.pick,cut.axis,cut.offset,len(times),selection,
          [(k,ac[k].tolist(),gc[k].tolist(),laws[k]) for k in sample],flush=True)

if __name__=='__main__':main()
