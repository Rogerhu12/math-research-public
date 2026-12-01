"""Choose finite curvature repairs and wide cylindrical bends using common material labels and measured normal partners."""
import numpy as np
from r940b_osculating_cylinder_maps_and_their_full_spatial_two_jets import OsculatingCylinder,apply_sequence,install
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import both_directions,support
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def geometry(y,h,D,pairs):
    T=y[:,1:3];L=np.linalg.inv(np.linalg.cholesky(h));A=L@T
    I=T@T.swapaxes(1,2);C=np.linalg.inv(np.linalg.cholesky(I));frame=C@T
    n=np.cross(frame[:,0],frame[:,1]);b=(y[:,3:]@n[:,:,None])[:,:,0]
    sh=C@b[:,[0,1,1,2]].reshape(-1,2,2)@C.swapaxes(1,2)
    k=.1*D*np.max(abs(np.linalg.eigvalsh(sh)),axis=1)
    err=np.max(abs(np.linalg.eigvalsh(A@A.swapaxes(1,2))-1.),axis=1)
    if pairs.size:
        i,j=pairs.T;d=y[j,0]-y[i,0];ball=np.max(.2*D*abs(np.sum(n[i]*d,axis=1))-np.sum(d*d,axis=1))
    else:ball=0.
    return err,k,float(ball)


class Sample:
    def __init__(self,rows,times,h,D,pairs,wide):
        self.rows=rows;self.times=times;self.h=h;self.D=D;self.pairs=pairs
        xc=rows[0][:,0]
        self.forces={};self.force_reports={}
        for name,z in (('selected',rows[-1][:,0]),('wide',wide[:,0])):
            a,b=both_directions(xc,z,D);self.forces[name]=a;self.force_reports[name]=b
        self.target=wide
    def distribution(self,y):
        x=self.rows[0][:,0]
        return [[float(support(w,y,x)[0] if back else support(w,x,y)[0])/self.D
                 for back,w in source] for source in self.forces.values()]
    def at(self,series):
        return [apply_sequence(y,t,series) for t,y in zip(self.times,self.rows,strict=True)]
    def assess(self,ys):
        worst_k=0.;worst_e=0.;ball=-np.inf;sq=0.;point=None
        for i,(t,y) in enumerate(zip(self.times,ys,strict=True)):
            e,k,b=geometry(y,self.h,self.D,self.pairs)
            v=float(k.max());j=int(np.argmax(k))
            if v>worst_k:worst_k=v;point=(i,j)
            sq+=np.mean(np.maximum(k-.95,0.)**2);worst_e=max(worst_e,float(e.max()));ball=max(ball,b)
        loads=self.distribution(ys[-1][:,0]);best=max(0.,float(np.max(loads)))
        defect=max(0.,ball/self.D**2)
        row=dict(eta=worst_e,curvature=worst_k,ball=ball,active_curvature_site=point,loads_over_sampled_diameter=loads,
                 curvature_tail=float(np.sqrt(sq/len(self.times))),usable_absolute_load_ratio=best)
        return row
    def objective(self,row,macro):
        return (row['eta']+3.*max(0.,row['curvature']-1.)+row['curvature_tail']+
                60.*max(0.,row['ball'])/self.D**2+macro*max(0.,.30-row['usable_absolute_load_ratio']))


