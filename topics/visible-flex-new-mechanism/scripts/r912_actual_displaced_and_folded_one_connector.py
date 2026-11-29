"""One full finite solve on the remaining connector with one frozen R912 metric and both complete hard wings."""
import argparse,json
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Book,Pause,raw,sha,aid,put
from r896_complete_coaxial_world_and_two_ended_spatial_columns import Bridge
from r896_entire_closed_shell_contacts_and_stationary_return import ply
from r912_receive_original_r896_and_thermal_ancestry import parent
from r912_original_three_component_material_on_the_whole_connector import NAME,true_uniform_angular_debit
from r912_displaced_circular_meridian_and_folded_sheet import ideal_finite_difference_budget
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import labels,grid,World
from r912_entire_displaced_and_folded_closed_shell_observations import hard_blocks,mesh
from r912_complete_true_world_cuts_and_frozen_metric_rows import read,geometry,summary
from r912_entire_spatial_and_registration_directional_operator import operator

def state(W,par,opt,n,ind):
    nr,na=opt['independent' if ind else 'work'][n]
    x=grid(nr,ind);p=2*np.pi*(np.arange(na)+(.167 if ind else 0))/na
    v=read(W,par,x,p,opt,ind);g=geometry(W,par,x,p,v,opt,ind)
    key=[W.tag(par),n,ind,aid(x),aid(p),opt['cut_angles'][int(ind)],opt['hard_orders'][int(ind)]]
    return x,p,v,g,W.book.unit('R912_whole_connector_and_two_hard_wings_summary',key,lambda:summary(v,g,opt))

def meshes(W,par,opt,root):
    x=grid(5,False);p=np.arange(36)*2*np.pi/36
    first=None;out=[]
    for phase in opt['phases']:
        ss,az=np.meshgrid(x,p-phase,indexing='ij')
        c=W.read(par,ss,az)['six']
        front,end=W.book.unit('R912_snapshot_hard_wings',[W.identity,aid(p-phase),11,W.b],lambda:hard_blocks(p-phase,11,W.b))
        upper=np.concatenate((front[:-1,:,0,:],c[:,:,0,:],end[1:,:,0,:]))
        key=[W.tag(par),aid(p),aid(x),phase]
        m=W.book.unit('R912_all_world_mesh_at_actual_material_phase',key,lambda:mesh(upper,p,phase))
        hold=m['points'][m['fixed_indices']]
        if first is None:first=hold.copy()
        err=float(np.max(abs(hold-first)))
        if err>2.e-12:raise ValueError('stationary marked material disk moved')
        fn='whole-'+sha(raw(key))[:22]+'.ply';path=root/fn
        if not path.exists():path.write_bytes(ply({'P':m['points'],'F':m['triangles'],'marked_height_offset':m['marked_height_offset']}))
        if path.stat().st_size>=5_000_000:raise ValueError('closed mesh is too large')
        out.append(dict(file=fn,bytes=path.stat().st_size,phase=phase,held_debit=err,incidence=m['counts']))
    return out

def accept(before,after,opt):
    return all(y['complete_nonlinear_merit']<x['complete_nonlinear_merit']*(1-1e-8) and
            y['worst']<=1.015*x['worst']+1.e-7 and y['physical']<=max(x['physical']+1.e-8,opt['geometry_slack']) and
            y['path_error']<=x['path_error']+.0005 for x,y in zip(before,after,strict=True))

