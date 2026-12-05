"""Fit full physical area and material spectra with one Cartesian direction on the retained four layouts."""
import json
import sys
import time
from pathlib import Path
import clarabel
import numpy as np
from scipy import sparse
import r939_enclose_the_full_area_of_a_single_direction_spindle_deformation_from_its_cartesian_angular_and_height_derivatives as geo
import r939_move_all_free_horizontal_spindle_sections_to_a_measured_whole_area_level_at_fixed_true_polar_geometry_and_control_all_four_bending_and_spectral_layouts as first


class Layout:
    def __init__(self,src,row,U,e,hard):
        self.d=first.read(src,row['fields']);self.m=first.read(src,row['mesh'])
        ref=first.read(src,row['initial_mesh']);self.fixed=dict(lower=ref['CR'],upper=ref['P1'])
        self.U,self.e=U,e;self.W=self.d['W'];self.f,self.kr,self.area=first.forms(self.W,self.d['N'])
        self.B=U.jets(self.W);self.Bm=U.value_gradient(self.m['X'])[0]
        self.L=np.linalg.inv(np.linalg.cholesky(self.d['reference_G']))
        a,t=np.linalg.eigh(self.L@self.f['G']@self.L.transpose(0,2,1))
        self.mu=a;self.v=self.L.transpose(0,2,1)@t;self.metric=abs(a-1).max()
        self.bend=abs(self.f['K']).max();self.top=self.m['ratios'].max()
        self.weights=first.weights(self.d['x'],self.d['u'])
        self.hard=hard
        ds=np.sqrt(np.linalg.det(self.d['reference_G']))
        self.ref=np.r_[self.weights@ds+hard,first.pl(ref['X'],ref['F'])]
        T=self.f['T'];self.raw=np.cross(T[:,0],T[:,1]);self.bend_sign=np.sign(np.sum(self.raw*self.f['N'],axis=1))
        self.dv=np.cross(e,T[:,1])[:,:,None]*self.B[1][:,None,:]+np.cross(T[:,0],e)[:,:,None]*self.B[2][:,None,:]
        normals,der=geo.faces(self.m['X'],self.m['F'],self.Bm,e)
        q=[geo.area_pencils(self.raw,self.dv,w) for w in self.weights]
        q.append(geo.area_pencils(normals,der,np.ones(len(normals))))
        self.areas=[((a+(hard if j<2 else 0))/self.ref[j]-1,g/self.ref[j],P/self.ref[j],M/self.ref[j])
                    for j,(a,g,P,M) in enumerate(q)]
        self.dn=self.dv*(self.bend_sign/self.area)[:,None,None]

    def curvature_integrals(self,F):
        signed=F['K'][:,0]*F['K'][:,1]
        dA=np.sqrt(np.linalg.det(F['G']))
        return dict(free_area=(self.weights@dA).tolist(),gaussian=(self.weights@(signed*dA)).tolist(),
                    gaussian_squared=(self.weights@(signed*signed*dA)).tolist())

    def condition(self,model,ids,ray,limit):
        T=self.f['T'][ids];V=np.einsum('ni,nid->nd',ray,T);v1,v2=ray[:,0,None],ray[:,1,None]
        norm=np.linalg.norm(V,axis=1)[:,None];v1/=norm;v2/=norm;V/=norm
        dF=v1*self.B[1][ids]+v2*self.B[2][ids]
        d2F=v1*v1*self.B[3][ids]+2*v1*v2*self.B[4][ids]+v2*v2*self.B[5][ids]
        A=self.W[3,ids]*v1*v1+2*self.W[4,ids]*v1*v2+self.W[5,ids]*v2*v2
        n=self.f['N'][ids];normal_der=self.dn[ids];a_der=np.einsum('nd,ndk->nk',n,normal_der)
        dD=-np.einsum('nd,ndk->nk',A,normal_der)-(n@self.e)[:,None]*d2F;D=-np.sum(n*A,axis=1)
        for i in range(len(ids)):
            for side in (-1,1):
                b2=2-side*D[i]/limit
                slope=2*(V[i]@self.e)*dF[i]-side*dD[i]/limit
                # (1+a_der*c)(b2+slope*c)>=1, with positive factors.
                model.soc([1+b2,1-b2,2],[model.row(a_der[i]+slope),model.row(a_der[i]-slope),model.zero])

    def metric_rows(self,model,margin):
        for j in (0,1):
            err=self.mu[:,j]-1
            for sign in (-1,1):
                ids=np.flatnonzero(sign*err>self.metric-.10)
                if len(ids)>60:ids=ids[np.argsort(-sign*err[ids])[:60]]
                ray=self.v[ids,:,j];T=self.f['T'][ids]
                V=np.einsum('ni,nid->nd',ray,T);b=self.B[1][ids]*ray[:,0,None]+self.B[2][ids]*ray[:,1,None]
                for i,idx in enumerate(ids):
                    u=self.metric+margin-sign*err[idx];der=-2*sign*(V[i]@self.e)*b[i]
                    if sign<0:model.linear(u,model.row(der,-1))
                    else:model.soc([u+1,u-1,0],[model.row(der,-1),model.row(der,-1),model.row(2*b[i])])
        for i in np.argsort(-self.m['ratios'])[:8]:
            grad=np.einsum('nd,d,nk->k',self.m['loads'][i],self.e,self.Bm)
            model.linear(self.top+.00015-self.m['ratios'][i],model.row(-grad))

    def trial(self,c):
        W=self.W.copy()
        for i,b in enumerate(self.B):W[i]+=(b@c)[:,None]*self.e
        _,N=geo.scalar_normal(self.U,self.W[0],self.f['N'],self.e,c)
        F,ray,a=first.forms(W,N)
        metric=abs(np.linalg.eigvalsh(self.L@F['G']@self.L.transpose(0,2,1))-1).max()
        X,Nm=geo.scalar_normal(self.U,self.m['X'],self.m['N'],self.e,c)
        areas=np.r_[self.weights@a+self.hard,first.pl(X,self.m['F'])]/self.ref-1
        return W,F,ray,metric,areas,(X,Nm,self.m['F'])


