"""Choose a new physical polar disk on the wide shoulder and return both complete registered boundary jets."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
from types import SimpleNamespace
import numpy as np
from flint import ctx
import r938_select_a_short_true_smyth_disk_and_pay_all_ordered_supports_of_its_registered_wide_shoulder_mouth as guard
import r938_build_the_full_wide_annulus_from_two_registered_families_of_rolling_ball_centers_and_a_smooth_convex_support as hull

def bezier(co,x):
    v=co.copy()
    while len(v)>1:v=(1-x)*v[:-1]+x*v[1:]
    return v[0]

def inward_disk(D,scale,cut,height,orientation):
    # Evaluate the shared nodal primary field. Integrating acceleration avoids subtracting nearly equal position controls.
    scale=float(Fraction(scale));cut=float(Fraction(cut));height=float(Fraction(height))
    arc=D['arc'];nodes=D['coefficients'];s=cut/scale
    if not 0<s<arc[-1] or nodes.shape[0]!=len(arc):raise ValueError('New cut outside returned disk')
    j=int(np.searchsorted(arc,s,side='right')-1);h=arc[j+1]-arc[j];z=(s-arc[j])/h
    P,V,A=nodes[j];Q,W,B=nodes[j+1]
    S=4*(W-V)/h-A-B;M=20*((Q-P)/h-V)/h-4*A-B
    acc=np.stack((A,M-2*S,3*S-M,B));vel=[V]
    for q in acc:vel.append(vel[-1]+h*q/4)
    pos=[P]
    for q in vel:pos.append(pos[-1]+h*q/5)
    cut_out=np.stack((bezier(np.array(pos),z),bezier(np.array(vel),z),bezier(acc,z)))
    keep=arc<s
    ds=np.r_[arc[keep],s]*scale
    v=np.concatenate((nodes[keep],cut_out[None]),axis=0)
    v[:,0]*=scale;v[:,2]/=scale
    v[:,0,0,2]+=height-scale*float(D['height'])
    if orientation:
        waves=np.array([1.,-1j,-1.,1j])[np.arange(v.shape[2])%4]
        v=v[:,:,:,[1,0,2]]*waves[None,None,:,None]*np.array([-1.,1.,1.])
    top=v[-1].copy();top[1]*=-1
    return ds,v,top

def sample(coeff,u):
    k=np.arange(len(coeff[0]));E=np.exp(1j*u[:,None]*k)
    return np.stack([(E*(1j*k)**l)@coeff[i] for i,l in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]).real

def fixed_measure(ends,r,n):
    u=2*np.pi*np.arange(n)/n;fields=[sample(a,u) for a in ends]
    normals=[]
    for _,t,v,*_ in fields:
        z=np.cross(v,t);normals.append(z/np.linalg.norm(z,axis=1)[:,None])
    C=[a[0]-r*v for a,v in zip(fields,normals,strict=True)]
    result=[]
    for j in range(2):
        k=1-j;lo=np.inf;pair=None
        for i in range(0,n,64):
            ids=np.arange(i,min(n,i+64));nrm=normals[j][ids]
            m=np.sum(nrm*C[j][ids],axis=1)[:,None]-nrm@C[k].T
            ii,kk=np.unravel_index(np.argmin(m),m.shape)
            if m[ii,kk]<lo:lo=float(m[ii,kk]);pair=[int(ids[ii]),int(kk)]
        result.append(dict(source=j,margin=lo,pair=pair))
    out=[]
    for (X,T,U,A,M,D),N in zip(fields,normals,strict=True):
        E=np.sum(T*T,axis=1);F=np.sum(T*U,axis=1);G=np.sum(U*U,axis=1)
        h=np.sqrt(G);p=np.mean(h);l=-np.sum(N*D,axis=1)/G
        denom=E*G-F*F
        b0=-np.sum(N*A,axis=1);b1=-np.sum(N*M,axis=1);b2=-np.sum(N*D,axis=1)
        H=(b0*G-2*b1*F+b2*E)/(2*denom);K=(b0*b2-b1*b1)/denom
        true_phiu=(X[:,0]*U[:,1]-X[:,1]*U[:,0])/(X[:,0]**2+X[:,1]**2)
        out.append(dict(angles=n,circumference_radius=float(p),max_E_minus_one=float(np.max(abs(E-1))),
            max_cross=float(np.max(abs(F))),max_G_minus_p_squared=float(np.max(abs(G-p*p))),
            minimum_transverse_curvature=float(l.min()),maximum_absolute_principal=float(np.max(abs(H)+np.sqrt(np.maximum(0,H*H-K)))),
            min_physical_azimuth_derivative=float(true_phiu.min()),normal_z=[float(N[:,2].min()),float(N[:,2].max())],
            minimum_z=float(X[:,2].min()),maximum_z=float(X[:,2].max()),maximum_absolute_radial_height_derivative=float(abs(T[:,2]).max()),
            stored_frame_normal_residual=float(np.max(abs(np.sum(N*T,axis=1))))))
    return result,out

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,required=True,type=Path)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];root=a.out;root.mkdir(exist_ok=True)
    start=time.perf_counter_ns();ctx.prec=152
    doc=dict(status='starting',directed=[],finite_ends=[],zero_old_evolutions=0,old_rolling_positions=0,old_support_pairs=0,
             new_lower_self_comparison='Only the lower rim and new contracted radii. Reuse each resolved parent cell at every finer angular level.')
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        q=root/'partial.tmp';q.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n');q.replace(root/'summary.json')
    def load(g,k):
        v=cfg[g][k];raw=(a.input/g/v['name']).read_bytes()
        if len(raw)!=v['bytes'] or hashlib.sha256(raw).hexdigest()!=v['sha256']:raise ValueError('Changed '+g+'/'+k)
        if v['name'].endswith('.json'):return json.loads(raw)
        with np.load(a.input/g/v['name'],allow_pickle=False) as N:return {j:N[j] for j in N.files}
    def npz(name,**kw):
        p=root/name;np.savez_compressed(p,**kw);data=p.read_bytes()
        return dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    save()
    try:
        proof=load('hull','summary');state=load('wide_network','selected');disk=load('disk','state')
        if proof['status']!='complete_without_admitted_new_world' or proof['world_reference']!=cfg['wide_network']['selected'] or len(proof['world_trials'])!=11:
            raise ValueError('Different preceding upper-rim obstruction')
        if max(proof['rolling_support'][2]['rows'][0]['ordered'][2]['actual_negative_midpoint_upper'][:1])>-.9:
            raise ValueError('No exclusion of the previous convex upper support')
        nodes=state['nodes'];Y=SimpleNamespace(nodes=nodes,modes=np.arange(nodes.shape[2]))
        doc.update(status='checking changed caps',parent_world=proof['world_reference'],parent_disk=cfg['disk']['state'])
        save();eligible=[]
        for raw in o['radii']:
            rq=Fraction(raw);previous=None;final=None
            for n in o['resolutions']:
                final,remain=guard.record_level(Y,n,rq,previous,o)
                cuts=final.pop('whole_disks')
                final['number_of_continuous_disk_choices']=len(cuts)
                final['passing_cross_comparisons']=sum(t['all_cross_orders'] for t in cuts)
                final['best_cross_at_each_scale']={s:max((float(Fraction(z['physical_cut'])) for z in cuts if z['physical_scale']==s and z['all_cross_orders']),default=0.) for s in o['scales']}
                doc['directed'].append(final);save()
                if final['support']['negative_midpoint']:break
                cond=final['curvature'];supports=final['support']['all_left_self_supports']
                good_shape=min(cond['positive_auxiliary_margin'],cond['original_shape_below_bound'],cond['original_shape_above_negative_bound'])>0
                if supports and good_shape:break
                previous=remain
            path=root/('all-true-disk-cuts-'+str(rq).replace('/','-')+'.json')
            path.write_text(json.dumps(cuts,allow_nan=False)+'\n');buf=path.read_bytes()
            final['cuts_file']=dict(name=path.name,bytes=len(buf),sha256=hashlib.sha256(buf).hexdigest())
            truth=final['support']['all_left_self_supports'] and min(final['curvature'][w] for w in
                    ('positive_auxiliary_margin','original_shape_below_bound','original_shape_above_negative_bound'))>0
            if not final['support']['negative_midpoint']:
                for t in cuts:
                    if t['all_cross_orders']:
                        cov=Fraction.from_float(float(t['full_hull_origin_upper']))<rq*5
                        # Any certified whole mouth ranks ahead of a finite-only shoulder; maximize actual physical cut within that tier.
                        eligible.append(((int(truth and cov),int(truth),int(cov),Fraction(t['physical_cut']),
                               min(t['left_to_entire_disk'],t['entire_disk_to_left']),-Fraction(t['physical_scale'])),
                               raw,t,truth,cov))
            save()
        if not eligible:
            doc['status']='completed_without_compatible_cross_support';save();return
        _,r,sel,certified,diam=max(eligible,key=lambda q:q[0])
        doc.update(selected_true_disk=sel,auxiliary_radius=r,complete_left_self_and_curvature=bool(certified),
             hull_origin_under_five_r=diam,status='recording actual finite boundary data')
        save();left=nodes[0]
        for turn in (0,1):
            arc,co,right=inward_disk(disk,sel['physical_scale'],sel['physical_cut'],sel['pole_height'],turn)
            both=np.zeros((2,3,max(left.shape[1],right.shape[1]),3),complex)
            both[0,:,:left.shape[1]]=left;both[1,:,:right.shape[1]]=right
            pair,stats=fixed_measure(both,float(Fraction(r)),o['actual_angles'])
            file=npz('wide-registered-smaller-smyth-mouth-and-real-disk-%d.npz'%turn,rim=both,arc=arc,
                     disk_nodes=co,scale=float(Fraction(sel['physical_scale'])),cut=float(Fraction(sel['physical_cut'])),
                     height=float(Fraction(sel['pole_height'])),quarter=turn)
            doc['finite_ends'].append(dict(quarter=turn,ordered_cross=pair,end_fields=stats,file=file))
            save()
        chosen=max(doc['finite_ends'],key=lambda x:min(q['margin'] for q in x['ordered_cross']))
        doc.update(status='complete',selected_port=chosen['file'],quarter=chosen['quarter'],
             scope='The lower rim and upper disk in the directed support test are respectively a finite Fourier position and the true analytic scaled dyadic-parameter Smyth disk. The separate stored scaled disk Hermite data are measured in both finite poses. No new complete carrier or common spatial metric is inferred from these boundary tests.')
        save()
    except BaseException as exc:
        doc['status']='failure';doc['error']=repr(exc);save();raise
if __name__=='__main__':main()
