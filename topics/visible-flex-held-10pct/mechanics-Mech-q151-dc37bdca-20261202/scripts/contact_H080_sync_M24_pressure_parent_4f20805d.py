"""Restore the measured H080 M24 endpoint and its literal natural and allowed matrix blocks."""
import json
from pathlib import Path
from types import MethodType
from hashlib import sha256
import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw
from contact_source_path_inputs_4f20805d import member,raw_arrays,archive
from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive


def array(z,r,key,ref):
    val=raw_arrays(z,r,key)['values']
    check(r['outputs'][key]['sha256']==ref['npz_sha256'] and raw(val)==ref['raw_sha256'] and
          list(val.shape)==ref['shape'],'Different registered numerical member '+key)
    return val


def matrix(z,r,record):
    a=np.empty(record['shape'],dtype=float);i=0
    for part in record['parts']:
        ref=part['ref'];v=array(z,r,'natural_frame/'+ref['path'],ref)
        check(part['start']==i and part['stop']==i+len(v),'Changed matrix slab')
        a[i:i+len(v)]=v;i+=len(v)
    check(len(a)==i and raw(a)==record['raw_sha256'],'Incomplete archived matrix')
    return a


def measured(reg,folder):
    r,pack=archive(reg,folder);pre='field/'
    with pack as z:
        for k,h in reg['members'].items():check(r['outputs'][k]['sha256']==h,'Changed endpoint member '+k)
        def doc(k):return json.loads(member(z,r,k))
        comparison=doc('comparison.json');t=doc(pre+'terminal.json');p=doc(pre+'progress.json');sp=doc(pre+'spectrum.json')
        fr=doc('natural_frame/frame.json');c=p['model_contract'];f=t['final'];o=p['origin']
        state=raw_arrays(z,r,pre+p['file']);x=state['x'];d=state['d'];md=json.loads(state['metadata'].item())
        check(r['script_sha256']==reg['producer_sha256'] and comparison['stage']==t['stage']=='complete' and
              comparison['terminal_sha256']==reg['members'][pre+'terminal.json'] and
              comparison['endpoint_sha256']==t['endpoint_sha256']==p['state_sha256']==reg['endpoint_sha256'] and
              p['file']==t['endpoint'] and all(md[k]==p[k] for k in ('model_contract','origin','observed','x_sha256','d_sha256','rule')) and
              p['observed']==f==comparison['final'] and p['origin']==t['origin']==comparison['actual_parent'] and
              (o['index'],o['direction'],o['theta_deg'])==(82,'decreasing',310.) and
              (c['M'],c['K'],c['contact'],c['physical_coordinates'],c['allowed'],c['source'])==(24,24,[96,3072,256.],3555,3548,'g5t512') and
              x.shape==(3555,) and raw(x)==f['x_sha256']==reg['x_sha256'] and raw(d)==f['d_sha256']==reg['d_sha256'] and
              np.array_equal(d,np.zeros(2)) and f['proper_pose'] and f['projected_inf']<=2e-5 and f['constraint_residual']<1e-7 and
              t['full_allowed']==3548 and t['face']['grid']==[96,512] and
              t['spectrum_sha256']==reg['members'][pre+'spectrum.json'] and sp['owner']==[raw(x),raw(d),t['operator']] and
              t['operator']==f['operator_identity'] and sp['spectrum']['classification']==t['spectrum_head']['classification']=='resolved_positive' and
              len(sp['spectrum']['sorted_eigenvalues'])==sp['spectrum']['dimension']==3548 and
              sp['spectrum']['sorted_eigenvalues'][0]==t['spectrum_head']['active_side_lowest'],
              'Different terminal state, seven controls or restricted spectrum')
        fields={k:array(z,r,pre+v['path'],v) for k,v in t['gradient_arrays'].items()}
        check(set(fields)=={'shell_gradient','contact_gradient','contact_travel_gradient','fixed_gap_travel','projected_total'} and
              fields['shell_gradient'].shape==fields['contact_gradient'].shape==(3555,) and fields['projected_total'].shape==(3548,) and
              np.array_equal(fields['fixed_gap_travel'],d),'Different original shell/contact forces')
        ref=comparison['parent_coordinate_replay']['current_polar_rows']
        small_A=array(z,r,ref['path'],ref)
        check(fr['owner']['parent']==o['endpoint_sha256'] and fr['owner']['parent_A']==raw(small_A) and
              small_A.shape==(7,2979) and fr['old_coordinates']==2979 and fr['old_allowed']==2972 and
              fr['new_coordinates']==3555 and fr['new_allowed']==3548 and fr['literal_old_columns'] and
              fr['A']==c['A'] and fr['W']==c['W'] and fr['H0']==c['H0'],'Different measured tangent frame')
    return dict(x=x,d=d,terminal=t,final=f,fields=fields,contract=c,phase_frame=fr,small_A=small_A,
                prior=o,geometry=r['source_fields_sha256'])