class Model:
    def __init__(self,n):
        self.n=n;self.zero=np.zeros(n+1);self.A=[];self.b=[];self.layers=[];self.dims=[];self.p=[];self.q=[]
    def row(self,x,t=0):return np.r_[x,t]
    def linear(self,b,d):self.p.append(d);self.q.append(b)
    def soc(self,b,D):
        self.A.append(-np.asarray(D));self.b.extend(b);self.layers.append(clarabel.SecondOrderConeT(len(b)));self.dims.append(len(b))
    def quad(self,b,grad,Q):
        w,v=np.linalg.eigh(Q);root=np.sqrt(np.maximum(0,w))[:,None]*v.T
        self.soc([b+1,b-1]+[0.]*len(w),[self.row(grad),self.row(grad)]+[self.row(2*r) for r in root])
    def solve(self,out,name):
        A=sparse.csc_matrix(np.vstack([-np.array(self.p)]+self.A));b=np.r_[self.q,self.b]
        c=np.r_[np.zeros(self.n),-1.];settings=clarabel.DefaultSettings()
        settings.verbose=False;settings.max_threads=1;settings.max_iter=130;settings.time_limit=32.
        sol=clarabel.DefaultSolver(sparse.csc_matrix((self.n+1,self.n+1)),c,A,b,[clarabel.NonnegativeConeT(len(self.q))]+self.layers,settings).solve()
        x=np.asarray(sol.x);slack=b-A@x
        np.savez_compressed(out/(name+'.npz'),data=A.data,indices=A.indices,indptr=A.indptr,shape=A.shape,
            b=b,cone_sizes=[len(self.q)]+self.dims,primal=x,slack=slack,dual=sol.z,status=str(sol.status))
        return x[:-1],str(sol.status)


def ball(frames,H,r,howmany,U=None,e=None,model=None):
    allframes=frames+first.earlier.combined(frames,[f['G'] for f in frames])[0]
    stats=[]
    for F in allframes:
        x,n,pairs=first.earlier.pairs(F,H,r,howmany)
        stats.append([np.max(q[0]) for q in pairs])
        if model is None:continue
        mirror=np.array([1.,1.,-1.]);X=np.vstack((x,x*mirror));N=np.vstack((n,n*mirror))
        for loss,i,j,side,ray in pairs:
            B,D=U.value_gradient(X[i]);B2,_=U.value_gradient(X[j]);normal=N[i]
            dn=-(normal@e)[:,None,None]*(D-normal[:,:,None]*np.einsum('nd,ndk->nk',normal,D)[:,None,:])
            dc=e[None,:,None]*(B-B2)[:,None,:]+side*r*dn
            grad=-np.einsum('nd,ndk->nk',ray,dc)
            cap=max(max(loss)+1e-7,0)
            for g,v in zip(grad,loss):model.linear(cap-v,model.row(-g))
    return np.array(stats)


