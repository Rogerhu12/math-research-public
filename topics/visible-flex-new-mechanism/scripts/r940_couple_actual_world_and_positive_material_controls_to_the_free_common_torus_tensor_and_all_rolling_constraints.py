"""Move the physical image, its two material coordinates, and one common
tensor in a single conic step. All acceptance tests evaluate the actual field.
"""
import json,time
from functools import lru_cache
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_solve_the_full_registered_torus_tensor_in_two_positive_periodic_material_coordinates_and_one_free_spatial_common_metric as material
import r940_differentiate_the_same_torus_tensor_in_the_complete_world_field_both_material_coordinates_and_the_free_common_metric as response
import r940_exchange_local_time_and_material_spectral_maxima_on_the_saved_complete_torus_tensor as exchange
import r940_minimize_the_actual_quadratic_tangent_gram_on_a_world_step_after_a_finite_torus_material_relabeling as ray
import r940_bound_all_spatial_and_time_derivatives_of_the_returned_dyadic_positive_torus_material_map as atlas_bounds
post=material.post
phys,act,chart,ambient=post.phys,post.act,post.chart,post.world

def compose(surface,h,x,c):
    b=material.Basis(x);v,d=b.field(material.at(c,h));dd=b.calc_second(material.at(c,h))
    z=surface.six(h,x+v);A=d+np.eye(2);T=A@z[:,1:3];out=[z[:,0],T[:,0],T[:,1]]
    for p,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a,f=A[:,i,0],A[:,i,1];b,g=A[:,j,0],A[:,j,1]
        out.append((a*b)[:,None]*z[:,3]+(a*g+f*b)[:,None]*z[:,4]+(f*g)[:,None]*z[:,5]+np.einsum('pi,pij->pj',dd[:,p],z[:,1:3]))
    return np.stack(out,axis=1)

class Registered:
    def __init__(self,raw,data):
        self.raw=raw;self.map=data['material']/int(data['unit'])
    def six(self,h,x):return compose(self.raw,h,x,self.map)

class NewShape:
    def __init__(self,scene,sites,widths):
        self.scene,self.sites,self.widths=scene,sites,widths
        self.coeff=np.zeros((material.NT,3+len(sites),3))
    @lru_cache(200)
    def centers(self,h):return self.scene.six(h,self.sites)[:,0]
    def six(self,h,x):
        z=self.scene.six(h,x)
        return ambient.composed_six(z,material.at(self.coeff,h),self.centers(float(h)),self.widths)

def phys_size(n):
    phys.NT=material.NT;phys.NB=n+3;phys.BLOCK=3*phys.NB
    phys.NPHYS=phys.NT*phys.BLOCK;phys.ITARGET=phys.NPHYS
    phys.IDIAM=phys.NPHYS+3;phys.ISLACK=phys.NPHYS+4;phys.NVAR=phys.NPHYS+5
    phys.SCALE=np.repeat(np.r_[np.full(3,.02),np.full(n,.018)],3)

def weights(h):
    j,a=material.clock(h);w=np.zeros(material.NT);w[j:j+2]=a;return w

class Evaluation:
    def __init__(self,shape,hg,n,m,ng,mg):
        self.shape=shape;self.hs=np.asarray(hg)
        self.geom=[];self.station=[]
        for h in self.hs:
            self.geom.append(phys.Geom(shape.scene,h,n,m,shape.sites,shape.widths))
            self.station.append(act.Station(shape.scene,h,ng,mg,shape.sites,shape.widths))
    def geometry(self,c):
        return act.geo([ambient.composed_six(st.W,material.at(c,h),st.centers,st.width)
                        for h,st in zip(self.hs,self.geom)])
    def invariants(self,c):
        return np.array([st.invariants(material.at(c,h)) for h,st in zip(self.hs,self.station)])
    def measure(self,c):
        m=object.__new__(post.Measures);m.hs=self.hs
        m.P=[post.adj.Periods(st.tensors(material.at(c,h))) for h,st in zip(self.hs,self.station)]
        return m
    def density(self,c,shift,k=12,m=40):
        return self.measure(c).price(material.TIME,shift,k,m)
    def gradient(self,c,shift):
        d,load,_=self.measure(c).price(material.TIME,shift,12,40,True)
        atoms=np.array([np.einsum('pib,pid->bd',s.DP,ld.reshape(-1,2,3)) for s,ld in zip(self.station,load)])
        return d,np.einsum('ij,ibd->jbd',np.array([weights(h) for h in self.hs]),atoms)

