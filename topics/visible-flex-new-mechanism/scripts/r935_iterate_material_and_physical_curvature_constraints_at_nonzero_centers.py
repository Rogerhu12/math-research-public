"""Iterated joint radial/angle registration and Cartesian search in the actual raw collocation geometry."""
from collections import OrderedDict
import time
import numpy as np
from r885_complete_named_scientific_operands import aid,raw
from r935_direct_public_search_on_the_shared_open_wings import Budget
from scipy import sparse as sp
from scipy.sparse.linalg import lsmr
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import Chart
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r935_true_nonlinear_response_of_both_material_coordinates_and_the_physical_gram import (
    FiniteGrid,check_material_columns,stack,unstack)
from r935_weak_gauss_measures_on_the_actual_two_coordinate_physical_shell import GaussTests
from r935_raw_curvature_and_ordered_ball_comparison_inside_the_coupled_fit import PhysicalPhases


def compact(r):
    return dict(gram=r['gram'],sixth=r['sixth'],curvature=r['curvature'],ball=r['ball'],
                curvature_sites=r['curvature_sites'],spectral_sites=r['spectral_sites'],diameters=r['diameters'],weak_gauss_peaks=[float(max(abs(np.asarray(v['weak_difference'])))) for v in r['weak_gauss']])


class Center:
    def __init__(self,S,diffs,basis,rad,angle,diameters,physical,rules):
        self.base=S.base;self.basis=basis;self.rad=rad;self.angle=angle;self.rules=rules
        self.data=[FiniteGrid(S,d,rad,angle,D,rules['curvature_on']) for d,D in zip(diffs,diameters,strict=True)]
        self.geo=[PhysicalPhases(S,g) for g in self.data]
        self.tests=[GaussTests(g,rules['gauss_patches'],rules['gauss_modes']) for g in self.data]
        shape=np.zeros((basis.size,3));rr=np.zeros(rad.shape);pp=angle.q
        self.gauss_scale=[]
        for test,g in zip(self.tests,self.data,strict=True):
            residual=test.read(g,shape,rr,pp,False)
            self.gauss_scale.append(max(1.,np.max(abs(residual))))
        self.P,self.bound=physical
        self.book=S.book;self.geo_cache=OrderedDict();self.geo_calls=0;self.geo_reuse=0
        self.ns=3*basis.size;self.n=self.ns+rad.size+angle.q.size

    def chart(self,x):
        s,r,p=unstack(x,self.basis,self.rad,self.angle)
        return Chart(self.base,self.basis,self.rad,self.angle.n,r,p)

    def physical(self,i,shape,targets,derivative):
        key=(i,raw(aid(shape)),tuple(targets),bool(derivative))
        if key in self.geo_cache:
            self.geo_reuse+=1;self.geo_cache.move_to_end(key);return self.geo_cache[key]
        a,dD,j,v=self.geo[i].read(shape,targets[1],self.rules['raw_contacts'],derivative)
        c,cj,cv=self.data[i].exact_curvature(shape,a['diameter'],dD,targets[0],derivative)
        rec=(a,c,j,v,cj,cv);self.geo_cache[key]=rec;self.geo_calls+=1
        if derivative:
            self.geo_cache[(i,key[1],key[2],False)]=(a,c,[],[],[],[])
        while len(self.geo_cache)>12:self.geo_cache.popitem(last=False)
        return rec

    def read(self,x,derivative,cap,geo_targets):
        if time.monotonic()-self.book.start>self.book.limit:raise Budget('nonlinear physical and weak Gauss model; last replayed candidate retained')
        s,r,p=unstack(x,self.basis,self.rad,self.angle);rules=self.rules
        chart=self.chart(x)
        mats=[];rhs=[];kind=[];gr=[];sixth=[];kr=[];bl=[];sites=[];ps=[];ds=[];partners=[];gauss=[];coincident=[]
        def add(name,J,val,w):
            if not len(val) or w==0.:return
            if J.shape[1]==self.ns:
                J=sp.hstack((J,sp.csr_matrix((len(val),self.n-self.ns))),format='csr')
            mats.append(J*(w/np.sqrt(len(val))));rhs.append(val*(w/np.sqrt(len(val))));kind.append(name)
        for i,(d,g) in enumerate(zip(self.data,self.geo,strict=True)):
            result=d.read(s,r,p,derivative)
            G,err=result[:2]
            eig,Q=np.linalg.eigh(G)
            dev=abs(eig-1);flat=np.argmax(dev);ig,k=np.unravel_index(flat,dev.shape)
            gr.append(float(dev[ig,k]));sixth.append(float(np.mean(dev**6)**(1./6)))
            sites.append(dict(y=float(d.d.grid.y[ig]),p=float(d.d.grid.p[ig]),lambda_pair=eig[ig].tolist(),
                             raw_relative_gram=G[ig].tolist()))
            if derivative:
                J=result[2];n=len(G);weight=np.sqrt(.05+(np.max(dev,axis=1)/max(gr[-1],1e-12))**4)
                w=np.tile(weight,3)
                add('three relative Gram entries',scaled(J,w),err*w,.9)
                for k,sign in ((0,-1.),(1,1.)):
                    v=sign*(eig[:,k]-1.)-cap
                    ix=np.flatnonzero(v>0.)
                    if len(ix)>rules['spectral_per_grid']:ix=ix[np.argsort(v[ix])[-rules['spectral_per_grid']:]]
                    if not len(ix):continue
                    a,b=Q[ix,:,k].T
                    Js=sign*(scaled(J[ix],a*a)+scaled(J[n+ix],np.sqrt(2)*a*b)+scaled(J[2*n+ix],b*b))
                    add('actual extremal eigenvalue',Js,v[ix],1.6)
            moment=self.tests[i].read(d,s,r,p,derivative)
            if derivative:
                ge,gJ,native=moment
                add('weak physical and prescribed Gauss measure',gJ,ge,rules['gauss_weight']/self.gauss_scale[i])
            else:
                ge=moment
                native=dict(tags=self.tests[i].tags,weak_difference=ge.tolist())
            gauss.append(native)
            m,c,gj,gv,cj,cv=self.physical(i,s,geo_targets,derivative)
            coincident.append(m['suspect_close_pairs'])
            kr.append(c['peak']);bl.append(m['squared_ball_violation']);ps.append(c['max_location']);ds.append(m['diameter'])
            partners.append(m['contact_pairs'])
            for J,v in zip(gj,gv,strict=True):add('finite raw ordered balls',J,v,rules['contact_weight'])
            for J,v in zip(cj,cv,strict=True):add('finite raw principal curvature',J,v,rules['curvature_weight'])
        if derivative:
            z=self.P@s.T.ravel()-self.bound
            # Preserve the original held-frame motion and physical partner inequalities.
            # These rows are the first-order bounds from the original parent.
            ix=np.flatnonzero(z>-rules['original_linear_buffer'])
            if len(ix):add('original full-image and geometric supports',self.P[ix],np.maximum(z[ix],0.),.5)
        rec=dict(gram=gr,sixth=sixth,curvature=kr,ball=bl,curvature_sites=ps,spectral_sites=sites,
                 diameters=ds,raw_ordered_partners=partners,positive_chart=chart.degrees,weak_gauss=gauss,suspect_close_pairs=coincident)
        if derivative:return rec,sp.vstack(mats,format='csr'),np.concatenate(rhs),kind
        return rec