@measured('B0_composed_local_Fermi_cylinders_on_actual_sides_of_inherited_curvature_maxima')
def repairs(sample,max_steps=10):
    series=[];ys=sample.rows;rows=[]
    for i in range(max_steps):
        old=sample.assess(ys);loss=sample.objective(old,1.5);hits=[]
        for it,(t,y) in enumerate(zip(sample.times,ys,strict=True)):
            if t<=0.:continue
            _,k,_=geometry(y,sample.h,sample.D,sample.pairs)
            for j in np.argsort(k)[-4:]:
                if k[j]>.98:hits.append((float(k[j]),it,int(j)))
        centers=[]
        for strength,it,j in sorted(hits,reverse=True):
            X=ys[it][j,0];time=sample.times[it]
            if all(abs(time-t)>.19 or np.linalg.norm(X-x)>.035*sample.D for x,t in centers):
                centers.append((X,time))
            else:continue
            if len(centers)>=4:break
        if not centers:break
        options=[]
        for x,t in centers:
            it=sample.times.index(t);j=int(np.argmin(np.linalg.norm(ys[it][:,0]-x,axis=1)))
            for width in (.013,.032,.071):
                for goal in (.965,.84):
                    change=install(ys[it][j],t,sample.D,width,goal,True)
                    if change is None:continue
                    zz=[change.apply(y,tt) for y,tt in zip(ys,sample.times,strict=True)]
                    report=sample.assess(zz);score=sample.objective(report,1.5)
                    options.append((score,change,report,(it,j)))
        if not options:break
        score,chosen,r,site=min(options,key=lambda z:z[0])
        rows.append(dict(before=old,proposed=r,time_and_local_site=site,objective_before=loss,objective_after=score))
        if score>=loss-1.e-12:break
        series.append(chosen);ys=[chosen.apply(y,t) for y,t in zip(ys,sample.times,strict=True)]
    return series,rows


@measured('B0_finite_circular_bends_chosen_by_both_bidirectional_material_loads_and_true_spatial_neighborhoods')
def broad(sample,base,max_steps=3):
    y0=sample.rows[0][:,0];cen=y0.mean(axis=0)
    _,_,axes=np.linalg.svd(y0-cen,full_matrices=False);forms=[];used=[]
    for back,w in sample.forces['wide']:
        for j in np.argsort(np.linalg.norm(w,axis=1))[-8:][::-1]:
            if np.linalg.norm(w[j])<1.e-10:continue
            if any(np.linalg.norm(y0[j]-x)<.08*sample.D for x in used):continue
            used.append(y0[j]);forms.append((int(j),w[j]/np.linalg.norm(w[j])))
    if not forms:forms=[(int(np.argmax((y0-cen)@a)),axes[(i+1)%3]) for i,a in enumerate(axes)]
    series=list(base);ys=sample.at(series);history=[];best_wide=None
    for it in range(max_steps):
        ranked=[]
        for anchor,n0 in forms[:8]:
            for e in axes:
                n=n0-e*(n0@e);norm=np.linalg.norm(n)
                if norm<.08:continue
                n=n/norm
                for shift in (0.,.32):
                    center=ys[-1][anchor,0]+shift*(cen-ys[-1][anchor,0])
                    for R in (.80*sample.D,1.40*sample.D):
                        for angle in (-2.8,-1.1,1.1,2.8):
                            op=OsculatingCylinder(center,e,n,0.,angle/R,R,time=1.,width=1.)
                            end=op.apply(ys[-1],1.)
                            vals=sample.distribution(end[:,0]);motion=float(np.max(vals))
                            ranked.append((motion,op,anchor))
        if not ranked:break
        # Keep distinct bending amplitudes, both torque signs and spatial locations for the full field read.
        diverse=[];signatures=set()
        for motion,op,j in sorted(ranked,key=lambda v:-v[0]):
            token=(j,int(np.argmax(abs(axes@op.e))),int(np.sign(op.k1)),round(abs(op.k1)*op.radius,3))
            if token in signatures:continue
            signatures.add(token);diverse.append(op)
            if len(diverse)==20:break
        offers=[]
        for op in diverse:
            for gain in (.22,.60,1.):
                q=OsculatingCylinder(op.center,op.e,op.n,op.k0,op.k1*gain,op.radius,time=1.,width=1.)
                raw=[q.apply(y,t) for y,t in zip(ys,sample.times,strict=True)]
                z=sample.assess(raw);loss=sample.objective(z,9.)
                offers.append((loss,q,z))
                if z['usable_absolute_load_ratio']>=.295 and (best_wide is None or loss<best_wide[0]):
                    best_wide=(loss,series+[q],z)
        loss,q,z=min(offers,key=lambda o:o[0]);old=sample.assess(ys)
        history.append(dict(before=old,best=z,objective_before=sample.objective(old,9.),objective_after=loss))
        if loss>=sample.objective(old,9.)-1.e-12:break
        series.append(q);ys=[q.apply(y,t) for y,t in zip(ys,sample.times,strict=True)]
    return series,(best_wide[1] if best_wide is not None else None),history