class Coupled:
    def __init__(self,shape,ev,baseline,area,window,shift):
        self.shape=shape;self.ev=ev;self.c=shape.coeff
        self.geo=baseline;self.target=area;self.window=window;self.shift=shift
        self.size=phys.NVAR
        self.linear=np.zeros(self.size);self.linear[phys.ISLACK]=80.
        self.penalty=np.r_[np.full(phys.NPHYS,.0002),np.full(3,.00015),.0004,.0001]
        self.cache={}
    def columns(self,lay,t,ids,rr,mat):
        key=(id(lay),t,ids.tobytes())
        if key in self.cache:return self.cache[key]
        h=lay.hs[t];x=lay.x[ids]
        b=material.Basis(x);v,d=b.field(material.at(mat,h))
        Y=self.shape.scene.six(h,x+v)
        D=np.eye(2)+d
        Y[:,1:3]=D@Y[:,1:3]
        Z=np.zeros_like(Y);Z[:,1:3]=rr[t][2][ids]
        g=ambient.phys(Y[:,0],self.shape.centers(float(h)),self.shape.widths)[1]
        local=material.convert(response.normalized_world_response(Y,Z,g,lay.inverse[ids]))
        local=local.reshape(len(ids),phys.BLOCK,3)*phys.SCALE[None,:,None]
        k,alpha=material.clock(h)
        index=np.tile(np.arange(k*phys.BLOCK,(k+2)*phys.BLOCK),(len(ids),1))
        res=index,np.concatenate([a*local for a in alpha],axis=1)
        self.cache[key]=res
        return res
    def dual_response(self,meta,z,tau,move):
        # SOC dual load at this linearization, before its nonlinear line search.
        # Each phase uses the same physical sites for the spectral work; a
        # large signed work need not survive the independent rolling rows.
        sites=(chart.grid(14,6)+[.017,.023])%1
        widths=np.resize([.86,1.12,1.49],len(sites))
        g=np.zeros((material.NT,len(sites),3))
        observations=[];memo={}
        for lay,t,ii,upper,first in meta:
            yz=z[first:first+3*len(ii)].reshape(-1,3)
            use=(yz[:,0]>2e-8)
            if not np.any(use):continue
            ids=ii[use];y=yz[use];h=float(lay.hs[t])
            A=material.symmetric(np.stack((y[:,0]+y[:,1],y[:,2],y[:,0]-y[:,1]),axis=1))
            A*=1. if upper else -np.exp(tau)
            bs=material.Basis(lay.x[ids]);v,d=bs.field(material.at(move,h))
            Y=self.shape.scene.six(h,lay.x[ids]+v)
            T0=(np.eye(2)+d)@Y[:,1:3]
            grad=ambient.phys(Y[:,0],self.shape.centers(h),self.shape.widths)[1]
            dphi=np.einsum('pid,pbd->pib',T0,grad)
            S=lay.inverse[ids];T=S@(T0+dphi@material.at(self.c,h))
            L=2*S.swapaxes(-1,-2)@A@T
            if h not in memo:memo[h]=self.shape.scene.six(h,sites)[:,0]
            b=ambient.phys(Y[:,0],memo[h],widths)[1][:,3:]
            dNew=np.einsum('pid,pbd->pib',T0,b)
            g+=weights(h)[:,None,None]*np.einsum('pib,pid->bd',dNew,L)[None,:,:]
            observations.append(np.column_stack((np.full(len(ids),h),lay.x[ids],np.full(len(ids),int(upper)),y)))
        self.pressure=dict(candidate_sites=sites,candidate_widths=widths,candidate_world_load=g,
                           conic_rows=np.vstack(observations) if observations else np.empty((0,7)))
    def inequalities(self):
        ge=self.geo
        D0=ge['diameters'][0];rad=min([ge['focal'],*ge['radii']])
        r=.1*D0+max(0.,min(.0010,rad-.1*D0-.00010))
        rows=phys.Rows()
        for h,st,gg in zip(self.ev.hs,self.ev.station,self.ev.geom):
            cw=material.at(self.c,h);v,J=st.invariants(cw,True);wt=weights(h)
            for k in range(3):
                for s in (-1,1):
                    rows.add([self.window[k]-s*(v[k]-self.target[k])],[(wt,s*J[k])],
                             [(phys.ITARGET+k,-s*phys.TARGET_SCALE[k])])
            gg.add_geometry(rows,0 if h==0 else wt,cw,r,D0)
        _,coupled=self.ev.gradient(self.c,self.shift)
        rows.add([.000025],[(i,z) for i,z in enumerate(coupled)])
        top=np.r_[np.full(phys.NPHYS,.55),np.full(3,.60),.6,.00035]
        lower=top.copy();lower[-1]=0.
        return rows.matrix(),np.asarray(rows.rhs),top,lower

