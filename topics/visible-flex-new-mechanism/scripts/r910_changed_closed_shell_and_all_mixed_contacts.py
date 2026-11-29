"""Whole R910 mixed geometry, with fixed physical witness rows in the same world as the measured jets."""
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r851_geometry_rows import observations
from r884_whole_changed_shell_and_all_mixed_observations import ordered_candidates,near_block,selected_geometry
from r910_entire_wider_stationary_shell_and_hard_jets import (sample,shell_read,mixed_circles,rim,trig,seam_read,
    meridian_nodes,MARKS,marks,RB,RIM,ZTOP,forms)
from r910_complete_wider_stationary_partner_intervals import series_table,clearance


def witness(P,N,tau,tag,sign,stationary_source):
    label=tag[0];a=tau*sign
    xy=P[:2] if stationary_source else P[:2]+a*N[:2]
    norm=np.linalg.norm(xy)
    radial=xy/norm if norm>0 else np.array([1.,0.])
    if label=='shoulder':
        t=(tag[1]+.5)/tag[2];r,z=rim(t);sn,cs=trig(t)
        return np.r_[r*radial,z],np.r_[sn*radial,cs]
    if label=='flat top':
        return np.r_[np.clip(norm,RB,RIM)*radial,ZTOP],np.array([0.,0.,1.])
    if label=='marked bottom':
        _,mark,i,j,n=tag;x,y,r=MARKS[mark]
        point=np.array([x+r*((2*i+1)/n-1),y+r*((2*j+1)/n-1)])
    else:point=np.clip(norm,0.,RIM)*radial
    z=rim(1.)[1];h,dx,dy,*_=marks(point[:1],point[1:])
    nn=np.array([-dx[0],-dy[0],-1.])
    return np.r_[point,z-h[0]],nn/np.linalg.norm(nn)


def full_shell(book,source,t,phi,six,phase,order,tau):
    labels=np.mod(phi-phase,2*np.pi)
    key=['R910-S=1/8-h=1/16-drop=61/64-widen=.30',source,aid(np.asarray(t)),aid(np.asarray(phi)),float(phase),int(order),float(tau),aid(six)]
    shell=book.unit('R910_all_physical_patches_and_two_stationary_seams',key,
        lambda:sample(SimpleNamespace(t=t,s=labels),{'Y':six},order,phase=phase,static_angles=phi))
    P,N,K,L,F=shell
    seam=book.unit('R910_exact_marked_planar_side_seam_six',[aid(phi)],lambda:seam_read(phi))
    pairs,cuts=book.unit('R910_ordered_same_phase_near_pairs',key,lambda:ordered_candidates(P,tau))
    parts=[book.unit('R910_both_sampled_signed_normal_contacts',key+[i],
              lambda i=i:near_block(P,N,tau,pairs[cuts[i]:cuts[i+1]])) for i in range(len(cuts)-1)]
    bare=np.flatnonzero(L<=1)
    nodes=meridian_nodes(len(t))
    mixed=[]
    for i in range(0,len(bare),384):
        ids=bare[i:i+384]
        mixed.append(book.unit('R910_full_angle_stationary_disks_and_shoulder_rings',key+[i],
                     lambda ids=ids:mixed_circles(P[ids],N[ids],tau,nodes,order)))
    table=book.unit('R910_exact_all_stationary_partner_cells',[256,6,float(tau)],lambda:series_table(256,tau,6))
    covers=[]
    for i in range(0,len(bare),128):
        ids=bare[i:i+128]
        covers.append(book.unit('R910_all_stationary_partner_lower_bounds_at_moving_labels',key+[i],
                      lambda ids=ids:clearance(P[ids],N[ids],tau,table)))
    def summary():
        rep=shell_read(P,N,K,L,parts,tau,mixed);tags=[];least=[];unknown=[]
        for k in range(4):
            block=min(range(len(covers)),key=lambda b:covers[b][k]['least_lower'])
            row=covers[block][k];sign=row['sign'];order=int(row['source_order']=='stationary source')
            idp=int(bare[block*128+row['source_row']])
            pos,nn=witness(P[idp],N[idp],tau,row['stationary_cell'],sign,order)
            tags.append(['stationary',idp,sign,order,pos.tolist(),nn.tolist()])
            least.append(row['least_lower'])
            unknown.append(sum(p[k]['unresolved_moving_count'] for p in covers))
        rep.update(complete_stationary_partner_slack_lower=least,unresolved_moving_labels=unknown,
                   stationary_both_source_orders_and_signs_at_sampled_moving_labels=all(x==0 for x in unknown),
                   full_stationary_ball_radius_proved=.12,exact_radius_increase='3/10',new_static_drop='61/64',new_static_equatorial_cosine_width='1/16',continuous_spatial_certificate=False,
                   stationary_seam_jet_errors=[float(np.max(abs(x['difference']))) for x in seam])
        return rep,tags
    rep,tags=book.unit('R910_closed_shell_due_geometry_and_stationary_cell_witnesses',key,summary)
    return dict(mesh=shell,report=rep,key=key,normal_pairs=parts,mixed=mixed,stationary_tags=tags)


def all_tags(state,t,phi,six,order):
    original=[z for z in selected_geometry(state,t,phi,six,order) if z[0]!='witness']
    return original+state['stationary_tags']


def physical_rows(state,t,phi,six,direction,tags,order,tau):
    P,N,K,L,F=state['mesh']
    old=[tag for tag in tags if tag[0]!='stationary']
    extra=[tag for tag in tags if tag[0]=='stationary']
    names=sorted({int(z[1]) for z in tags}|{int(z[2]) for z in old if z[0]=='chord'})
    slots={v:i for i,v in enumerate(names)}
    active=[i for i in names if L[i]==1];first=int(np.flatnonzero(L==1)[0])
    ij=np.array([divmod(i-first,len(phi)) for i in active],dtype=int).reshape(-1,2)
    ir,it=ij.T
    nodes=meridian_nodes(len(t))
    rr,zz=rim(nodes);sn,cs=trig(nodes)
    env=dict(indices=names,active=active,ij=ij,Y=six[:,ir,it],P=P[names],N=N[names],K=K[names],label=L[names],
          rings=np.r_[RB,rr],z=np.r_[ZTOP,zz],mr=np.r_[0.,sn],mz=np.r_[1.,cs])
    def measure(Y):
        original=observations(env,old,tau,Y)
        p=env['P'].copy();n=env['N'].copy()
        if active:
            ix=[slots[i] for i in active];p[ix]=Y[0];n[ix],_=forms(Y)
        penalties=[]
        for unused,i,sign,stationary,pos,normal in extra:
            slot=slots[i];d=np.asarray(pos)-p[slot]
            proj=(-d@normal) if stationary else (d@n[slot])
            slack=d@d-2*tau*sign*proj
            penalties.append(np.logaddexp(0.,24*(.015-slack/(2*tau**2)))/24)
        return np.r_[original,penalties]
    Y=env['Y'];value=measure(Y);eps=1.e-6
    cols=[(measure(Y+eps*v)-measure(Y-eps*v))/(2*eps) for v in np.moveaxis(direction[:,ir,it],-1,0)]
    return value,np.stack(cols,axis=1) if cols else np.empty((len(value),0))
