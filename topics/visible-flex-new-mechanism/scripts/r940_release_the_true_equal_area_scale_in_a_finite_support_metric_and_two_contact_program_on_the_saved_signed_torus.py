"""Release the true area scale on the selected signed-support torus while preserving the initial shape and signed terminal witnesses."""
from pathlib import Path
import json
import numpy as np
import normalized_gauss_support_metric_and_contact_windows as cones
import mixed_support_separation_on_rear_and_front_rolling_centers as separation
import fit_signed_gauss_supports_on_actual_separated_material_regions_and_price_both_complete_torus_metrics as old
from returned_signed_support_torus_before_area_scale_release import ID,ZIP

parent=old.earlier
base=old.base
pair=old.pair
DEN=old.DEN
OUT='actual_area_scaled_signed_spherical_supports_on_the_closed_bour_quarter.json'
PAR='area_scaled_spherical_supports_with_protected_terminal_landmarks.npz'


class Body(old.Body):
    def __init__(self,p):
        prior,prior_zip=old.ID,old.ZIP
        try:
            old.ID,old.ZIP=ID,ZIP
            super().__init__(p)
        finally:old.ID,old.ZIP=prior,prior_zip
        rec=json.loads((p/old.OUT).read_text())
        if not rec['finished'] or (rec['source'],rec['source_zip'])!=(prior,prior_zip):
            raise ValueError('signed support world has another parent')
        self.old_choice=next((v for v in rec['selection'] if v is not None),0)
        with np.load(p/old.PAR,allow_pickle=False) as data:
            if int(data['source'])!=prior or int(data['denominator'])!=DEN or not np.array_equal(data['knots'],self.knots):
                raise ValueError('different earlier signed torus coefficients')
            j,k=data['trial_keys'][self.old_choice]
            if [int(j),int(k)]!=rec['keys'][self.old_choice]:raise ValueError('different signed trial key')
            fields=data['controls'];self.signed=np.zeros_like(fields[0]) if j<0 else np.rint(fields[j]/k).astype(np.int64)
            self.cut=old.cutlib.Cut(int(data['cut_axis']),float(data['cut_offset']),int(data['cut_intervals']))


class SheetPair:
    """Smooth common and opposite supports vanish near the actual material cuts."""
    def __init__(self,feature,sign):
        self.base=feature;self.sign=sign;self.k=len(feature.degree)

    def apply(self,c,dn):
        a,A=self.base.apply(c[:self.k],dn)
        if np.any(c[self.k:]):
            b,B=self.base.apply(c[self.k:],dn);a=a+self.sign[:,None]*b;A=A+self.sign[:,None,None]*B
        return a,A

    def columns(self,dn,P):
        xx,ttu=self.base.columns(dn,np.eye(self.k))
        x=np.concatenate((xx,xx*self.sign[None,:,None]))
        v=np.concatenate((ttu,ttu*self.sign[None,:,None,None]))
        return np.einsum('kl,kni->lni',P,x),np.einsum('kl,knij->lnij',P,v)

    def area(self,T,n,dn):
        k=self.k;f=self.base
        _,row=f.area_projection(T,dn)
        G=T@T.swapaxes(1,2);b=-T@dn.swapaxes(1,2)
        J=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
        H=np.trace(np.linalg.solve(G,b),axis1=1,axis2=2)
        other=-(J*H*f.m*self.sign)@f.value/len(T)
        # On an oriented closed torus both diagonal blocks integrate to zero by the Gauss degree.
        # The remaining cross term is the polarization of the signed tangent area.
        _,V=f.columns(dn,np.eye(k));left=V[:,:,0].reshape(k,-1)
        right=(np.cross(V[:,:,1],n[None])*self.sign[None,:,None]).reshape(k,-1)
        a=(left@right.T)/(len(T)*J.mean());a=(a+a.T)/2
        B=np.zeros((2*k,2*k));B[:k,k:]=a;B[k:,:k]=a.T
        return np.r_[row,other]/J.mean(),B


