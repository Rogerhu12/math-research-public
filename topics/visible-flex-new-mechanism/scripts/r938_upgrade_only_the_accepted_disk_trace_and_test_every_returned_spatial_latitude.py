"""Keep the accepted 43c557 bridge, change only its disk trace, and test entire spatial latitudes."""
import argparse
import json
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly

import r938_fit_a_complete_wide_sphere_with_the_full_positive_disk_clamped_at_its_physical_rim as hard
import r938_continue_the_same_shallow_Smyth_disk_by_radial_series_and_high_order_registered_transport as high

old=hard.previous
dot=old.dot


def restore_disk(path):
    # Only certified returned three radial traces/Cartesian Fourier coefficients are read.
    with np.load(path,allow_pickle=False) as z:
        disk=high.RefinedDisk.__new__(high.RefinedDisk)
        disk.arc=z['arc'];disk.co=z['coefficients']
        disk.rim=float(z['rim']);disk.L=float(z['clip_limit']);disk.clip_start=float(z['clip_start'])
        disk.extension_linear=float(z['ext_linear']);disk.extension_width=float(z['ext_width'])
        disk.polar_curvatures=z['polar'];disk.height=float(z['height'])
    h=np.diff(disk.arc)[:,None,None];v=disk.co
    poly=np.stack([v[:-1,0],v[:-1,0]+h*v[:-1,1]/5,v[:-1,0]+2*h*v[:-1,1]/5+h*h*v[:-1,2]/20,
                   v[1:,0]-2*h*v[1:,1]/5+h*h*v[1:,2]/20,v[1:,0]-h*v[1:,1]/5,v[1:,0]])
    disk.harm=np.arange(v.shape[2]);disk.poly=BPoly(poly,disk.arc,extrapolate=False)
    return disk


def lift(jets,t,u,B,width,original,refined):
    out=[x.copy() for x in jets];inside=t>=B
    between=(t>B-width)&~inside
    audit=dict(interior_nodes=int(between.sum()),disk_nodes=int(inside.sum()),clip_count=0)
    if between.any():
        sites=t[between];raw=[a[between] for a in jets];delta=[np.zeros_like(a) for a in raw]
        for m,b in ((1,6.),(2,-8.),(3,3.)):
            at=B+m*(B-sites)
            if at.max()>=hard.END:raise ValueError('Three-reflection continuation crossed the physical pole')
            plus=refined.eval(at,u,hard.END,1.);minus=original.eval(at,u,hard.END,1.)
            for i,(dt,du) in enumerate(hard.ORDERS):delta[i]+=b*(-m)**dt*(plus[i]-minus[i])
        capped,raw_r,nclip=high.radius_clip(hard.plus(raw,delta),refined.clip_start,refined.L)
        weight=hard.transition(sites,B-width,B)
        ready=hard.plus(raw,hard.multiply(weight,[v-z for v,z in zip(capped,raw,strict=True)]))
        for target,part in zip(out,ready,strict=True):target[between]=part
        audit.update(clip_count=nclip,uncapped_max_radius=raw_r)
    if inside.any():
        updated=refined.eval(t[inside],u,hard.END,1.)
        archived=original.eval(t[inside],u,hard.END,1.)
        audit['parent_hard_map_minus_native_original']=[float(np.linalg.norm(a[inside]-b,axis=-1).max())
                                                        for a,b in zip(jets,archived,strict=True)]
        if max(audit['parent_hard_map_minus_native_original'])>2e-8:
            raise ValueError('The retained donor differs from the old finite hard-patch definition')
        for target,part in zip(out,updated,strict=True):target[inside]=part
    audit['changed_six_maxima']=[float(np.linalg.norm(a-b,axis=-1).max()) for a,b in zip(out,jets,strict=True)]
    return out,audit


def deriv(f,mode):
    n=f.shape[0];h=2*np.pi/n
    if mode=='spectral':
        k=np.fft.rfftfreq(n)*n
        if n%2==0:k[-1]=0.
        factors=(1j*k).reshape((-1,)+(1,)*(f.ndim-1))
        return np.fft.irfft(factors*np.fft.rfft(f,axis=0),n=n,axis=0)
    # Centered sixth order, differentiated in the *source* angle at fixed t.
    return sum(w*(np.roll(f,-j,axis=0)-np.roll(f,j,axis=0))
               for j,w in ((1,45.),(2,-9.),(3,1.)))/(60*h)


