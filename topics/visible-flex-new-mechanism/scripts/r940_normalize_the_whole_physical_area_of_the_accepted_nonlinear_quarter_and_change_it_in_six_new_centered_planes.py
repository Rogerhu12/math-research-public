"""Change the retained nonconformal quarter torus with one exact common total area."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from flint import arb,ctx
import change_the_physical_quarter_by_bounded_quadratic_jets as prev
import enclose_the_periods_and_unmarked_affinity_on_the_genuinely_changed_quarter_movie as integration
import area_normalized_centered_physical_world_fields as local
from integration_of_the_real_bounded_quarter_before_area_normalization import ID,ZIP,PRIOR,PRIOR_ZIP

core=prev.core;fit=prev.fit;op=prev.op;reg=prev.reg;old_features=core.features
DEN=prev.DEN
OUT='the_true_equiareally_normalized_quarter_and_its_new_active_physical_world_directions.json'
PAR='retained_centered_world_fields_with_a_single_exact_total_area_on_the_physical_quarter.npz'


class Body:
    def __init__(self,p):
        pre=prev.ID,prev.ZIP
        try:
            prev.ID,prev.ZIP=ID,ZIP
            self.base=prev.Movie(p)
        finally:prev.ID,prev.ZIP=pre
        self.W=self.base.W;W=self.W
        coeff=json.loads((p/prev.OUT).read_text());actual=json.loads((p/integration.OUT).read_text())
        if not actual['finished'] or (actual['source'],actual['source_zip'])!=(PRIOR,PRIOR_ZIP):raise ArithmeticError('different primal/adjoint parent')
        if not coeff['finished'] or coeff['selected'] is None or actual['selection']['bounded_shape']!=coeff['selected']:raise ArithmeticError('different actual physical world')
        with np.load(p/prev.PAR,allow_pickle=False) as z:
            if str(z['base_world'])!=W.hash or str(z['target'])!=W.view['reference_sha'] or not np.array_equal(z['old_affine'],W.old) or not np.array_equal(z['knots'],W.nodes):raise ArithmeticError('physical tangent field mismatch')
            self.coeff=z['fields'].copy();self.axes=z['axes'].copy()
        if not np.array_equal(self.axes,core.AXES):raise ArithmeticError('unexpected old bounded world axes')
        self.old=local.Fields(self.axes,np.zeros(len(self.axes),int));self.prices=coeff['trials'][coeff['selected']]
        self.areas=[arb(actual['sections'][str(k)]['area']) for k in (0,len(W.M.ts)-1)]
        self.sref=Fraction(round(self.base.frame(0.)[3]*2**32),2**32)
        self.A=float(self.sref)**2*float(self.areas[0]);self.h={}
        self.endpoint=self.base.endpoint

    def frame(self,t):
        return self.base.frame(t),op.interpolate(t,self.W.nodes,self.coeff)/DEN

    def change(self,F,c):
        return F+old_features(F)@c

    def registered(self,t,st,q,wh):
        f,c=st
        F,J=self.base.registered(t,f,q,wh);return self.change(F,c),J

    def raw(self,st,B):
        f,c=st;return self.change(self.base.raw(f,B),c)

    def standard(self,st,shape):
        if shape not in self.h:self.h[shape]=reg.Basis(fit.points(shape),*reg.SH,1)
        return self.raw(st,self.h[shape])

    def scale(self,T):
        area=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=-1).mean()
        if not area>0:raise ArithmeticError('degenerate complete area')
        return float(np.sqrt(self.A/area))

    def witness(self,bank,field):
        return local.directed_endpoints(bank,field,DEN,self.old,self.coeff,self.endpoint,self.W.ep,self.areas,self.sref)


def select(d):
    W=d.W;ids=np.arange(len(W.q))[::4];xx=[];u=[];values=[]
    for t in np.unique(np.r_[W.nodes,W.M.ts[::11],W.M.ts[-1]]):
        st=d.frame(t);F,J=d.registered(t,st,W.q[ids],W.W[ids]);s=d.scale(d.standard(st,(25,29))[:,1:3])
        T=s*(J@F[:,1:3]);ev,v=np.linalg.eigh(T@T.swapaxes(1,2))
        for k,sign in ((0,-1),(1,1)):
            val=sign*(ev[:,k]-1);a=np.argsort(val)[-12:]
            xx.extend(F[a,0]);u.extend(np.einsum('ni,nij->nj',v[a,:,k],T[a]));values.extend(np.maximum(1e-9,val[a]))
    return local.Fields(*local.select_planes((np.array(xx),np.array(u),np.array(values))))


def run():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    d=Body(p);W=d.W;nodes=W.nodes;ts=W.M.ts
    bank=select(d);core.features=bank.features
    zero=np.zeros_like(d.coeff);witness=d.witness(bank,zero)
    radius=lambda m:np.nextafter(float((arb(m['D'])/10).upper()),np.inf)
    if not witness['valid']:raise ArithmeticError(('equiareal baseline endpoints',witness))
    r=radius(witness);shape=(31,35);area_work=(45,51);area_fine=(63,71)
    S=dict(finished=False,parent=ID,source=PRIOR,source_zip=PRIOR_ZIP,old_world=W.hash,target=W.view['reference_sha'],
        initial_scale=[d.sref.numerator,d.sref.denominator],parent_raw_areas=list(map(str,d.areas)),
        axes=bank.axes.tolist(),offsets_eighths=bank.centers.tolist(),normalized_parent=witness,
        derivative_checks=[],programs=[],trials=[],selected=None,best_complete_metric=None)
    save=lambda:fit.report(o,OUT,S)
    save();data=[];work=np.unique(np.r_[nodes,ts[::5],ts[-1],ts[315],W.view['price_times'][::9]])
    for j,t in enumerate(work):
        st=d.frame(t);F,J=d.registered(t,st,W.q,W.W);G=d.raw(st,W.g0);H=d.standard(st,shape)
        A=d.standard(st,area_work);scale=d.scale(A[:,1:3])
        law,R=core.laws(H,scale,shape,True)
        AT=A[:,1:3];DA=bank.features(A)[:,1:3];meas=np.linalg.norm(np.cross(AT[:,0],AT[:,1]),axis=1)
        tangent=np.linalg.solve(AT@AT.swapaxes(1,2),AT)
        grad=np.einsum('p,pia,pik->ka',meas,tangent,DA,optimize=True).reshape(-1)/meas.sum()
        law[3]=np.log(d.A);R[3]=0
        support=[] if j in (0,len(work)//2,len(work)-1) else None
        rawmetric=core.metric_rows(F,J,scale,13);rawcontact=core.geometry_rows(G,scale,r,9,support)
        metric,contact=local.normalized_derivatives(rawmetric,rawcontact,grad)
        if support is not None:
            c=np.sin(.719*np.arange(core.DIM)+.58).reshape(core.NF,3);h=2**-17
            scales=[d.scale(AT+v*(DA@c)) for v in (-h,h)]
            ds=(np.log(scales[1])-np.log(scales[0]))/(2*h)
            GF=bank.features(G)@c
            z=[core.frozen_contact_values(G+v*GF,sc,r,support) for v,sc in zip((-h,h),scales)]
            fdc=(z[1]-z[0])/(2*h);pred=np.concatenate([a@c.ravel() for a,b in contact])
            date=float(abs(ds+.5*grad@c.ravel()));err=float(np.max(abs(fdc-pred)/(1+abs(fdc))))
            if max(date,err)>4.e-5:raise ArithmeticError(('normalized physical contact response',date,err))
            S['derivative_checks'].append([float(t),date,err]);save()
        data.append((float(t),metric,law,R,contact))
    fields=[]
    for tr,w,freeze in [(1/256,[.018,.015,.026,.003],False),(1/128,[.035,.023,.085,.006],True),
                        (1/64,[.022,.018,.042,.003],False),(1/32,[.047,.03,.10,.002],False)]:
        c,meta=prev.program(data,nodes,tr,w,freeze);S['programs'].append(meta)
        if c is not None and np.any(c):fields.append((len(S['programs'])-1,c))
    if fields:np.savez_compressed(o/'actual_unnormalized_increment_bank_before_exact_equiareal_rescaling.npz',
        fields=np.stack([v for _,v in fields]),number=[k for k,v in fields],knots=nodes,axes=bank.axes,offsets_eighths=bank.centers,denominator=DEN)
    allc=[zero/DEN];marks=[witness];keys=[None];seen={zero.tobytes()}
    for k,c in fields:
        for div in (1,2,4,8,16,32,64):
            x=np.rint(c/div).astype(np.int64);key=x.tobytes()
            if key in seen:continue
            seen.add(key);m=d.witness(bank,x);S['trials'].append(dict(program=k,divisor=div,marks=m))
            if m['valid']:allc.append(x/DEN);marks.append(m);keys.append(len(S['trials'])-1)
    save()
    fine=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,W.view['price_times'],W.view['geometry_times'],
        (np.arange(151)+.296)/151,(np.arange(209)+.741)/209,(np.arange(127)+.109)/127])
    geo=np.unique(np.r_[ts,W.view['geometry_times'],(np.arange(149)+.387)/149,(np.arange(127)+.521)/127])
    lawtimes=np.unique(np.r_[ts[::4],ts[-1],ts[315],(np.arange(79)+.19)/79,(np.arange(43)+.671)/43])
    lower=np.zeros((len(allc),2));charge=np.zeros((len(allc),3))
    def scales(T,B,c):return d.scale(T+B@c)
    # A full independent baseline establishes the screening cutoff on this exact set.
    allidx=np.arange(len(W.q))
    for j,t in enumerate(fine):
        st=d.frame(t);F,J=d.registered(t,st,W.q,W.W)
        sc=d.scale(d.standard(st,area_fine)[:,1:3]);lower[0]=np.maximum(lower[0],core.spectrum(sc*(J@F[:,1:3])))
    limit=max(lower[0]);pool=set(range(1,len(allc)));S['fixed_normalized_baseline']=lower[0].tolist();save()
    for sched,idx in [(fine[::7],allidx[::5]),(fine,allidx)]:
        for j,t in enumerate(sched):
            if not pool:break
            st=d.frame(t);A=d.standard(st,area_fine);AT=A[:,1:3];BP=bank.features(A)[:,1:3]
            F,J=d.registered(t,st,W.q[idx],W.W[idx]);T=J@F[:,1:3];P=J@bank.features(F)[:,1:3]
            for i in list(pool):
                c=op.interpolate(t,nodes,allc[i]);sc=scales(AT,BP,c);v=core.spectrum(sc*(T+P@c))
                lower[i]=np.maximum(lower[i],v)
                if max(lower[i])>=limit-1e-10:pool.remove(i)
            if (j+1)%180==0:S['spectrum_progress']=[j+1,len(sched),len(pool)];save()
    full=set(pool)
    for i in range(1,len(allc)):S['trials'][keys[i]].update(spectrum=lower[i].tolist(),all_metric=i in full)
    pool.add(0);rads=[radius(m) for m in marks];quad=np.zeros(len(allc))
    for t in geo:
        st=d.frame(t);A=d.standard(st,area_fine);B=bank.features(A)[:,1:3];F=d.raw(st,W.gf);P=bank.features(F)
        for i in list(pool):
            c=op.interpolate(t,nodes,allc[i]);sc=scales(A[:,1:3],B,c)
            v=prev.aff.contact_price(sc*(F+P@c),rads[i]);charge[i]=np.maximum(charge[i],v)
            if i and max(charge[i])>=1:pool.remove(i)
    S['baseline_contacts']=charge[0].tolist();S['grids']=[len(fine),len(W.q),len(geo),len(W.gf.x),len(lawtimes),*area_fine];save()
    law={i:[] for i in pool}
    for t in lawtimes:
        st=d.frame(t);A=d.standard(st,area_fine);P=bank.features(A)[:,1:3];H=d.standard(st,(43,47));Q=bank.features(H)
        for i in pool:
            c=op.interpolate(t,nodes,allc[i]);sc=scales(A[:,1:3],P,c);F=H+Q@c
            y=core.laws(F,sc,(43,47));law[i].append(y[:3]);quad[i]=max(quad[i],abs(np.exp(y[3])/d.A-1))
    def ranges(H):
        a=np.asarray(H);return dict(ranges=np.ptp(a,axis=0).tolist(),endpoint=(a[-1]-a[0]).tolist(),
                                   signature315=(a[np.searchsorted(lawtimes,ts[315])]-a[0]).tolist())
    old=ranges(law[0]);S['baseline_intrinsic']=old;S['area_rule_relative_difference']=quad.tolist()
    best=limit;best_metric=limit
    for i in sorted(full,key=lambda i:max(lower[i]),reverse=True):
        row=S['trials'][keys[i]];row.update(contact=charge[i].tolist(),all_geometry=i in pool)
        if i not in pool:continue
        h=ranges(law[i]);row['intrinsic']=h;score=max(lower[i])
        if score<best_metric:S['best_complete_metric']=keys[i];best_metric=score
        if score>=best or abs(h['endpoint'][2])>=abs(old['endpoint'][2]) or max(abs(np.array(h['signature315'][:2])))>=max(abs(np.array(old['signature315'][:2]))):continue
        best=score;S['selected']=keys[i]
        np.savez_compressed(o/PAR,fields=np.rint(allc[i]*DEN).astype(np.int64),old_fields=d.coeff,axes=bank.axes,offsets_eighths=bank.centers,
            knots=nodes,denominator=DEN,parent=ID,prior=PRIOR,target=W.view['reference_sha'],initial_scale=[d.sref.numerator,d.sref.denominator])
    S['finished']=True;save()
    j=S['selected'];print('true exact-area normalization and second physical spatial field',S['grids'],S['normalized_parent'],lower[0].tolist(),charge[0].tolist(),
        old,'selected',j,None if j is None else S['trials'][j],'best full metric',S['best_complete_metric'],flush=True)


if __name__=='__main__':run()