def gauss_columns(S,model,seed):
    rng=np.random.default_rng(seed)
    def draw():
        def random(sh,amp):
            b=rng.normal(size=sh);return amp*b/np.max(abs(b))
        return stack(random((model.basis.size,3),.004),random(model.rad.shape,.001),random(model.angle.q.shape,.035))
    x=draw()
    for _ in range(30):
        try:model.chart(x);break
        except ValueError:x*=.5
    else:raise ValueError('missing positive nonzero chart for true weak Gauss variation')
    out=[];h=2.**-15
    def fields(xx):return unstack(xx,model.basis,model.rad,model.angle)
    for i,(test,d) in enumerate(zip(model.tests,model.data,strict=True)):
        raw,J,native=test.read(d,*fields(x),True)
        for j in range(2):
            # One signed check has physical and both material columns. The other has
            # pure material columns, to resolve b'(S) and the determinant derivative independently.
            z=draw()
            if j:z[:model.ns]=0.
            finite=(test.read(d,*fields(x+h*z),False)-test.read(d,*fields(x-h*z),False))/(2*h)
            pred=J@z
            rel=np.linalg.norm(finite-pred)/max(1e-12,np.linalg.norm(pred))
            peak=np.max(abs(finite-pred))
            out.append(dict(grid=i,mode=j,relative=float(rel),peak=float(peak)))
            if not np.isfinite([rel,peak]).all() or rel>1e-5 or peak>4e-4:
                raise ArithmeticError('finite weak-Gauss derivative mismatch: '+str(out[-1]))
    return out