def audit(lay,U,e):
    c=.00031*np.sin(1.351*np.arange(U.n)+.23);w=lay.W
    ids=np.unique(np.linspace(0,w.shape[1]-1,23).astype(int));W=w[:,ids]
    jets=[B[ids]@c for B in lay.B];worst=0.;a=2e-5
    def f(v):
        X=W[0]+v[0]*W[1]+v[1]*W[2]+(v[0]**2*W[3]+2*v[0]*v[1]*W[4]+v[1]**2*W[5])/2
        return U.value_gradient(X)[0]@c
    for p,q in ((1.,0.),(0.,1.),(.6,-.8)):
        d1=p*jets[1]+q*jets[2];d2=p*p*jets[3]+2*p*q*jets[4]+q*q*jets[5]
        plus=f((a*p,a*q));minus=f((-a*p,-a*q))
        for value,truth in (((plus-minus)/(2*a),d1),((plus+minus-2*jets[0])/(a*a),d2)):
            worst=max(worst,float(np.max(abs(value-truth)/(1+abs(truth)))))
    trial=lay.trial(c);coverage=[]
    for actual,(b,g,P,M) in zip(trial[4],lay.areas):
        coverage.append([float(actual-(b+g@c-c@M@c)),float(b+g@c+c@P@c-actual)])
    if worst>3e-4 or np.min(coverage)<-2e-11:raise ArithmeticError(('Cartesian basis two-jet or area-pencil check failed',worst,coverage))
    return dict(relative_finite_difference=worst,area_lower_upper_slacks=coverage)


def create(layouts,U,e,frac,H,op):
    model=Model(U.n);axes=np.eye(U.n);n=U.n
    for v in axes:
        for sign in (-1,1):model.linear(op['bound'],model.row(sign*v))
    for q in U.speed_rows():model.linear(.70,model.row(-q))
    model.linear(.006,model.row(np.zeros(n),1));model.linear(.30,model.row(np.zeros(n),-1))
    for lay in layouts:
        for old,g,P,M in lay.areas:
            if old<0:raise ValueError('This area-reduction candidate requires initially positive measured area errors')
            model.quad(-frac*old,-g,P)
            # Allow a nonzero lower level while guaranteeing the sign-aware lower envelope.
            model.quad(old+.0004,g,M)
        lay.metric_rows(model,.0015);K=lay.f['K'];lim=max(lay.bend,1/op['r'])+.002
        for j in (0,1):
            ids=np.argsort(-abs(K[:,j]))[:36]
            lay.condition(model,ids,lay.kr[ids,:,j].copy(),lim)
    base_ball=ball([v.f for v in layouts],H,op['r'],op['contacts'],U,e,model)
    return model,base_ball