def gap(geo):
    return min([geo['focal'],*geo['radii']])-.1*geo['diameters'][0]

def frozen_layout(raw,new,h,x):
    lay=material.Layout(raw,h,x)
    lay.world=new
    return lay

def choose_sites(layout,metric,v):
    info,e,_,_=layout.evaluate(v,metric)
    pk=np.max(abs(e),axis=(0,2))
    pool=list(layout.x[np.argsort(-pk)[:500]])
    pool+=list(chart.grid(6,4)+[.021,.039])
    sites=[]
    for xy in pool:
        if all(np.linalg.norm((xy-y+.5)%1-.5)>.115 for y in sites):sites.append(xy%1)
        if len(sites)>=20:break
    if len(sites)<8:raise ArithmeticError('insufficient distinct physical controls')
    return np.array(sites)

def main():
    start=time.monotonic()
    raw=material.World()
    saved=phys.read('whole-torus-and-one-common-physical-spd-metric-after-free-material-cones.npz')
    chosen,chosen_q,contacts,parent_selection=exchange.select_saved(raw,saved)
    old=Registered(raw,dict(material=chosen,unit=material.Q))
    metric=chosen_q/material.Q
    v=np.zeros((material.NT,material.NX,material.NY,2))
    pilot=frozen_layout(raw,old,np.linspace(0,.7,11),chart.grid(51,23))
    sites=choose_sites(pilot,metric,v)
    width=np.resize([.95,1.24,1.58],len(sites))
    new=NewShape(old,sites,width);phys_size(len(sites));c=new.coeff.copy()
    train=frozen_layout(raw,new,np.linspace(0,.7,25),chart.grid(60,24))
    held=frozen_layout(raw,new,np.linspace(0,.7,37),(chart.grid(83,31)+[.173/83,.213/31])%1)
    fine=frozen_layout(raw,new,np.linspace(0.,.7,81),(chart.grid(113,47)+[.313/113,.411/47])%1)
    te=Evaluation(new,np.linspace(0,.7,17),98,38,55,27)
    fe=Evaluation(new,np.linspace(0,.7,41),135,43,91,45)
    target_data=te.invariants(c)
    target=(target_data.max(0)+target_data.min(0))/2
    window=np.maximum(np.ptp(target_data,axis=0)/2+5e-6,1.8e-5)
    scale_area=np.ptp(fe.invariants(c),axis=0)
    shift=fe.measure(c).translate(material.TIME,np.zeros((material.NT,2)),12,40)
    den0=fe.density(c,shift);den=den0
    geo0=fe.geometry(c);geo=geo0;peak0=held.evaluate(v,metric)[0];peak=peak0
    mark0,_=material.mark(new,v);logs=[];history=[];fine_cost=parent_selection['selected_peak']
    print('INITIAL',geo0,peak0,den0,'marks',mark0,flush=True)
    for it in range(5):
        if it and time.monotonic()-start>5800:break
        tr,e,rows,H=train.evaluate(v,metric,True)
        audit,he,hr,HH=held.evaluate(v,metric,True)
        fb=exchange.bank(fine,v,metric);fresh=exchange.peaks(fine,fb,22)
        centers,vals,levels=exchange.refine(raw,new,v,metric,fresh)
        contacts=np.unique(np.vstack((contacts,centers)),axis=0)
        hot=frozen_layout(raw,new,np.unique(contacts[:,0]),np.unique(contacts[:,1:],axis=0))
        hotv,eh,rh,ch=hot.evaluate(v,metric,True)
        fine_cost=max(fine_cost,float(fb.max()),float(vals.max()),hotv['peak'])
        model=Coupled(new,te,geo,target,window,shift)
        dv,dq,dt,detail,z=material.cone_direction(train,v,metric,max(tr['peak'],audit['peak'],fine_cost),
            (e,rows,H,60,24),[(held,he,hr,HH,material.held_rows(he,100)),(hot,eh,rh,ch,material.held_rows(eh,min(200,eh.shape[0]*eh.shape[1])))],trust=.75,coupled=model)
        dc=z[:phys.NPHYS].reshape(c.shape)*phys.SCALE.reshape(-1,3)
        dtar=z[phys.ITARGET:phys.ITARGET+3]*phys.TARGET_SCALE
        known_before=len(contacts)
        rec=dict(step=it,predicted_log=dt,conic=detail,attempts=[],accepted=0.,entering_full_peak=fine_cost)
        for a in (1.,.55,.3,.16,.08,.035,.012):
            if time.monotonic()-start>6500:break
            vw=np.rint(material.Q*(v+a*dv)).astype(np.int64);v1=vw/material.Q
            q1=np.rint(material.Q*(metric+a*dq))/material.Q
            if chart.integral_det(vw)<=0 or material.positive_metric(q1)<=0:continue
            m0,m1,m2=ray.assemble(held,v1,q1,new,c,a*dc,material,ambient)
            hz=ray.assemble(hot,v1,q1,new,c,a*dc,material,ambient)
            m0,m1,m2=[np.concatenate((m.reshape(-1,2,2),u.reshape(-1,2,2))) for m,u in zip((m0,m1,m2),hz)]
            multiplier,ray_score,spectral_interval=ray.minimum_on_sampled_ray(m0,m1,m2)
            rec['attempts'].append([a,'whole physical ray',multiplier,ray_score,spectral_interval])
            candidates=[]
            for u in sorted(set([multiplier,0.,.25,.5,.75,1.,.5*multiplier,.5+.5*multiplier])):
                l,m=ray.eigen(m0+u*(m1+u*m2));value=ray.maximum_log(l,m)
                if value<fine_cost-8e-7:candidates.append((value,u))
            for predicted,multiplier in sorted(candidates):
                if time.monotonic()-start>6500:break
                c1=c+a*multiplier*dc
                # The smooth time interpolant is convex between adjacent coefficients.
                if post.pr.lip(c1,width)>.55:continue
                new.coeff=c1
                ss=held.evaluate(v1,q1)[0]
                hh=hot.evaluate(v1,q1)[0]
                local=max(hh['peak'],ss['peak'])
                if abs(local-predicted)>3e-9:raise ArithmeticError('quadratic ray disagrees with both fresh six-jet banks')
                if local>=fine_cost-8e-7:
                    rec['attempts'].append([a,'full material tensor',local]);continue
                gg=fe.geometry(c1);saved_gap=gap(geo)
                required=min(.0007,saved_gap-.00002) if saved_gap>0 else saved_gap+min(.0002,-.1*saved_gap)
                mv,_=material.mark(new,v1)
                if gap(gg)<required or mv<.3*gg['diameters'][0] or gg['diameters'][1]<=gg['diameters'][0]:
                    rec['attempts'].append([a,'rolling or displacement',gap(gg),mv,gg['diameters']]);continue
                spans=np.ptp(fe.invariants(c1),axis=0)
                if np.any(spans>scale_area+5e-5):
                    rec['attempts'].append([a,'area and periods',spans.tolist()]);continue
                hm=fe.measure(c1);shift1=hm.translate(material.TIME,shift,12,40);f=hm.price(material.TIME,shift1,12,40)
                if f['value']>den['value']+2e-6 or f['peak_true_mesh_log_range']>den['peak_true_mesh_log_range']+.00010:
                    rec['attempts'].append([a,'whole positive density',f]);continue
                trial_grid=exchange.bank(fine,v1,q1)
                pl=exchange.peaks(fine,trial_grid,16)
                cl,cv,lv=exchange.refine(raw,new,v1,q1,pl)
                verified=max(local,float(trial_grid.max()),float(cv.max()))
                if verified>=fine_cost-8e-7:
                    i=int(np.argmax(cv));contacts=np.unique(np.vstack((contacts,cl[i])),axis=0)
                    rec['attempts'].append([a,'new actual material-time extremum',verified,cl[i].tolist()]);continue
                fine_cost=verified;contacts=np.unique(np.vstack((contacts,cl)),axis=0)
                rec['confirmed_full_peak']=verified
                c,v,metric,shift=c1,v1,q1,shift1;target=target+a*multiplier*dtar;geo,den,peak=gg,f,ss
                history.append(np.r_[c.ravel(),v.ravel(),metric.ravel()]);rec['accepted']=a;rec['physical_scale']=a*multiplier;break
            if rec['accepted']:break
        new.coeff=c;logs.append(rec);print('STEP',it,rec,'kept',peak,geo,den,flush=True)
        if not rec['accepted'] and len(contacts)==known_before:break
    fine=frozen_layout(raw,new,np.linspace(0,.7,81),(chart.grid(113,47)+[.313/113,.411/47])%1)
    fine_metric=fine.evaluate(v,metric)[0]
    audit=Evaluation(new,np.linspace(0,.7,65),168,55,115,55)
    measure=audit.measure(c);full_density=[measure.price(material.TIME,shift,k,n) for k,n in ((6,24),(12,40),(20,48),(28,64))]
    fine_geo=audit.geometry(c);am=np.ptp(audit.invariants(c),axis=0)
    x=chart.grid(96,32);out=frozen_layout(raw,new,np.linspace(0,.7,57),x)
    six=np.array([out.transform(h,v,True).reshape(96,32,6,3) for h in out.hs])
    mid=np.eye(2)+material.symmetric(out.bs.field(metric)[0]);H=out.frame@mid@out.frame.swapaxes(-1,-2)
    marks,mk=material.mark(new,v)
    result=dict(selected_saved_parent=parent_selection,continuous_extremum_search_peak=fine_cost,inherited_chart_bounds=atlas_bounds.quantitative_map(chosen,material.Q),additional_chart_bounds=atlas_bounds.quantitative_map(np.rint(v*material.Q).astype(np.int64),material.Q),initial_density=den0,final_density=den,held65_density=full_density,initial_geometry=geo0,
        final_geometry=geo,held65_geometry=fine_geo,geometry_fine_margin=gap(fine_geo),initial_held_tensor=peak0,
        final_held_tensor=peak,fine81_tensor=fine_metric,modulus_area_65=am.tolist(),initial_free_mark=mark0,
        final_free_mark=marks,witness_index=mk,accepted=len(history),held_geometry_yields_numeric_screen=True)
    np.savez_compressed('joint-world-common-metric-and-positive-charts-on-the-real-torus.npz',
        six=six,phase=out.hs,material=np.rint(v*material.Q).astype(np.int64),common_coeff=np.rint(metric*material.Q).astype(np.int64),
        world=c,time_knots=material.TIME,sites=sites,widths=width,common_metric=H.reshape(96,32,2,2),
        unit=material.Q,reference_times=material.TIME,density_shifts=shift,history=np.asarray(history),earlier_material=chosen,material_time_extrema=contacts,**model.pressure)
    with open('actual-simultaneous-world-material-and-common-tensor-steps.json','w') as f:
        json.dump(dict(summary=result,iterations=logs),f)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