class Phase(old.Phase):
    def __init__(self,body,t,sh,order=12):
        super().__init__(body,t,sh)
        self.signed=None
        self.cover=body.cut.bounds(self.old.raw,order)
        coeff=base.model.op.interpolate(t,body.knots,body.signed)/DEN
        if np.any(coeff):
            qa=base.model.fit.points(sh);d=super().raw(qa)
            F=self.features(d,qa);P,_=F.area_projection(d[1],d[3])
            self.signed=P@coeff

    def features(self,d,q):
        return old.feature(d,q,self.body,self.body.cut,self.cover)

    def raw(self,q,B=None):
        d=super().raw(q,B)
        if self.signed is None:return d
        return parent.update_surface(d,self.features(d,q),self.signed)

    def mixed(self,d,q):
        return SheetPair(self.features(d,q),self.body.cut.signs(q))

    def geometry(self,sh):
        qa=base.model.fit.points(sh);d=self.raw(qa)
        f=self.mixed(d,qa);row,B=f.area(d[1],d[2],d[3]);k=f.k
        # The terminal raw field lies in the opposite-support linear area kernel.
        P=np.zeros((2*k,2*k));P[:k,:k]=f.base.area_projection(d[1],d[3])[0]
        beta=4*self.t*(1-self.t);P=P+beta*(np.eye(len(row))-P)
        return qa,d,f,P,row,B


def normalized(d,feature,h,factor):
    X,T,n,dn=parent.update_surface(d,feature,h)
    return factor*X,factor*T,n,dn


def prepare(ph,shape,W,ids,wh,wo,own_law,radius):
    qa,d,F,P,area,B=ph.geometry(shape);q,y=ph.registered(W.q[ids]);w=ph.mixed(y,q)
    U,V=F.columns(d[3],P);_,delta=w.columns(y[3],P)
    strength=np.maximum(1.,np.linalg.norm(V,axis=(2,3)).max(axis=1)/4)
    U/=strength[:,None,None];V/=strength[:,None,None,None];delta/=strength[:,None,None,None]
    P=P/strength[None];ar=area@P;scale=cones.Scale(ar,P.T@B@P)
    geom=cones.Geometry(*d,U,V,radius,scale)
    # The physical Hodge/affinity stress sees the derivative of the area normalization too.
    flow=V-.5*ar[:,None,None,None]*d[1]
    gf,jac=old.physical_laws(d[1],flow,shape);laws=list(zip(jac,gf-own_law))
    trial=[];rec=[]
    for W0,trust,mixed in ((wh,.002,False),(wh,.004,True),(wo,.002,False),(wo,.004,True)):
        # The alternate restricted solve uses only the original single-signed family.
        if mixed:
            live=np.arange(len(ar));g=geom;law=laws;sl=scale
        else:
            live=np.arange(F.k);sl=cones.Scale(ar[live]);g=cones.Geometry(*d,U[live],V[live],radius,sl)
            law=[(r[live],v) for r,v in laws]
        metric=cones.Metric(y[1],delta[live],W0,sl);xx,s=cones.search(metric,g,law,trust)
        x=np.zeros(len(ar));x[live]=xx
        trial.append(np.rint(DEN*x/strength).astype(np.int64) if ph.t>0 else np.zeros(len(x),np.int64));rec.append(s)
    # Compare the actual map, both target spectral matrices and curved-contact derivatives.
    test=np.sin(np.arange(len(strength))+.392)/max(1.,len(strength));dh=P@test
    eps=2**-15
    def point(sign):
        u=sign*eps
        return normalized(d,F,u*dh,1/np.sqrt(scale.value(u*test)))[1]
    fd=(point(1)-point(-1))/(2*eps)
    true=np.einsum('k,knij->nij',test,flow)
    err=float(np.max(abs(fd-true))/max(1.,np.max(abs(true))))
    if err>2e-7:raise ArithmeticError(('area-normalized Gauss differential',err))
    return trial,dict(time=ph.t,finite_programs=rec,relative_area_cross_norm=float(np.linalg.norm(B,2)),normalized_difference_error=err,area_column=float(max(abs(ar))))


