"""Pay the measured forty-character endpoint deficit on the retained coupled torus and test the whole corrected path."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from canonical_joint_normal import Station,SH,B,K,at_coeff,material,moment,report,FREQUENCIES
from canonical_family import CanonicalWorld
from canonical_geometry_rays import GeometryConstraints
from return_jets import Retract,invariants
from shared_covector import signed
from scaled_waves import unit_hodge,scale_at
from strip_minimax import price as character_price
from complete_primal import price_all
import simultaneous_material as mat
import geometry as E


def eye(z):
    return np.broadcast_to(np.eye(2),(len(z),2,2))


class Saved:
    def __init__(self,p):
        self.step=1/16
        self.world=CanonicalWorld(p,'three-corrections-and-time-windows')
        self.cap=self.world.lam*self.world.cap
        data=json.loads((p/'canonical-normal-response-physical-fields-and-complete-held-tensors.json').read_text())
        self.rows=data['held'];model=data['model']
        if model['start_material']!='canonical_identity' or model['physical_columns']!=255:
            raise ArithmeticError('the physical and material starting model changed')
        self.ind=next(j for j,r in enumerate(self.rows) if r['step']==self.step)
        trial=np.load(p/f'canonical-true-normal-world-candidate-{self.ind}.npz')
        self.time,self.sites,self.target=trial['time'],trial['sites'],trial['target']
        other=np.load(p/'actual-continuous-canonical-torus-world-increment.npz')
        self.ts,self.coeff,self.charts=other['time'],other['coeff'],other['material']
        s=np.load(p/'canonical-normal-density-physical-shape-directions.npz')
        e=np.load(p/'complete-simultaneous-density-normal-world-steps.npz')
        self.direction=np.concatenate([s['cartesian'],np.moveaxis(e['coeff'],0,1)/.035],axis=1)
        if not np.array_equal(self.ts,s['time']) or not np.array_equal(self.ts,e['time']):
            raise ArithmeticError('the three world interpolants use different times')
        w=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
        self.registered=np.asarray(w['material_sites']);self.measures=w['measures']
        self.idx3=np.array([np.flatnonzero((K==k).all(1)|(K==-np.asarray(k)).all(1))[0] for k in FREQUENCIES])

    def chart(self,t,z):
        return mat.chart(z,eye(z),self.step*at_coeff(t,self.ts,self.charts))


class StationData:
    def __init__(self,model,t,extra=False):
        self.model=model;self.t=t;self.st=Station(model.world,t)
        self.n=len(model.sites);self.check=material((75,87),.353)
        self.hg=material((77,89),0.);self.hshape=(77,89)
        self.m,self.J=model.chart(t,model.sites)
        pts=[self.m,self.check,self.hg]
        if t in (0.,1.):pts+=[model.chart(t,model.registered)[0]]
        self.extra=material((31,37),.279) if extra else np.empty((0,2))
        add,self.extJ=model.chart(t,self.extra) if extra else (self.extra,None)
        if extra:pts=[*pts,add]
        self.z=np.vstack(pts);self.base_coeff=model.step*at_coeff(t,model.ts,model.coeff)
        self.F=model.world.jets(t,self.z);self.eval_basis=E.Basis(self.z,*SH,2)
        self.W=self.st.W;self.work_basis=E.Basis(self.st.Z,*SH,2)
        self.baseWorld=self.F+self.eval_basis.jets(self.base_coeff)
        self.baseWork=self.W+self.work_basis.jets(self.base_coeff)

    def tensors(self,Y):
        v=self.J.swapaxes(1,2)@Y[:self.n,1:3]
        return v@v.swapaxes(1,2)

    def corrected(self,adjust=None):
        if adjust is None:Y0=self.baseWorld;W0=self.baseWork
        else:
            Y0=self.baseWorld+self.eval_basis.jets(adjust)
            W0=self.baseWork+self.work_basis.jets(adjust)
        c,err,its=self.st.op.return_to_target(W0,B,1.)
        return Retract(Y0,B,1.).apply(c),float(np.max(abs(err)))

    def harmonic(self,Y):
        n=self.n+len(self.check)
        _,o=invariants(Y[n:n+len(self.hg)],self.hshape)
        return moment(o),unit_hodge(o.H),float(o.density.mean())

    def geo(self,Y,budget=90):
        return GeometryConstraints(Y[self.n:self.n+len(self.check)],self.model.cap/10,
                                   self.model.cap if self.t==0 else None,budget)

    def marks(self,Y):
        j=self.n+len(self.check)+len(self.hg)
        return Y[j:j+len(self.model.registered),0]

    def more_grams(self,Y):
        V=self.extJ.swapaxes(1,2)@Y[-len(self.extra):,1:3]
        return V@V.swapaxes(1,2)


def active_gram(W,delta,Wref,cap):
    white=np.linalg.inv(np.linalg.cholesky(Wref));W=white@W@white.swapaxes(1,2)
    LL=white@delta@white.swapaxes(1,2)
    e,U=np.linalg.eigh(W);rows=[];bounds=[]
    for sign,k in ((-1.,0),(1.,1)):
        z=sign*(e[:,k]-1);idx=np.flatnonzero(z>cap-.016)
        n=U[idx,:,k]
        rows.extend(sign*np.einsum('pi,hpij,pj->ph',n,LL[:,idx],n))
        bounds.extend(cap-z[idx])
    return rows,bounds


def differentiate(model,stations):
    info=[]
    for j,st in enumerate(stations):
        Y,error=st.corrected();geo=st.geo(Y);m,H,A=st.harmonic(Y)
        marks=st.marks(Y);basis=model.direction[0 if j==0 else -1]
        mp=[];hp=[];gp=[];kp=[];pos=[];dcaps=[]
        for d in basis:
            h=8e-6
            P,ep=st.corrected(h*d);N,en=st.corrected(-h*d);dY=(P-N)/(2*h)
            a,X,_=st.harmonic(P);b,Z,_=st.harmonic(N)
            mp.append((a-b)/(2*h));hp.append((X-Z)/(2*h))
            gp.append((st.tensors(P)-st.tensors(N))/(2*h));kp.append(geo.column(dY[st.n:st.n+len(st.check)]))
            pos.append(st.marks(dY))
        G=st.tensors(Y);gm,gb=active_gram(G,np.array(gp),model.target,
                            model.rows[0]['full_tensor']['pairwise_or_crossing_lower_epsilon']-.00012)
        keep=np.flatnonzero(geo.values>.95)
        info.append(dict(m=m,H=H,A=A,marks=marks,mp=np.array(mp),hp=np.array(hp),pos=np.array(pos),
                         gc=np.asarray(gm).reshape(-1,len(basis)),gb=np.asarray(gb),geo=geo.values[keep],
                         geoj=np.array(kp)[:,keep].T,return_error=error))
        print('differentiate actual retracted endpoint on full independent harmonic mesh',j,len(basis),len(keep),flush=True)
    return info


def rows_and_bounds(data,model,relative_gain):
    one,two=data;k=K;scale=scale_at(k,one['H'],two['H'],0.)
    ans=character_price(k,two['m'],one['m'],scale)
    rot=np.exp(2j*np.pi*k@ans['translation'])
    defects=(rot*two['m']-one['m'])/scale
    ref=model.rows[0]['terminal_full_character'];goal=ref*(1-relative_gain)
    nt=len(one['mp']);n=2*nt+3
    rows=[];bounds=[]
    def add(v,b):rows.append(v);bounds.append(b)
    ds=np.empty((2*nt,len(k)))
    for it in range(2):
        for h in range(nt):
            sign=1e-5;H0,H1=one['H'],two['H']
            d0=data[it]['hp'][h] if it==0 else 0.;d1=data[it]['hp'][h] if it==1 else 0.
            ds[it*nt+h]=(scale_at(k,H0+sign*d0,H1+sign*d1,0.)-scale_at(k,H0-sign*d0,H1-sign*d1,0.))/(2*sign)
    chars=np.vstack([-one['mp'],rot*two['mp']])/scale-defects*ds/scale
    chars=np.vstack([chars,2j*np.pi*rot*two['m']*k.T/scale])
    for i,z in enumerate(defects):
        unit=np.exp(2j*np.pi*np.arange(16)/16)
        if abs(z)>1e-14:unit=np.r_[unit,z/abs(z)]
        for angle in unit:
            add(np.r_[np.real(np.conj(angle)*chars[:,i])/ref,0.],(goal-np.real(np.conj(angle)*z))/ref)
    for j,d in enumerate(data):
        sl=slice(j*nt,(j+1)*nt)
        for line,b in zip(d['gc'],d['gb']):
            v=np.zeros(n);v[sl]=line;add(v,b)
        for line,b in zip(d['geoj'],d['geo']):
            v=np.zeros(n);v[sl]=line;add(v,.99975-b)
    dabs=abs(two['m'])-abs(one['m'])
    originals=np.asarray(model.rows[0]['actual_three_amplitudes'])
    for ii,ik in enumerate(model.idx3):
        sign=np.sign(dabs[ik]);q=[]
        for j,st in enumerate(data):
            val=st['m'][ik];der=st['mp'][:,ik]
            q.extend((1 if j else -1)*np.real(np.conj(val)*der)/max(abs(val),1e-12))
        add(np.r_[sign*np.array(q),0.,0.,0.],originals[ii]-1e-8-abs(dabs[ik]))
    for rec in model.measures:
        ids=np.asarray(rec['labels'],int);w=np.array(rec['weights']);w=w/w.sum()
        X=one['marks'][ids];Y=two['marks'][ids];X=X-w@X;Y=Y-w@Y
        l,_,r=np.linalg.svd((X.T*w)@Y);O=(l*np.array([1,1,rec['sign']*np.linalg.det(l@r)]))@r
        err=Y-X@O;size=np.sqrt(w@(err*err).sum(1));force=(w[:,None]*err)/(size*model.cap)
        d0=np.einsum('pi,hpi->h',-force@O.T,one['pos'][:,ids]);d1=np.einsum('pi,hpi->h',force,two['pos'][:,ids])
        add(np.r_[-d0,-d1,0.,0.,0.],size/model.cap-.30008)
    for i in range(2*nt):
        u=np.zeros(n);u[i]=1.;u[-1]=-1.;add(u,0.)
        u=u.copy();u[i]=-1.;add(u,0.)
    # Minimize the required physical change at the requested nonzero joint gain.
    v=np.zeros(n);v[-1]=1
    sol=linprog(v,A_ub=rows,b_ub=bounds,bounds=[(-.003,.003)]*(2*nt)+[(-.002,.002)]*2+[(0.,.003)],method='highs')
    return sol,ans,goal


def true_endpoints(model,stations,weights):
    new=[];geom=[];m=[];H=[];trace=0.
    for j,st in enumerate(stations):
        vec=np.einsum('h,hxyk->xyk',weights[j],model.direction[0 if j==0 else -1])
        Y,err=st.corrected(vec);o,h,_=st.harmonic(Y);g=st.geo(Y)
        new.append(st.marks(Y));m.append(o);H.append(h)
        geom.append([g.max_curvature,g.full_sampled_chord_upper,max(g.diameter,default=0.)])
        trace=max(trace,err)
    sc=scale_at(K,H[0],H[1],0.)
    ans=character_price(K,m[1],m[0],sc)
    amps=np.abs(abs(m[1])-abs(m[0]))[model.idx3]
    macro=np.array(signed(new[0],new[1],model.measures))/model.cap
    return dict(wave=ans['upper'],wave_lower=ans['lower'],amplitude=amps,signed=macro,
                geometry=geom,maximum_return=trace)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    model=Saved(p);stations=[StationData(model,t) for t in (0.,1.)];data=differentiate(model,stations)
    nt=len(data[0]['mp']);base=model.rows[0];origin=base['terminal_full_character']
    old=model.rows[model.ind];check=true_endpoints(model,stations,np.zeros((2,nt)))
    if abs(check['wave']-old['terminal_full_character'])>5e-10:
        raise ArithmeticError(('saved endpoint return and new harmonic measurement disagree',check['wave'],old['terminal_full_character']))
    trials=[];winners=[]
    for gain in (.0001,.0005,.002,.01):
        sol,ans,goal=rows_and_bounds(data,model,gain)
        tr=dict(gain=gain,success=sol.success,status=sol.message)
        if sol.success:
            w=sol.x[:2*nt].reshape(2,nt)
            obs=true_endpoints(model,stations,w);tr.update(obs);tr['control_sup']=float(np.max(abs(w)))
            if (obs['wave']<origin-3e-9 and min(obs['signed'])>.3 and np.max(obs['geometry'])<=1.
                and np.max(obs['amplitude']-np.array(base['actual_three_amplitudes']))<=1e-7):
                winners.append((np.max(abs(w)),obs['wave'],w.copy()))
        trials.append(tr)
    report(out,'physical-character-endpoint-compensation.json',dict(saved=check,trials=trials))
    print('nonlinear transverse endpoint compensations',trials,flush=True)
    if not winners:return
    _,_,chosen=min(winners,key=lambda row:(row[0],row[1]))
    corr=np.stack([np.einsum('h,hxyk->xyk',chosen[j],model.direction[0 if j==0 else -1]) for j in (0,1)])
    np.savez_compressed(out/'actual-two-endpoint-world-correction-on-the-saved-coupled-one-sixteenth.npz',
                        coefficients=corr,weights=chosen,width=.14,step_before=model.step)
    # Reuse the old pointwise target and all unchanged old costs. All new times
    # and new free labels are evaluated in the actual composite material chart.
    times=np.unique(np.r_[model.time,(np.arange(41)+.628)/41])
    held_lower=base['full_tensor']['pairwise_or_crossing_lower_epsilon'];Q=np.linalg.inv(np.linalg.cholesky(model.target))
    geo=[];H=[];more=[];mom=[];main_errors=[];work_res=0.;marks=[]
    for j,t in enumerate(times):
        st=StationData(model,t,True)
        support=np.maximum(0.,1-(np.array([t,1-t])/.14)**2)**3
        Y,res=st.corrected(np.einsum('j,jxyk->xyk',support,corr) if max(support)>0 else None)
        m,h,area=st.harmonic(Y);mom.append(m);H.append([h[0,0],h[0,1],h[1,1],area])
        g=st.geo(Y);geo.append([g.max_curvature,g.full_sampled_chord_upper,max(g.diameter,default=0.)])
        e=np.linalg.eigvalsh(Q@st.tensors(Y)@Q.swapaxes(1,2));main_errors.append(max(e.max()-1,1-e.min()))
        more.append(st.more_grams(Y));work_res=max(work_res,res)
        if t in (0.,1.):marks.append(st.marks(Y))
        if (j+1)%12==0:print('physical compact endpoint supports and registered metric',j+1,len(times),flush=True)
    more_price,more_target=price_all(np.array(more),20);geom=np.asarray(geo);mom=np.asarray(mom)
    H=np.asarray(H);first=lambda h:np.array([[h[0],h[1]],[h[1],h[2]]])
    sc=scale_at(K,first(H[0]),first(H[-1]),0.)
    ending=character_price(K,mom[-1],mom[0],sc)
    signed_m=np.array(signed(*marks,model.measures))/model.cap
    error=max(main_errors);terminal_amps=np.abs(abs(mom[-1])-abs(mom[0]))[model.idx3]
    answer=dict(times=len(times),original_material=len(model.sites),additional_material=more_target.shape[0],
                fixed_carried_target_error=error,independent_free_tensor=more_price,old_lower=held_lower,
                terminal_wave=ending['upper'],original_terminal_wave=origin,terminal_amplitudes=terminal_amps,
                signed=signed_m,curvature=geom[:,0].max(),ordered_ball=geom[:,1].max(),
                initial_diameter_over_cap=geom[0,2],max_return=work_res,held_H_and_area_range=np.ptp(H,axis=0),
                complete_sampled_pass=bool(max(error,more_price['whole_table_primal_epsilon'])<held_lower and
                ending['upper']<origin-3e-9 and min(signed_m)>.3 and np.max(geom)<1 and
                np.max(terminal_amps-np.array(base['actual_three_amplitudes']))<=1e-7))
    report(out,'whole-physical-and-registered-metric-after-compact-transverse-endpoint-correction.json',answer)
    np.savez_compressed(out/'actual-whole-compact-endpoint-corrected-torus-samples.npz',time=times,
                        metrics=more_target,geometry=geom,first_table_error=main_errors,moments=mom,H=H)
    print('actual whole compactly corrected endpoint torus and shared metric',answer,flush=True)


if __name__=='__main__':main()