def proposal(S,diffs,diameters,basis,rad,nangle,physical,rules):
    rules=dict(rules)
    angle=AngularMap(RadialClock(basis),nangle)
    model=Center(S,diffs,basis,rad,angle,diameters,physical,rules)
    check=check_material_columns(S,model.data,basis,rad,angle,973522)
    x0=np.zeros(model.n);floor=(rules['curvature_target'],rules['contact_target'])
    original=model.read(x0,False,0.,floor)
    check_gauss=gauss_columns(S,model,seed=973523)
    def quality(v):
        gram=max(v['gram']);sixth=max(v['sixth'])
        excess=max(0.,max(v['curvature'])-1.)
        return (gram+.56*sixth+1.5*excess+rules['gauss_merit']*max(p/s for p,s in zip(compact(v)['weak_gauss_peaks'],model.gauss_scale,strict=True))
                +3e3*max(0.,max(v['ball'])))
    def admissible(v,v0):
        return (all(a<=max(1.,b)+rules['curvature_relaxation'] for a,b in zip(v['curvature'],v0['curvature'],strict=True))
                and all(a<=max(0.,b)+rules['ball_relaxation'] for a,b in zip(v['ball'],v0['ball'],strict=True))
                and all(len(a)<=len(b) for a,b in zip(v['suspect_close_pairs'],v0['suspect_close_pairs'],strict=True))
                and max(v['gram'])<=max(v0['gram'])+rules['spectral_relaxation'])
    zero=unstack(x0,basis,rad,angle)
    for mode in rules['passes']:
        x=x0.copy();current=original;history=[];offered=None
        for k in range(rules['inner_iterations']):
            cap=max(0.,max(current['gram'])*rules['active_peak_ratio'])
            read,J,res,kinds=model.read(x,True,cap,floor)
            n=len(x)
            supported=np.ones(n,dtype=bool)
            if mode=='coordinates only' or (mode=='coordinates then all' and k<2):
                supported[:model.ns]=False
            elif mode=='physical only':
                supported[model.ns:]=False
            active=np.flatnonzero(supported);M=J[:,active]
            size=np.sqrt(np.asarray(M.multiply(M).sum(axis=0)).ravel())
            valid=size[size>1e-13]
            if not len(valid):break
            pre=1./np.maximum(size,max(1e-9,.035*np.median(valid)))
            tx=lsmr(M@sp.diags(pre),-res,damp=rules['damping'],atol=1e-8,btol=1e-8,maxiter=rules['lsmr_iterations'])
            direction=np.zeros(n);direction[active]=pre*tx[0]
            ss,rr,pp=unstack(direction,basis,rad,angle)
            capx,capr,capa=rules['step_caps']
            fac=min(1.,capx/max(1.e-20,np.max(np.linalg.norm(ss,axis=1))),
                    capr/max(1e-20,np.max(abs(rr))),capa/max(1e-20,np.max(abs(pp))))
            direction=fac*stack(ss,rr,pp)
            line=[];best=None
            for t in rules['inner_scales']:
                xx=x+t*direction
                try:
                    result=model.read(xx,False,cap,floor)
                    ok=admissible(result,original)
                    value=quality(result)
                    line.append(dict(factor=t,eligible=ok,quality=value,**compact(result)))
                    if ok and value<quality(current)-1e-11 and (best is None or value<best[0]):
                        best=value,xx,result
                    if offered is None and t==rules['inner_scales'][-1] and np.any(xx):
                        offered=(xx,result)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    line.append(dict(factor=t,reason=str(exc)))
            history.append(dict(iteration=k,linear_shape=list(M.shape),lsmr_stop=int(tx[1]),lsmr_iterations=int(tx[2]),
                residual=float(tx[3]),direction_scale=float(fac),types=kinds,base=compact(current),line_search=line))
            if best is None:break
            x,current=best[1:]
        chosen=x if np.any(x) else (None if offered is None else offered[0])
        finish=None if chosen is None else model.read(chosen,False,0.,floor)
        rec=dict(method='nonlinear finite Gram, raw principal curvatures and signed ball fit: '+mode,
            control_margins=original['positive_chart'],
            iterations=history or [dict(status='no active residual column')],
            independent_nonzero_center_derivative=check,nonzero_weak_gauss_derivative=check_gauss,
            original=compact(original),original_physical_and_target_weak_gauss=original['weak_gauss'],original_raw_partners=original['raw_ordered_partners'],
            selected=None if finish is None else compact(finish),
            selected_weak_gauss=None if finish is None else finish['weak_gauss'],
            coincident_candidates=original['suspect_close_pairs'] if finish is None else finish['suspect_close_pairs'],
            physical_evaluations=model.geo_calls,physical_reuses=model.geo_reuse,
            selected_raw_partners=None if finish is None else finish['raw_ordered_partners'],
            raw_grid_improvement=bool(np.any(x)),sufficient_cone_feasibility_claimed=False)
        yield (None if chosen is None else unstack(chosen,basis,rad,angle)),rec