def solve(book,root,req,opt):
    cp=root/'checkpoint.json';st=json.loads(cp.read_bytes()) if cp.exists() else dict(
        level=0,it=0,q=[],labels=[],warm=None,accepted=[],trials=[],levels=[],ports={},next=['original parents'])
    def save():put(cp,st)
    save();sc=req['scope']
    clock896,q896,info=parent(root,sc['r896_complete'])
    old=(Bridge(q896,clock896),Bridge([],clock896)) if any(v for _,v in q896) else None
    W=World(book,sha(raw([opt,sc['r896_complete']['identity']])),old,opt['bend'])
    st['parent']=info
    st['fixed_target']=dict(identity=NAME,definition='complete angular mean of the one unbent R912 connector',
        bend=W.b,angular_count=1024,analytic_integration_debit=str(true_uniform_angular_debit()),
        finite_fold_difference=ideal_finite_difference_budget(),frozen_before_every_candidate_and_level=True)
    save()
    for n in range(st['level'],len(opt['levels'])):
        labs=labels(*opt['levels'][n],parent=old is not None)
        prior=dict(zip(map(tuple,st['labels']),st['q'],strict=True));q=np.array([prior.get(k,0.) for k in labs])
        if st['warm'] is None:
            cc=[('complete_new_connector_and_nonzero_fold',q)]
            if old is not None:
                u=q.copy();u[labs.index(('R896',0,0,0))]=1.;cc.append(('actual_R896_spatial_displacement_on_complete_connector',u))
            # Opposite signed, nonaxisymmetric three-coordinate deformations.
            # Shared cover and complete new geometry (including reflected contacts)
            # decide whether either finite displacement is admissible.
            for sign in (-1.,1.):
                z=q.copy()
                for mode,axis,gain in ((1,0,.65),(-1,1,.65),(1,2,.55)):
                    k=('field',0,mode,axis)
                    if k in labs:z[labs.index(k)]=sign*gain
                if np.any(z):cc.append(('opposite_signed_three_coordinate_connector_seed_'+str(sign),z))
            scores=[]
            for name,u in cc:
                try:
                    y=[state(W,(labs,u),opt,n,f)[-1] for f in (False,True)];scores.append((y[1]['complete_nonlinear_merit'],name,u,y))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    st['trials'].append(dict(warm=name,failed=str(exc)));save()
            if not scores:raise ValueError('all new full physical warm candidates failed')
            _,nm,q,first=min(scores,key=lambda v:v[0]);st['warm']=dict(selected=nm,all=[dict(name=a,q=b.tolist(),scores=c) for _,a,b,c in scores])
        st.update(level=n,q=q.tolist(),labels=list(map(list,labs)));save()
        for it in range(st['it'],opt['iterations'][n]):
            par=labs,q
            pair=[state(W,par,opt,n,f) for f in (False,True)];before=[t[-1] for t in pair]
            st.update(score=before,next=['full physical full-annulus operator',n,it]);save()
            x,p,v,g,_=pair[0];op,ck=operator(W,par,x,p,v,g,opt,n)
            st['operator']=dict(shape=list(op['J'].shape),spectrum=op['s'].tolist(),checks=ck,labels=st['labels']);save()
            if any(any(not np.isfinite(x) for pair0 in z.values() for x in pair0) or max(z['row'][0],z['six'][0],z['cuts'][0],z['seams'][1],z['fixed_target_debit'][1],z['cut_target'][1],min(z['paths'][0],z['paths'][1]))>opt['tolerance'] for z in ck):
                st['levels'].append(dict(level=n,iteration=it,independent_checks_failed=ck));save();break
            success=False
            for damping in opt['dampings']:
                def proposal():
                    sg=op['s'];d=-op['Vh'].T@(op['b']*sg/(sg**2+(damping*max(sg[0],1.e-12))**2))
                    return d*min(1.,opt['trust'][n]/max(np.linalg.norm(d),1.e-16))
                delta=book.unit('R912_actual_all_column_regularized_update',[W.tag(par),n,it,damping],proposal)
                for scale in opt['rates']:
                    v=q+scale*delta
                    try:
                        after=[state(W,(labs,v),opt,n,f)[-1] for f in (False,True)]
                        accepted=accept(before,after,opt);info_trial=dict(score=after)
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        accepted=False;info_trial=dict(reason=str(exc))
                    st['trials'].append(dict(level=n,it=it,damping=damping,scale=scale,q=aid(v),accepted=accepted,**info_trial));save()
                    if accepted:
                        q=v;st.update(q=q.tolist(),score=after,it=it+1);st['accepted'].append([n,it,aid(q)]);success=True;save();break
                if success:break
            if not success:break
        par=labs,q;st['score']=[state(W,par,opt,n,f)[-1] for f in (False,True)]
        st['meshes']=meshes(W,par,opt,root);st['levels'].append(dict(level=n,score=st['score']))
        st.update(q=q.tolist(),level=n+1,it=0);save()
    st['next']=None;save();return st

def main():
    p=argparse.ArgumentParser();p.add_argument('--request-path',type=Path,required=True);p.add_argument('--config',type=Path,required=True)
    a=p.parse_args();req=json.loads(a.request_path.read_bytes());opt=json.loads(a.config.read_bytes())
    if sha(a.config.read_bytes())!=req['source_sha256'][str(a.config)]:raise ValueError('different frozen field configuration')
    root=Path('r912-paid-state');root.mkdir(exist_ok=True);sc=req['scope']
    ident=sha(raw([opt,req['source_sha256'],sc['r896_complete']]))
    path=root/'identity.json'
    if path.exists() and json.loads(path.read_bytes())['identity']!=ident:raise ValueError('different registered R912 continuation')
    put(path,dict(identity=ident,source_sha256=req['source_sha256'],parent=sc['r896_complete']))
    b=Book(root,ident,opt['seconds']);t=monotonic_ns();err=None
    try:st=solve(b,root,req,opt)
    except Pause:st=json.loads((root/'checkpoint.json').read_bytes())
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
        err=type(exc).__name__+': '+str(exc);st=json.loads((root/'checkpoint.json').read_bytes())
    out=dict(identity=ident,current=st,checked_error=err,exact_next_operand=b.next,
             new_units=b.new,reused=b.old,exclusive_scientific_ns=b.ns,archive_io_ns=b.io,
             wall_ns=monotonic_ns()-t,parent=sc['r896_complete'],whole_continuous_qualification=False)
    put(root/'final.json',out);shot=dict(out);shot['current']={k:v for k,v in st.items() if k not in ('ports','labels','trials','warm','parent','meshes')}
    print('R912_FINAL '+raw(shot).decode(),flush=True)
    if err:raise RuntimeError(err)

if __name__=='__main__':main()