def detailed(r,K,intervals):
    k,speed,nF,bF,u,theta=r
    out={}
    if min(k)<1e-6:
        return dict(scope='Frenet chart meets a small-curvature sample',minimum_k=k.min())
    for mode in ('spectral','sixth'):
        # The stored jets refer to the true material theta. Recover ds/du_source
        # for these two angular derivatives using its actual increasing lift.
        jac=1+deriv(theta-u,mode);ds=speed*jac
        if min(ds)<=0:raise ValueError('Nonpositive sampled change to source arclength')
        ks=deriv(k,mode)/ds
        tau=-dot(deriv(bF,mode),nF)/ds
        edge=np.linspace(0,float(k.min()),intervals+1)
        lower=edge[:-1,None];upper=edge[1:,None]
        rlo=np.sqrt(np.maximum(0.,k*k-upper**2))
        rhi=np.sqrt(np.maximum(0.,k*k-lower**2))
        d0=lower*abs(ks)/np.maximum(1e-290,k*rhi)
        d1=upper*abs(ks)/np.maximum(1e-290,k*rlo)
        penalty=np.maximum.reduce([np.zeros_like(d0),d0-abs(tau),abs(tau)-d1])
        # At the characteristic branch endpoint this row is omitted from the
        # torsion test. Else independent signs at each point enlarge feasibility.
        penalty=np.where(upper>=k[None,:]-1e-13,0.,penalty)
        cell_peak=np.max(np.hypot(rlo,penalty),axis=1)
        best=int(np.argmin(cell_peak));possible=np.flatnonzero(cell_peak<=K+1e-9)
        out[mode]=dict(min_abs_theta_jacobian=jac.min(),k_s_abs_max=abs(ks).max(),torsion_abs_max=abs(tau).max(),
             relaxed_frenet_peak_lower=cell_peak[best],c_abs_bin=edge[best:best+2],
             remaining_bins_at_required_K=len(possible),
             hull_of_remaining_bins=edge[[possible[0],possible[-1]+1]] if len(possible) else None)
    return out