def restored_basis(cache,folder,geom,data,reg,capture_dir,guard):
    """Take exactly the registered spatial samples without borrowing thickness, strains or forces."""
    from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
    from contact_H080_phase_fixed_M20_to_M24_frame_4f20805d import expanded_shell
    from contact_F15_append_direct_midphases_4f20805d import physical_delta
    from free_shell_4f20805d import FreeShell
    r,pack=branch_archive(reg,capture_dir)
    with pack as z:
        path='captured_native/capture.json'
        check(r['outputs'][path]['sha256']==reg['capture_sha256'],'Changed coordinate capture')
        cap=json.loads(member(z,r,path));fr=data['phase_frame']['owner'];owner=cap['owner']
        check(r['source_fields_sha256']==data['geometry']==owner['source_geometry'] and
              owner['coordinates']==fr['chart_native'] and
              len(fr['chart_coefficients'])==12 and all(owner['phase']['native_coefficients'][k]==h for k,h in fr['chart_coefficients'].items()),
              'The material grid and direct phase coordinates differ')
        data_arrays={}
        for k,ref in cap['arrays'].items():
            if k.startswith(('grid_','triangle_','extra_')):
                guard();data_arrays[k]=array(z,r,ref['path'],ref)
    grid={k[5:]:v for k,v in data_arrays.items() if k.startswith('grid_')}
    check(len(grid)==15 and all(raw(grid[k])==h for k,h in fr['chart_native'].items()),'Different original material grid')
    folder.mkdir(exist_ok=True,parents=True)
    path=folder/'ritzgrid6_16_128_0.05000_2.npz'
    if path.exists():
        with np.load(path,allow_pickle=False) as ar:
            check(set(ar.files)==set(grid) and all(raw(ar[k])==raw(v) for k,v in grid.items()),'Unrelated cached native grid')
    else:
        tmp=path.with_suffix('.writing')
        with tmp.open('wb') as fp:np.savez(fp,**grid)
        tmp.replace(path)
    original=FreeShell(cache,16,128,24,20,.8,grid_dir=folder);tiled=TiledGeometry(geom);original._geom=tiled
    labels=cap['enrichment_order'];added_labels=['phase_'+format(j,'g') for j in np.arange(7.5,180.,15.)]
    check(original.enrichment==labels[:15] and labels[15:]==added_labels and original.basis.shape==(41,24,3) and
          original.size==2967 and all(raw(getattr(original.grid,k))==raw(v) for k,v in grid.items()),'Changed physical M20 bulk or native labels')
    original.basis.extra=[data_arrays['extra_'+str(i)] for i in range(15)]
    original.enrichment_coeff={s:data_arrays['triangle_'+s] for s in labels[:15]}
    old=shared_shell(original);old.enrichment=list(labels);old.basis.extra=[data_arrays['extra_'+str(i)] for i in range(27)]
    old.enrichment_coeff={s:data_arrays['triangle_'+s] for s in labels}
    check(all(raw(old.enrichment_coeff[k])==h for k,h in fr['chart_coefficients'].items()),'Different material coefficients')
    old.size=2979;old.s.size=2981;old.angles=tuple(sorted(set(original.angles)|set(np.arange(7.5,180.,15.))))
    def arbitrary(this,chart,q,u,side):
        field=original.sample(chart,q,u,side)
        natural=np.asarray(tiled.jets(chart,np.asarray(q),np.asarray(u),alpha=0.,side=side,markers=False))*(this.scale*150/tiled.height)
        for name in added_labels:
            v=physical_delta(this,tiled,chart,q,u,side,float(name[6:]),natural);co=this.enrichment_coeff[name]
            for i,col in enumerate(field.basis.extra):v-=co[i]*col
            field.basis.extra.append(v/co[-1])
        field.size=this.size
        return field
    old.sample=MethodType(arbitrary,old)
    from q151_ritz import forms
    g=old.grid;w=forms(g.yr)[3]*g.w[:,None]*(2*np.pi/g.nt)
    old.gauge=old.pose_rows(w,g.yr[0]);er=np.column_stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)));r=[]
    for trig in (np.cos,np.sin):
        v=np.zeros_like(g.y0[0]);v[old.rings]=er*(2*trig(2*g.u)/(len(old.rings)*len(g.u)))[:,None]
        r.append(old.position_adjoint(v))
    old.observables=np.array(r)
    shell,kept,added=expanded_shell(old)
    check(raw(kept)==fr['kept_sha256'] and raw(added)==fr['new_indices'],'Different physical M24 embedding')
    return shell,kept,added