def main(cfg,src,out):
    op=cfg['single_area'];start=time.perf_counter();records=[]
    def emit(tag,**kw):
        row=dict(kind=tag,seconds=time.perf_counter()-start,**kw);records.append(row)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_ANGULAR_AREA',tag,json.dumps(row,allow_nan=False),flush=True)
    for j in op['times']:
        desc=op['inputs'][str(j)];hard=first.read(src,desc['hard']);H=(hard['X'],hard['N'])
        cover=1.49*.723/58+1.49*np.sin(.723)*np.pi/192
        highest=min(1.22,np.floor(100*(min(H[0][192*29:,2])-cover-.024))/100)
        grid=np.r_[op['grid'],highest]
        if grid[-1]<=grid[-2] or H[0][:192*29,2].max()>=grid[0]:raise ArithmeticError('Insufficient real donor clearance')
        hard_area=2*np.pi*1.49**2*(1-np.cos(.723))+(.3308101917725648+.3308113970257456)/2
        accepted=False
        for aaxis,e0 in enumerate(op['axes']):
            e=np.array(e0);U=geo.PhysicalBasis(grid,bool(e[2]))
            layouts=[Layout(src,r,U,e,hard_area) for r in desc['layouts']]
            old=np.array([[v[0] for v in L.areas] for L in layouts])
            base_gram=np.array([v.metric for v in layouts]);base_peak=np.array([v.bend for v in layouts])
            base_spec=np.array([v.top for v in layouts]);limits=np.maximum(base_peak,1/op['r'])+.002
            emit('source',index=j,axis=aaxis,areas=old.tolist(),gram=base_gram.tolist(),peak=base_peak.tolist(),local_audit=audit(layouts[0],U,e),
                 free_curvature_integrals=[q.curvature_integrals(q.f) for q in layouts])
            for frac in op['fractions']:
                model,base_ball=create(layouts,U,e,frac,H,op)
                for k in range(op['rounds']):
                    c,status=model.solve(out,f'angular-area-model-{j}-{aaxis}-{frac}-{k}')
                    emit('model',index=j,axis=aaxis,frac=frac,iteration=k,status=status)
                    if status not in ('Solved','AlmostSolved'):break
                    certificate=U.exact_speed(c,e)
                    if certificate<=0:break
                    data=[v.trial(c) for v in layouts]
                    peaks=np.array([np.max(abs(d[1]['K'])) for d in data]);exchanged=0
                    if np.any(peaks>limits+.0002) and k+1<op['rounds']:
                        for v,l,samp in zip(layouts,limits,data):
                            K=samp[1]['K'];ray=samp[2]
                            for b in (0,1):
                                ids=np.flatnonzero(abs(K[:,b])>l+.00003)
                                ids=ids[np.argsort(-abs(K[ids,b]))[:16]]
                                if len(ids):v.condition(model,ids,ray[ids,:,b].copy(),l);exchanged+=len(ids)
                        if exchanged:continue
                    for alpha in (1.,.62,.34,.16):
                        co=alpha*c
                        if alpha!=1:data=[q.trial(co) for q in layouts]
                        currents=[q[1] for q in data];peaks=np.array([np.max(abs(x['K'])) for x in currents])
                        metrics=np.array([q[3] for q in data]);areas=np.array([q[4] for q in data])
                        ok=np.all(peaks<=limits+.0002) and np.all(metrics<=base_gram+.002)
                        ok=ok and np.all(areas<old-1e-7) and np.all(areas>-.0005)
                        contacts=None;spectrum=None
                        if ok:
                            contacts=ball(currents,H,op['r'],1)
                            ok=np.all(contacts<=np.maximum(base_ball+1.5e-7,0))
                        if ok:
                            systems=first.earlier.middle.systems([q[5] for q in data],[q.fixed for q in layouts],op['load_count'])
                            spectrum=np.array([q['ratios'].max() for q in systems])
                            ok=np.all(spectrum<=base_spec+.0002)
                        emit('trial',index=j,axis=aaxis,frac=frac,iteration=k,rate=alpha,accepted=bool(ok),
                             areas=areas.tolist(),gram=metrics.tolist(),peak=peaks.tolist(),
                             ball=None if contacts is None else contacts.tolist(),spectrum=None if spectrum is None else spectrum.tolist(),
                             accepted_free_curvature_integrals=[L.curvature_integrals(f) for L,f in zip(layouts,currents)] if ok else None)
                        if not ok:continue
                        exact=U.exact_speed(co,e)
                        np.savez_compressed(out/f'accepted-single-direction-spindle-area-{j}.npz',index=j,
                            time=cfg['shared_read']['times'][j],grid=grid,coeff=co,axis=e,lower_speed=str(exact))
                        for kk,(q,L,mm) in enumerate(zip(data,layouts,systems)):
                            r={s:L.d[s] for s in ('x','u','reference_G','source_x','source_u','material_J','material_H') if s in L.d}
                            r.update(W=q[0],**{s:q[1][s] for s in ('G','N','K','II')})
                            np.savez_compressed(out/f'angular-area-field-{j}-{kk}.npz',**r)
                            np.savez_compressed(out/f'angular-area-mesh-{j}-{kk}.npz',**mm)
                        accepted=True;break
                    break
                if accepted:break
            if accepted:break
    emit('complete',accepted=[f.name for f in sorted(out.glob('accepted-*.npz'))])


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