def main():
    parent.ctx.prec=180;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    b=Body(p);m=b.movie;W=m.W;kn=b.knots
    if np.any(b.coeff[0]) or np.any(b.signed[0]):raise ArithmeticError('the current initial induced tensor changed')
    init=Phase(b,0.,(43,47));own=lambda q:parent.frozen(init.old,q)
    law0=old.physical_laws(init.raw(base.model.fit.points((33,37)))[1],None,(33,37))
    idx=np.arange(len(W.q))[::4];wh=W.W[idx];wo=np.linalg.inv(np.linalg.cholesky(own(W.q[idx])))
    radius=np.nextafter(float((parent.arb(m.parent_witness['D'])/10).upper()),np.inf)
    controls=[];steps=[]
    for t in kn:
        ph=Phase(b,t,(33,37),12);v,rec=prepare(ph,(33,37),W,idx,wh,wo,law0,radius)
        controls.append(v);steps.append(rec)
    controls=np.asarray(controls).swapaxes(0,1)
    trials=[np.zeros_like(controls[0])];keys=[[-1,0]]
    for j,v in enumerate(controls):
        for k in (1,2,4,8,16):
            x=np.rint(v/k).astype(np.int64)
            if not any(np.array_equal(x,z) for z in trials):trials.append(x);keys.append([j,k])
    S=dict(finished=False,source=ID,zip=ZIP,earlier_trial=b.pick,signed_trial=b.old_choice,steps=steps,keys=keys,
           parent_endpoint=m.parent_witness)
    def save(): (out/OUT).write_text(json.dumps(S))
    np.savez_compressed(out/PAR,source=ID,knots=kn,denominator=DEN,controls=controls,keys=keys);save()
    def price(schedule,ids,qgeom,shape,sel,law=False):
        peaks=np.zeros((len(trials),4));contacts=np.zeros((len(trials),3))
        orient=np.ones(len(trials));scales=np.tile([1.,1.],(len(trials),1));laws={k:[] for k in sel}
        B=base.model.reg.Basis(qgeom,*base.model.reg.SH,2)
        w0=W.W[ids];w1=np.linalg.inv(np.linalg.cholesky(own(W.q[ids])))
        for i,t in enumerate(schedule):
            ph=Phase(b,t,shape,16);q,d,ff,P,area,Barea=ph.geometry(shape)
            z,w=ph.registered(W.q[ids]);fw=ph.mixed(w,z);g=ph.raw(qgeom,B);fg=ph.mixed(g,qgeom)
            den=np.linalg.norm(np.cross(g[1][:,0],g[1][:,1]),axis=1);cache={}
            for k in sel:
                raw=base.model.op.interpolate(t,kn,trials[k])/DEN;key=raw.tobytes()
                if key not in cache:
                    h=P@raw;c=area@h+h@Barea@h
                    if c<=-1:raise ArithmeticError('negative normalized signed area')
                    scale=1/np.sqrt(1+c)
                    X,T,n,dn=normalized(g,fg,h,scale);_,Y,_,_=normalized(w,fw,h,scale)
                    vals=np.r_[base.model.core.spectrum(w0@Y),base.model.core.spectrum(w1@Y)]
                    geo=pair.geometry(X,T,n,dn,radius)
                    o=np.min(np.sum(np.cross(T[:,0],T[:,1])*n,axis=1)/den)
                    if law:
                        Z=normalized(d,ff,h,scale)[1];ll=old.physical_laws(Z,None,shape).tolist()
                        ja=np.linalg.norm(np.cross(d[1][:,0],d[1][:,1]),axis=1).mean()
                        jz=np.linalg.norm(np.cross(Z[:,0],Z[:,1]),axis=1).mean()
                        ll.append(float(jz/ja-1.))
                    else:ll=None
                    cache[key]=(vals,geo,o,scale,ll)
                v,gc,og,s,ll=cache[key];peaks[k]=np.maximum(peaks[k],v);contacts[k]=np.maximum(contacts[k],gc)
                orient[k]=min(orient[k],og);scales[k,0]=min(scales[k,0],s);scales[k,1]=max(scales[k,1],s)
                if law:laws[k].append(ll)
            if len(schedule)>600 and (i+1)%75==0:S.update(progress=[i+1,len(schedule),peaks.tolist(),contacts.tolist()]);save()
        return peaks,contacts,orient,scales,laws
    ts=W.M.ts;ct=np.unique(np.r_[kn,ts[::9],(kn[1:]+kn[:-1])/2,(np.arange(43)+.621)/43])
    pro,con,ori,sc,_=price(ct,idx,base.model.fit.points((29,33)),(33,37),range(len(trials)))
    ok=[k for k in range(1,len(trials)) if ori[k]>0 and max(con[k])<1.008]
    rank=lambda a,c,j:sorted(c,key=lambda k:max(a[k,2*j:2*j+2]))
    fine=list(dict.fromkeys([0,*rank(pro,ok,0)[:3],*rank(pro,ok,1)[:3]]))
    S.update(coarse=len(ct),candidate_count=len(trials),fine=fine,coarse_spectra=pro.tolist(),coarse_geometry=con.tolist());save()
    fine_t=np.unique(np.r_[kn,ts,(ts[1:]+ts[:-1])[::2]/2,W.view['price_times'][::3],W.view['geometry_times'][::2],
                           (np.arange(121)+.739)/121])
    h,g,o,sc,_=price(fine_t,np.arange(len(W.q)),W.gf.x,(51,57),fine)
    ok=[k for k in fine if k and o[k]>0 and max(g[k])<1.]
    select=[next((k for k in rank(h,ok,j) if max(h[k,2*j:2*j+2])<max(h[0,2*j:2*j+2])-1.e-9),None) for j in (0,1)]
    used=list(dict.fromkeys([0]+[k for k in select if k is not None]))
    ht=np.unique(np.r_[kn,ts[::7],ts[315],ts[-1],(np.arange(63)+.517)/63])
    _,_,_,_,lv=price(ht,idx[::8],base.model.fit.points((17,23)),(45,49),used,True)
    # All mixed material pairs on the original separated-body stations, including pairs outside the search tube by a global support bound.
    # This is a finite diagnostic for a conditional transfer whose requested old full reach is still open.
    tested=list(dict.fromkeys([*used,*(rank(h,[k for k in fine if k],0)[:1])]))
    cross={k:[] for k in tested}
    for t in np.unique(np.r_[kn,ts[315]]):
        ph=Phase(b,t,(51,57),16);_,_,_,P,_,_=ph.geometry((51,57))
        X,_,n,_=ph.raw(W.gf.x,W.gf);num=len(b.axes)
        for k in tested:
            hcoef=P@(base.model.op.interpolate(t,kn,trials[k])/DEN)
            state=separation.mixed_window(W.gf.x,X,n,b,ph.cover,hcoef[:num],radius)
            cross[k].append(dict(time=float(t),**state))
    S['old_center_mixed_region_windows']=cross
    S.update(finished=True,grids=[len(fine_t),len(W.q),len(W.gf.x),len(ht)],selection=select,metric=h.tolist(),geometry=g.tolist(),
             orientation=o.tolist(),scale=sc.tolist(),laws={k:dict(range=np.ptp(np.array(v)[:,:-1],axis=0).tolist(),terminal=(np.array(v[-1])[:-1]-v[0][:-1]).tolist(),
                                                           max_area_quadrature_gap=float(np.abs(np.array(v)[:,-1]).max()))
                                                        for k,v in lv.items()})
    save();print('area-scaled signed Gauss torus',b.pick,b.old_choice,S['grids'],select,
                 [(k,h[k].tolist(),g[k].tolist(),sc[k].tolist(),S['laws'][k]) for k in used],flush=True)

if __name__=='__main__':main()
