"""Actual Gauss and one coherent positive-curvature sign on the saved complete small-core image."""
import json
import sys
import numpy as np
from pathlib import Path
import r938_change_the_complete_smaller_core_position_on_its_frozen_independent_radial_metric as base
from r938_refine_the_saved_long_polar_position_using_the_actual_metric_and_ordered_normal_balls import Layout,active_counts
from r938_register_the_two_polar_mirror_jets_and_vary_the_entire_cartesian_disk import TAU

class ActualGaussLayout(Layout):
    def __init__(self,field,r,u,cfg):
        super().__init__(field,r,u,cfg)
        self.target_K=np.repeat(self.g.geometry(self.r)[2],self.nu)
        self.gauss_weight=cfg['actual_gauss_weight'];self.sign_weight=cfg['common_negative_weight']
    def extra(self,G):
        k=G['k'].reshape(-1,2)
        gauss=self.radius**2*(k[:,0]*k[:,1]-self.target_K)
        sign=self.radius*k[:,1]+self.radius**2*self.target_K
        return gauss,sign
    def gauss_row(self,ids,X,G):
        k=G['k'].reshape(-1,2)[ids]
        Jp=self.shape_row(2,ids,X,G);Jn=self.shape_row(3,ids,X,G)
        return self.radius*(k[:,0,None]*Jp-k[:,1,None]*Jn)
    def assess(self,z,jac=False):
        X,G,spatial=self.values(z);values=[];rows=[];read={}
        names=('metric_upper','metric_lower','positive_curvature','negative_curvature','enclosing_radius')
        for kind,key in enumerate(names):
            obs=spatial[kind].ravel();j=int(np.argmax(obs))
            read[key]=dict(excess=obs[j],r=self.r[j//self.nu],u=self.u[j%self.nu])
            if jac:
                ids=active_counts(obs,self.count);values.append(obs[ids])
                rows.append(self.shape_row(kind,ids,X,G))
        gauss,definite=self.extra(G)
        for sign,key in ((1.,'actual_gauss_upper'),(-1.,'actual_gauss_lower')):
            obs=sign*self.gauss_weight*gauss;j=int(np.argmax(obs))
            read[key]=dict(excess=obs[j],raw_normalized=sign*gauss[j],r=self.r[j//self.nu],u=self.u[j%self.nu])
            if jac:
                ids=active_counts(obs,self.count);values.append(obs[ids])
                rows.append(sign*self.gauss_weight*self.gauss_row(ids,X,G))
        allowed=np.flatnonzero(self.target_K>0)
        if len(allowed):
            obs=self.sign_weight*definite[allowed];j=int(allowed[np.argmax(obs)])
            read['common_negative_second_form']=dict(excess=self.sign_weight*definite[j],
                raw_normalized=definite[j],r=self.r[j//self.nu],u=self.u[j%self.nu])
            if jac:
                ids=allowed[active_counts(obs,self.count)];values.append(self.sign_weight*definite[ids])
                rows.append(self.sign_weight*self.shape_row(2,ids,X,G))
        read['normal_balls'],v,J=self.ball_rows(X,G,jac)
        if jac:values.append(v);rows.append(J)
        read['normal_balls'].pop('derivative_pairs',None)
        self.extra_peak_sites=[(float(read[k]['r']),float(read[k]['u'])) for k in ('actual_gauss_upper','actual_gauss_lower','common_negative_second_form') if k in read]
        peaks=np.maximum([x['excess'] for x in read.values()],0.)
        merit=float(max(peaks)+.10*np.linalg.norm(peaks))
        if read['normal_balls']['duplicate_distinct']:merit+=10.
        return merit,read,(np.concatenate(values),np.vstack(rows)) if jac else None

previous_layouts=[]
def dense_layouts(field,cfg,hot):
    global previous_layouts
    hot=list(hot)
    for old in previous_layouts:hot.extend(getattr(old,'extra_peak_sites',[]))
    result=[];knots=np.unique(field.position.sp.t)
    subdivisions=np.ravel([a+(b-a)*np.array([.07,.3,.5,.7,.93])
        for a,b in zip(knots[:-1],knots[1:])])
    for j,(nr,nu) in enumerate(cfg['new_shape_layouts']):
        r=np.unique(np.clip(np.r_[np.linspace(.002,field.r0,7),np.linspace(field.r0,1,nr),
            subdivisions,knots,field.g.radial_breaks,field.r0+field.width,
            np.ravel([[x[0]+a for a in (-.002,0.,.002)] for x in hot]),.997,.9995,.9999],.0001,1.))
        u=TAU*(np.arange(nu)+(.127,.619)[j])/nu
        for a in [0.,np.pi/2,np.pi,3*np.pi/2,*[x[1] for x in hot]]:
            u=np.r_[u,np.mod(a+np.array([-.0043,-.0011,0.,.0011,.0043]),TAU)]
        result.append(ActualGaussLayout(field,r,np.unique(u),cfg))
    previous_layouts=result
    return result

old_direction=base.make_direction
checked=False
def checked_direction(work,z,T,b,cfg,anchor,index):
    global checked
    dz,raw,rec=old_direction(work,z,T,b,cfg,anchor,index)
    if not checked:
        errors=[];magnitudes=[];epsilon=1e-6
        for L in work:
            X,G,_=L.values(z)
            gauss,_=L.extra(G)
            ids=np.unique(np.r_[np.linspace(0,L.size-1,37,dtype=int),active_counts(abs(gauss),19)])
            _,P,_=L.values(z+epsilon*dz);_,M,_=L.values(z-epsilon*dz)
            kp=P['k'].reshape(-1,2);km=M['k'].reshape(-1,2)
            fd=L.radius**2*((kp[ids,0]*kp[ids,1])-(km[ids,0]*km[ids,1]))/(2*epsilon)
            exact=L.gauss_row(ids,X,G)@dz
            errors.append(float(np.max(abs(fd-exact))));magnitudes.append(float(np.max(abs(fd))))
            pos=ids[L.target_K[ids]>0]
            if len(pos):
                fd=L.radius*(kp[pos,1]-km[pos,1])/(2*epsilon)
                exact=L.shape_row(2,pos,X,G)@dz
                errors.append(float(np.max(abs(fd-exact))));magnitudes.append(float(np.max(abs(fd))))
        rec['new_actual_Gauss_and_signed_curvature_derivative_check']=dict(errors=errors,magnitudes=magnitudes,
            centered_step=epsilon,scope='New physical identities, independently differenced on the first new Cartesian direction.')
        if max(errors)>3e-5*(1+max(magnitudes)):
            raise ValueError('The new actual Gauss derivative did not agree with physical differences')
        checked=True
    return dz,raw,rec

old_reports=base.reports
def augmented_reports(field,z,cfg,out,name):
    report=old_reports(field,z,cfg,out,name)
    for row in report['independent']:
        with np.load(out/row['world']['name'],allow_pickle=False) as f:
            r,u,k=f['r'],f['u'],f['principal']
        K=np.broadcast_to(field.g.geometry(r)[2][:,None],k.shape[:-1])
        gauss=k[...,0]*k[...,1]-K
        deficit=cfg['tube_radius']*k[...,1]+cfg['tube_radius']**2*K
        positive=K>0
        def peak(v):
            i,j=np.unravel_index(np.argmax(v),v.shape)
            return dict(value=float(v[i,j]),r=float(r[i]),u=float(u[j]),
                actual_principal=k[i,j].tolist(),target_K=float(K[i,j]),actual_K=float(np.prod(k[i,j])))
        row['actual_gauss_error']=peak(abs(gauss))
        row['common_negative_second_form']=peak(np.where(positive,deficit,-1e100))
        row['wrong_positive_sign_count']=int(np.count_nonzero(positive&(k[...,1]>=0)))
        row['positive_sample_count']=int(np.count_nonzero(positive))
    return report

base.layouts=dense_layouts
base.make_direction=checked_direction
base.reports=augmented_reports

if __name__=='__main__':base.main()
