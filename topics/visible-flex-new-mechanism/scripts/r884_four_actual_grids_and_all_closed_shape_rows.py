"""One shared R879 chart tested on both complete label grids, with a separate independent chart."""
import numpy as np
from r851_native_paid_book import aid
from r884_inherited_and_new_material_rows import new_rows
from r884_whole_changed_shell_and_all_mixed_observations import full_shell,selected_geometry,physical_rows,opposite,euclidean_separation


def rotate(z,angle):
    c,s=np.cos(angle),np.sin(angle)
    x,y,h=np.moveaxis(z,-1,0)
    return np.stack((c*x-s*y,s*x+c*y,h),axis=-1)


def phase_weight(phase):
    if phase==0:return 1.
    if phase==np.pi/4:return .5
    if phase==np.pi/2:return 0.
    return float(np.cos(phase)**2)


def shape_columns(array,cols,free,factor):
    if free not in cols or factor==1:return array
    ans=array.copy();ans[...,cols.index(free)]*=factor
    return ans


def grid(model,joined,level):
    clock=joined.clock
    special=[clock['left']-clock['width'],clock['left'],clock['left']+clock['width'],
             clock['right']-clock['width'],clock['right'],clock['right']+clock['width']]
    t=clock['t0']+(np.array(special)-clock['s0'])/clock['m']
    mat=np.unique(np.r_[np.linspace(0,1,level['material_r']),t,model.law.knots])
    p=2*np.pi*(np.arange(level['material_phi'])+level['offset'])/level['material_phi']
    shell=np.unique(np.r_[model.gt,t])
    return mat,p,shell,np.asarray(model.gs,float)


def field(book,model,joined,q,a,b,k,sc,t,p,cols,level_key):
    key=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc,aid(t),aid(p),list(cols)]
    return book.unit('R884_registered_parent_and_cone_all_literal_six_and_requested_columns',key,
                lambda:new_rows(model,joined,q,a,b,k,sc,t,p,cols))


def complete(book,model,joined,q,a,b,k,sc,net,level_key,level,opt):
    mt,mp,t,p=net
    shells=[];tags=[];markers=[]
    for phase in opt['phases']:
        labels=np.mod(p-phase,2*np.pi)
        local_a=a*phase_weight(phase)
        mark=field(book,model,joined,q,local_a,b,k,sc,mt,np.mod(mp-phase,2*np.pi),[],level_key)
        markers.append(mark['qualifier'])
        sol=field(book,model,joined,q,local_a,b,k,sc,t,labels,[],level_key)
        source=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc]
        g=full_shell(book,source,t,p,sol['body'],phase,level['rim_order'],opt['radius'])
        shells.append(g);tags.append(selected_geometry(g,t,p,sol['body'],level['rim_order']))
    P0,_,_,L0,F0=shells[0]['mesh'];P1,_,_,L1,F1=shells[-1]['mesh']
    rm=.75
    h=np.array([rm-rm**3/3,0.,rm*rm])
    actual=[]
    for ref,labels,faces,w in ((P0,L0,F0,h),(P1,L1,F1,rotate(h,opt['phases'][-1]))):
        ids=np.intersect1d(np.flatnonzero(labels<=1),np.unique(faces))
        actual.append(ref[ids[np.argmin(np.linalg.norm(ref[ids]-w,axis=-1))]])
    distances=opposite(book,shells[0],shells[-1],*actual)
    aligned=euclidean_separation(book,shells[0],shells[-1])
    gram=dict(peak=max(z['peak'] for z in markers),rms=float(np.sqrt(np.mean([z['rms']**2 for z in markers]))),by_phase=markers)
    return dict(gram=gram,whole_PL_Euclidean_lower=aligned,reports=[s['report'] for s in shells],
                witnesses=distances,paid_full_mesh_keys=[g['key'] for g in shells],tags=tags,material_and_shell_grids=[aid(x) for x in net])


def fixed_rows(book,model,joined,q,a,b,k,sc,net,level_key,level,opt,col,tags=None):
    mt,mp,t,p=net
    row=[];J=[];actual=[];free=len(q)-10
    for i,phase in enumerate(opt['phases']):
        labels=np.mod(p-phase,2*np.pi)
        mult=phase_weight(phase);local_a=a*mult
        mark=field(book,model,joined,q,local_a,b,k,sc,mt,np.mod(mp-phase,2*np.pi),col,level_key)
        row.append(opt['Gram_weight']*mark['rows'].reshape(-1))
        J.append(opt['Gram_weight']*shape_columns(mark['columns'],col,free,mult).reshape(mark['rows'].size,len(col)))
        sol=field(book,model,joined,q,local_a,b,k,sc,t,labels,col,level_key)
        source=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc]
        g=full_shell(book,source,t,p,sol['body'],phase,level['rim_order'],opt['radius'])
        active=selected_geometry(g,t,p,sol['body'],level['rim_order']) if tags is None else tags[i]
        world_six=rotate(sol['body'],phase)
        direction=np.moveaxis(rotate(np.moveaxis(shape_columns(sol['direction'],col,free,mult),-2,-1),phase),-1,-2)
        mesh,_,_,L,_=g['mesh']
        active_ids=np.flatnonzero(L==1);first=int(active_ids[0]);ii,jj=np.divmod(active_ids-first,len(p))
        if np.any(ii>=len(t)) or not np.allclose(mesh[active_ids],world_six[0,ii,jj],atol=5e-12,rtol=0):
            raise ValueError("selected material six and actual rotating world mesh refer to different labels")
        val,ds=physical_rows(g,t,p,world_six,direction,active,level['rim_order'],opt['radius'])
        row.append(opt['geometry_weight']*val);J.append(opt['geometry_weight']*ds);actual.append(active)
    return np.concatenate(row),np.vstack(J),actual


def gates(v,original):
    g=np.concatenate([np.asarray(original(z)) for z in v['reports']])
    D=max(z['diameter_at_sampled_material_all_phases'] for z in v['reports'])
    return np.r_[g,[.3*D/max(1.e-14,z['lower']) for z in v['witnesses']]]
