"""Select actual rectifying-strip and transition changes on the retained B7 body."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from r940b_finite_rectifying_circles_and_complete_fixed_material_transition_jets import Donor,Sewn
from r940b_rectifying_sleeve_macro_support_diameter_and_inner_ball_center_rows import macros
from r940b_full_spatial_minimax_and_two_true_material_maps_on_the_distributed_state import restore
from r940b_select_a_complete_positive_radial_metric_and_an_actual_spatial_shape import rules
from r940b_normalized_hoops_center_velocity_and_nonplanar_same_material_solve import parent
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import MATERIAL,target
from r940b_true_meridional_clock_and_integrated_polar_spatial_repair import simple
from r940b_whole_sleeve_spatial_projection_and_actual_signed_ball_replay import enlarged
from r940b_actual_folded_end_caps_and_independent_tube_shoulder_traces import geometry_all_angles
from r940c_actual_inverse_radius_and_physical_principal_curvature_recovery import SavedJets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,listify,measured


class World:
    def __init__(self,parent,fields,x):
        self.parent=parent;self.fields=fields;self.x=x
    def six(self,k,t,p):
        Y=self.parent.six(k,t,p)
        if k!='tube':return Y
        Z=Y.copy()
        for a,c in zip(self.fields,self.x,strict=True):
            if c:Z+=c*a.field(k,t,p,Y)
        return Z


@measured('new_rectifying_carriers_sewn_to_actual_material_latitudes')
def build(w):
    bank=[];info=[]
    for c,spans in ((1.625,(1.18,1.52)),(3.75,(1.45,2.29)),(4.7734375,(1.2,1.61))):
        for n,vertical,rescale in ((4,.7,False),(9,1.,True)):
            try:d=Donor(w,c,n,vertical,rescale)
            except ValueError as exc:
                info.append(dict(t=c,order=n,error=str(exc)));continue
            for span in spans:
                core=.30 if span<1.5 else .50
                b=Sewn(d,core,span);bank.append(b)
                info.append(dict(index=len(bank)-1,core=core,span=span,**d.info))
    return bank,info


def spectrum(Y,g):
    A=Y[:,1:3]/np.sqrt(g)[:,:,None]
    e,U=np.linalg.eigh(A@A.swapaxes(1,2))
    return A,e,U


def curv(Y):
    T=Y[:,1:3];cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1)
    N=cross/area[:,None];I=T@T.swapaxes(1,2)
    H=np.einsum('ni,nji->nj',N,Y[:,[3,4,4,5]]).reshape(-1,2,2)
    W=np.linalg.inv(np.linalg.cholesky(I))
    k,U=np.linalg.eigh(W@H@W.swapaxes(1,2))
    return k,np.transpose(W.swapaxes(1,2)@U,(0,2,1)),N,T,area


def curv_col(Y,Z,C):
    k,v,N,T,area=C
    dn=np.cross(Z[:,1],T[:,1])+np.cross(T[:,0],Z[:,2])
    dn=(dn-N*np.sum(N*dn,axis=1)[:,None])/area[:,None]
    di=Z[:,1:3]@T.swapaxes(1,2);di+=di.swapaxes(1,2).copy()
    h=(np.einsum('ni,nji->nj',dn,Y[:,[3,4,4,5]])+
       np.einsum('ni,nji->nj',N,Z[:,[3,4,4,5]])).reshape(-1,2,2)
    return np.einsum('nki,nij,nkj->nk',v,h,v)-k*np.einsum('nki,nij,nkj->nk',v,di,v)


@measured('measured_B7_tube_metric_curvature_and_macroscopic_plane_rows')
def system(w,fields,groups,geom):
    metric=[];values=[];physical=[];bounds=[]
    axis=np.asarray(geom['held_axis']);opposite=axis*np.array([-1.,-1.,1.])
    witness=np.asarray(geom['witness']);limit=witness@axis-.3*geom['sampled_D']
    tau=geom['tau']
    for group in groups:
        for k,t,p,g in group:
            if k!='tube':continue
            Y=w.six(k,t,p);A,e,U=spectrum(Y,g);C=curv(Y)
            eta=np.max(abs(e-1),axis=1)
            a=np.unique(np.r_[np.argsort(eta)[-520:],np.argsort(np.max(abs(C[0]),axis=1))[-180:],
                               np.argsort(Y[:,0]@opposite)[-100:],np.linspace(0,len(t)-1,185,dtype=int)])
            t,p,g,Y=t[a],p[a],g[a],Y[a];A,e,U=spectrum(Y,g);C=curv(Y)
            m=[];ds=[];ps=[]
            for f in fields:
                Z=f.field(k,t,p,Y)
                dT=Z[:,1:3]/np.sqrt(g)[:,:,None];h=dT@A.swapaxes(1,2)
                dh=h+h.swapaxes(1,2)
                m.append(np.einsum('nia,nij,nja->na',U,dh,U))
                ds.append(tau*curv_col(Y,Z,C))
                ps.append(Z[:,0]@opposite)
            metric.append(np.stack(m,-1).reshape(-1,len(fields)));values.append((e-1).ravel())
            dcurv=np.stack(ds,-1).reshape(-1,len(fields));base=(tau*C[0]).ravel()
            physical.extend((dcurv,-dcurv,np.stack(ps,-1)))
            bounds.extend((.985-base,.985+base,limit-Y[:,0]@opposite))
    return np.vstack(metric),np.concatenate(values),np.vstack(physical),np.concatenate(bounds)


@measured('finite_strip_mixtures_under_spectral_curvature_and_opposite_support_constraints')
def paths(system_rows):
    M,e,H,h=system_rows;size=M.shape[1]
    X=np.vstack((M,-M,H));extra=np.r_[-np.ones(2*len(M)),np.zeros(len(H))]
    A=np.column_stack((X,extra));b=np.r_[-e,e,h]
    choices=[]
    for lower,upper in ((0.,.85),(-.10,.55),(-.22,.38),(0.,.24)):
        ans=linprog(np.r_[np.zeros(size),1.],A_ub=A,b_ub=b,bounds=[(lower,upper)]*size+[(0,None)],method='highs')
        if ans.success and np.max(abs(ans.x[:-1]))>1.e-6:
            choices.append((ans.x[:-1],dict(method='metric and both signed principal rows',prediction=ans.fun)))
    for j in range(size):
        x=np.zeros(size);x[j]=1.
        choices.append((x,dict(method='individual complete sewn strip',index=j)))
    return choices


@measured('actual_finite_two_tangent_Gram_on_tube_for_every_large_and_short_strip_step')
def rank(w,bank,ops,groups,base):
    coeff=[];meta=[]
    for x,m in ops:
        for gain in (1.,.6,.3,.13,.055,.017):
            coeff.append(gain*x);meta.append(dict(gain=gain,**m))
    coeff=np.asarray(coeff)
    result=np.repeat(np.array([max([0.]+[x for k,x in patch.items() if k!='tube']) for patch in base])[:,None],len(coeff),axis=1)
    for ig,group in enumerate(groups):
        for k,t,p,g in group:
            if k!='tube':continue
            for off in range(0,len(t),1300):
                sl=slice(off,off+1300);tt,pp,gg=t[sl],p[sl],g[sl]
                Y=w.six(k,tt,pp);T=Y[:,1:3]/np.sqrt(gg)[:,:,None]
                cols=np.stack([b.field(k,tt,pp,Y)[:,1:3]/np.sqrt(gg)[:,:,None] for b in bank],axis=-1)
                for j in range(0,len(coeff),6):
                    d=np.einsum('ntdi,bi->bntd',cols,coeff[j:j+6],optimize=True)+T
                    h0=np.sum(d[:,:,0]**2,-1)-1;h1=np.sum(d[:,:,1]**2,-1)-1;h2=np.sum(d[:,:,0]*d[:,:,1],-1)
                    v=.5*(abs(h0+h1)+np.hypot(h0-h1,2*h2))
                    result[ig,j:j+len(d)]=np.maximum(result[ig,j:j+len(d)],np.max(v,axis=1))
    order=np.argsort(result.max(0));return coeff,meta,result,order


@measured('actual_fixed_BP_metric_error_by_patch_to_retain_all_unmoved_regions')
def frozen_peaks(w,groups):
    out=[]
    for g in groups:
        m={}
        for k,t,p,metric in g:
            Y=w.six(k,t,p);_,e,_=spectrum(Y,metric)
            m[k]=max(m.get(k,0.),float(np.max(abs(e-1))))
        out.append(m)
    return out


def main(src,out):
    f=next(src.rglob('r940b-released-radial-design-and-physical-state.npz'))
    prev=json.loads(f.with_name('summary.json').read_text())
    if not prev.get('complete') or prev['original_frozen_B']!=MATERIAL or prev.get('accepted_new_target_for_separate_fixed_metric_followup') or len(prev['accepted_design_updates'])!=1 or prev['accepted_design_updates'][0]['spatial']:
        raise ValueError('expected the seven-body physical parent and its unselected radial proposal')
    w,arr=restore(f);out.mkdir(parents=True,exist_ok=True)
    st=dict(source_run=46473206444,previous_spatial=7,previous_material_maps=3,material=MATERIAL,complete=False,
            accepted=[],rounds=[],prior_exclusive_ns=prev['exclusive_scientific_ns'],continuous_metric_verified=False,continuous_reach_verified=False)
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(z['exclusive_ns'] for z in SCIENCE.values())
        tmp=out/'summary.partial';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json')
        np.savez_compressed(out/'r940b-true-rectifying-sleeves-and-complete-physical-state.npz',**arr)
    try:
        gs=make_rules();w=SavedJets(w,gs)
        first=simple(w,gs);geo=enlarged(w,first,107)
        st['initial']=dict(rows=first,geometry=geo);save()
        for it in range(2):
            fields,info=build(w);rec=dict(donors=info,checked=[]);st['rounds'].append(rec);save()
            if not fields:rec['exit']='no usable positive rectifying lift';break
            fs=frozen_peaks(w,gs)
            A,e,H,h=system(w,fields,[gs[0],gs[2],gs[-2],gs[-1]],geo)
            Hm,hm,rec['macroscopic_rows']=macros(w,fields,first,geo)
            ops=paths((A,e,np.vstack((H,Hm)),np.r_[h,hm]))
            coeff,meta,est,order=rank(w,fields,ops,gs,fs)
            rec['ranked']=[dict(i=int(i),eta=est[:,i],controls=coeff[i],method=meta[i]) for i in order[:16]];save()
            old=max(z['eta'] for z in first);keep=None
            for i in order:
                mx=float(est[:,i].max())
                if mx>=old-1.e-6 or len(rec['checked'])>=12:break
                # Diversify the trials if a whole nonzero donor is null on these rules.
                if any(np.max(abs(coeff[i]-np.asarray(x['controls'])))<1.e-8 for x in rec['checked']):continue
                ww=World(w,fields,coeff[i]);rows=simple(ww,gs);g=enlarged(ww,rows,107);g2=geometry_all_angles(ww,rows)
                if max(abs(z['eta']-x) for z,x in zip(rows,est[:,i],strict=True))>2.e-7:
                    raise ArithmeticError('full position and finite rectifying predictions disagree')
                measured=dict(i=int(i),controls=coeff[i],method=meta[i],rows=rows,geometry=g,second_geometry=g2)
                rec['checked'].append(measured);save()
                if g['passed'] and g2['passed']:
                    w=SavedJets(ww,gs);first=rows;geo=g;keep=i;break
            if keep is None:rec['exit']='no improving sewn three-metric and physical trial';break
            tag=str(it);arr['rectify_control_'+tag]=coeff[keep]
            arr['rectify_rule_'+tag]=np.array([[f.donor.tstar,len(f.donor.coeff),f.donor.info['vertical'],int(f.donor.scaled),f.core,f.span] for f in fields])
            for j,fld in enumerate(fields):
                nm=tag+'_'+str(j);arr['rectify_donor_spectrum_'+nm]=fld.donor.coeff
                for attr in ('g','W','q','ell','clock'):
                    obj=getattr(fld.donor,attr);arr['rectify_'+attr+'_knots_'+nm]=obj.x;arr['rectify_'+attr+'_co_'+nm]=obj.c
                arr['rectify_provenance_'+nm]=np.r_[fld.donor.center,fld.donor.sign,fld.donor.a,fld.donor.vmax]
            st['accepted'].append(dict(spatial=True,material=False,rows=rows,geometry=g,controls=coeff[keep]));save()
        hold=make_holdout();hr=simple(w,[hold])[0];geo=enlarged(w,first+[hr],117)
        st.update(complete=True,final=first,held_out=hr,geometry=geo)
    except Exception as exc:st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('complete','error','accepted','held_out','geometry','exclusive_scientific_ns')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


@measured('new_and_retained_rules_on_the_original_B_material')
def make_rules():
    return rules()+[parent.Rule(89,211,.57).blocks,parent.Rule(105,241,.613).blocks]


@measured('fresh_material_rule_after_all_strip_decisions')
def make_holdout():
    return parent.Rule(119,269,.354).blocks


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();main(a.source,a.out)