def original_frame(data,reg,ancestor,bulk,kept,added,folder,guard):
    from q151_ritz import D
    from scipy.linalg import solve
    fr=data['phase_frame'];n=len(kept)+len(added);A0=data['small_A']
    check(raw(ancestor['H'])==fr['owner']['parent_H0'] and raw(ancestor['W'])==fr['owner']['parent_W'] and
          ancestor['source_contract']==data['contract']['source_contract'] and
          ancestor['terminal']['endpoint_sha256']==fr['owner']['parent'],'Different retained M20 matrix or history')
    H=np.empty((n,n));H[np.ix_(kept,kept)]=ancestor['H']
    r,pack=archive(reg,folder)
    with pack as z:
        col=0
        for b in fr['chunks']:
            guard();v=matrix(z,r,b['values']);start,end=b['begin'],b['end']
            check(start==col and end==min(col+32,len(added)) and v.shape==(end-start,n),'Missing physical coordinate block')
            H[:,added[start:end]]=v.T;col=end
        check(col==576,'Incomplete archived H0')
        new=matrix(z,r,fr['added_allowed'])
    H[np.ix_(added,kept)]=H[np.ix_(kept,added)].T
    V=H[np.ix_(added,added)];H[np.ix_(added,added)]=(V+V.T)*.5
    W=np.zeros((n,3548));W[kept,:2972]=ancestor['W'];W[:,2972:]=new
    check(raw(W)==fr['W'] and raw(H)==fr['H0'] and np.array_equal(W[kept,:2972],ancestor['W']) and
          not np.any(W[added,:2972]),'Different retained H0 or allowed columns')
    upper,lower=(bulk.frame(((bulk.grid.d<=.1*D)&(bulk.grid.side==sg))[:,None]) for sg in (1,-1))
    measured=np.vstack((upper,lower[-1]));norm=np.linalg.norm(A0,axis=1)
    retain=float(max(np.linalg.norm(measured[:,kept]-A0,axis=1)/norm))
    A=measured.copy();A[:,kept]=A0
    row_hash=raw(A);raw_equal=row_hash==fr['A'];resolution=None
    if not raw_equal:
        # A_new N = -A_old K, with K and nonsingular N from the stored new columns.
        # This validates all rows even when a host accumulates the polar averages in another order.
        recovered=solve(new[added].T,-(A0@new[kept]).T).T
        resolution=float(np.max(np.linalg.norm(A[:,added]-recovered,axis=1)/norm))
        check(resolution<2e-10,'Seven physical row actions disagree with the stored allowed columns')
    residue=float(np.max(abs((A/norm[:,None])@W)))
    check(retain<2e-10 and residue<1e-7 and
          np.allclose(W.T@(data['fields']['shell_gradient']+data['fields']['contact_gradient']),
                      data['fields']['projected_total'],rtol=2e-7,atol=2e-8),'Different measured control actions, allowed forces or basis')
    bulk._reference=H
    audit=dict(parent_A_raw=fr['A'],current_A_raw=row_hash,original_A_reproduced=raw_equal,
               measured_kept_rows_relative=retain,added_rows_relative_to_signed_nullspace=resolution,
               normalized_rows_times_W=residue,retained_W=raw(W),retained_H0=raw(H))
    return A,W,H,audit