def read_class(label,maps,root,cfg,folder,disks,save_lift=False):
    rows={};curve={};exports=[];layout=[]
    prefix=cfg['physical_prefix'];pole=disks[1].polar_curvatures
    maxima=dict(k=[max(prefix['k'],max(abs(pole))),None],
                D=[max(prefix['D_lower'],2*disks[1].height),None],flow=[.23*(disks[1].height-hard.R),None])
    shared=[prefix['common'],None];phase=[prefix['phase'],None];data={}
    original,refined=disks;B=hard.END-original.rim
    for j,ref in enumerate(maps):
        with np.load(old.checked(root,ref),allow_pickle=False) as a:
            t=a['t'];u=a['source_u'] if 'source_u' in a else a['u']
            theta=a['material_theta'] if 'material_theta' in a else np.broadcast_to(u,(len(t),len(u)))
            p=a['p'].ravel();jets=[a[name] for name in hard.FIELDS]
        if not np.allclose(u,u[0]+2*np.pi*np.arange(len(u))/len(u),atol=2e-13,rtol=0):
            raise ValueError('Expected one whole uniformly sampled source circle')
        rec=dict(layout=j,shape=[len(t),len(u)])
        if save_lift:
            if np.max(abs(theta-u))>1e-13:raise ValueError('43c557 in a different material angle')
            jets,rec['lift']=lift(jets,t,u,B,cfg['width'],original,refined)
            exports.append(old.record(folder/f'upgraded-43-position-{j}.npz',t=t,u=u,p=p,**dict(zip(hard.FIELDS,jets,strict=True)),
                  pole=[0.,0.,refined.height],pole_shape=pole,pole_cartesian_stretches=[1.,1.]))
        y=hard.tensors(jets,p,False)
        for key,target,ext in [('k','k',np.argmax),('Dminus','D',np.argmax),('flow','flow',np.argmin)]:
            a,b=np.unravel_index(ext(y[key]),y[key].shape);value=float(y[key][a,b])
            if (key=='flow' and value<maxima[target][0]) or (key!='flow' and value>maxima[target][0]):
                maxima[target]=[value,[j,float(t[a]),float(u[b]),float(theta[a,b])]]
        U,UU=jets[2],jets[5];v=np.linalg.norm(U,axis=-1);e=U/v[...,None]
        normal=UU-e*dot(e,UU)[...,None];nn=np.linalg.norm(normal,axis=-1)
        k=nn/v**2
        for i,time0 in enumerate(t):
            loc=float(time0);tc=theta[i]
            rows.setdefault(loc,[]).append((y['e'][i],y['f'][i]*p[i],y['g'][i]*p[i]**2,tc))
            mn,mx=int(k[i].argmin()),int(k[i].argmax())
            row=curve.setdefault(loc,dict(mn=np.inf,mx=-np.inf))
            if k[i,mn]<row['mn']:row.update(mn=float(k[i,mn]),lo=[j,float(u[mn]),float(tc[mn])])
            if k[i,mx]>row['mx']:row.update(mx=float(k[i,mx]),hi=[j,float(u[mx]),float(tc[mx])])
            # Keep actual geometrical tangent/normal arrays only for the densest
            # whole-circle reading at each physical t.
            if loc not in data or len(data[loc][0])<len(u):
                nF=normal[i]/np.maximum(nn[i,:,None],1e-290)
                data[loc]=(k[i].copy(),v[i].copy(),nF,np.cross(e[i],nF),u,tc)
        layout.append(rec)
    lowerK=10/maxima['D'][0];target=1/hard.R
    arr=[];clock=[]
    for t,items in sorted(rows.items()):
        e,f,g,ang=[np.concatenate(a) for a in zip(*items,strict=True)]
        sc=float(np.sqrt(g.mean()));f=f/sc;g=g/sc**2
        miss,ha,hg=old.common_ring(e,f,g);err,ii,jj=old.ordered(e,f,g)
        if miss>shared[0]:shared=[float(miss),t]
        if err>phase[0]:phase=[float(err),[t,float(ang[ii]),float(ang[jj])]]
        clock.append([t,ha,hg*sc**2])
        r=curve[t];diff=max(0.,r['mx']**2-r['mn']**2)
        arr.append([t,r['mn'],r['mx'],np.sqrt(diff),max(0.,diff-lowerK**2)/(2*(r['mx']+r['mn'])+1e-300),
                    miss,err,*r['lo'],*r['hi']])
    arr=np.asarray(arr);ids=np.argsort(-arr[:,3]);probes=list(ids[:cfg['frenet_top']])
    for t0 in cfg['named_stations']+[phase[1][0],shared[1],maxima['k'][1][1]]:
        probes.append(int(np.argmin(abs(arr[:,0]-t0))))
    detail=[]
    for i in dict.fromkeys(probes):
        t=float(arr[i,0])
        detail.append(dict(t=t,order_two_floor=arr[i,3],
                   third_derivative_sensitivity=detailed(data[t],lowerK,cfg['slope_bins'])))
    witness=old.record(folder/f'{label}-whole-latitude-witnesses.npz',twojet_rows=arr,shared_clock=clock,
             columns=['t','minimum_curve_k','maximum_curve_k','forced_shape_lower','necessary_delta_k',
                      'common','phase','min_layout','min_source_u','min_material_theta','max_layout','max_source_u','max_material_theta'])
    return dict(layouts=layout,exported_maps=exports,common=shared,phase=phase,geometry=maxima,
                necessary_K_from_Dlower=lowerK,design_K=target,number_of_stations=len(arr),
                stations_failing_necessary_Dlower_K=int(np.count_nonzero(arr[:,3]>lowerK)),
                stations_failing_design_K=int(np.count_nonzero(arr[:,3]>target)),
                largest_fixed_ring_lower=arr[ids[0]].tolist(),frenet=detail,witness_file=witness)


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out
    out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',cases=[],old_ODE=0,old_fits=0,new_fits=0,new_twojet_lifts=0)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tic
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False,default=old.serial)+'\n');tmp.replace(out/'summary.json')
    try:
        first,second=cfg['first'],cfg['second'];disk0=cfg['disk'];root=args.input
        s0=json.loads(old.checked(root/'first',first['summary']).read_bytes())
        s1=json.loads(old.checked(root/'second',second['summary']).read_bytes())
        for sub,obj,state,maps in [('first',s0,first['state'],first['maps']),('second',s1,second['state'],second['maps'])]:
            key='winner' if 'winner' in obj else 'state'
            if obj[key]!=state or [j['file'] for j in obj['final']['layouts']]!=maps:raise ValueError('Map provenance mismatch')
            old.checked(root/sub,state)
        if s1['refinements'][1]['state']!=cfg['refined_disk'] or not all(s1['refinements'][1]['hard_extent_rational_bounds'][i]
                 ['proves_entire_hard_disk_unclipped'] for i in range(3)):raise ValueError('Different refined disk or contraction')
        original=hard.ShallowDisk(old.checked(root/'disk',disk0),disk0['sha256'],cfg['P'],cfg['height'])
        refined=restore_disk(old.checked(root/'second',cfg['refined_disk']))
        if (refined.rim!=original.rim or not 3*cfg['width']<refined.rim
                or Fraction.from_float(refined.L)!=Fraction(cfg['D_upper_exact'])/2):
            raise ValueError('Donor clock or common global radius differs')
        for label,refs,modified,expected in [('43-parent',first['maps'],False,s0),('2aaf-parent',second['maps'],False,s1),
                                              ('43-with-refined-disk',first['maps'],True,None)]:
            sub='second' if label=='2aaf-parent' else 'first'
            row=read_class(label,refs,root/sub,cfg,out,(original,refined),modified)
            doc['cases'].append(dict(name=label,**row));save()
            if expected is not None:
                for key,x in [('k',row['geometry']['k'][0]),('common',row['common'][0]),('phase',row['phase'][0])]:
                    if abs(expected['final'][key]-x)>6e-8:raise ValueError('Parent full read mismatch at '+label+' '+key)
            else:doc['new_twojet_lifts']+=1
            save()
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
