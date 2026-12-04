"""Build the two changed hard objects and read new full spatial fields once on their own registration."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial.distance import cdist
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import dot,mag
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import pen,diameter,maxcross,clean
from r938_join_the_true_smyth_and_helical_mouths_by_a_tilted_regular_graph_at_every_physical_longitude import sc,PER,tables
from r938_measure_complete_nonfolding_tilted_smyth_annuli_with_equal_arclength_latitudes_and_two_real_borders import actual,frozen,layout
from r938_bound_both_real_mirror_traces_and_the_outer_diameter_of_a_single_donor_bridge_in_physical_arclength import physical,axis_family,ArcPhysicalGraph,ReceiverGate
from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver

def sparse(x,n,k):
    step=max(1,int(np.ceil(len(x)/k)))
    return x[::step],n[::step]

def with_hard(data,hard,r):
    x=data['X'][:,:-1].reshape(-1,3);n=data['N'][:,:-1].reshape(-1,3)
    y,m=sparse(x,n,2100);h,k=hard
    return dict(self_signed=pen(x,n,y,r),hard_to_free=pen(h,k,y,r),free_to_hard=pen(x,n,h,r),
      D_lower=max(diameter(y),diameter(h),maxcross(y,h)),inward_D_lower=max(diameter(y-r*m),diameter(h-r*k),maxcross(y-r*m,h-r*k))+2*r)

def cross_chords(data,r,cap,left,u):
    v=PER*np.arange(64)/64;take=np.arange(0,len(data['t']),max(1,len(data['t'])//28))
    rings=[np.column_stack([np.interp(v,data['mat'][i],data['X'][i,:,a]) for a in range(3)]) for i in take]
    rings.extend(list(cap.jet(np.linspace(0,cap.cut,13)[:,None],v[None,:])[0]))
    rings.append(np.column_stack([np.interp(v,u,left[:,a],period=PER) for a in range(3)]))
    rings.append(np.tile([0.,0.,1.06],(64,1)))
    p=np.array(rings);q=np.roll(p,-16,axis=1).reshape(-1,3);p=p.reshape(-1,3)
    peak=0.
    for i in range(0,len(p),60):
        a=cdist(p[i:i+60],p);b=cdist(q[i:i+60],q);ok=a<2*r
        peak=max(peak,float(np.max(b[ok]-1.000002*2*r*np.arcsin(np.minimum(1,a[ok]/(2*r))))))
    return peak

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);start=time.perf_counter_ns()
    raw=Path('restored-fine.npz').read_bytes();assert len(raw)==cfg['fine_bytes'] and hashlib.sha256(raw).hexdigest()==cfg['fine_sha256']
    z=np.load('restored-fine.npz');u=z['u'];X=z['X'];T,E,N=[z['F'][:,:,j] for j in range(3)];P=float(z['P']);v=float(z['v']);r=cfg['radius']
    left=(X,T,P*E,-sc(z['n'],N),v*E-P*sc(z['m'],N),-P*v*T-P**2*sc(z['ell'],N))
    lefttab=tables(left);axis=np.array([0.,np.pi/2]);la=physical(lefttab,axis)
    nx=z['cloud_X'].reshape(-1,3);nn=z['cloud_N'].reshape(-1,3);nn=nn/mag(nn)[:,None]
    nx,nn=sparse(nx,nn,1250)
    edge_u=PER*np.arange(cfg['rim_angles'])/cfg['rim_angles']
    rows=[];rank=[];selected=[];receipt=dict(rows=rows,worlds=selected,upper_pole_H=1.06,r=r,previous_tilted_profiles_repeated=0)
    def save():
        receipt['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(receipt,indent=2,default=clean)+'\n');tmp.replace(out/'summary.json')
    save()
    paid=json.loads(Path('axis-summary.json').read_bytes())
    assert hashlib.sha256(Path('axis-summary.json').read_bytes()).hexdigest()==cfg['saved_summary_sha256']
    rows=paid['rows'];receipt['rows']=[]
    done=0;tried=set();rank=[]
    for old in paid['worlds']:
        j=old['layout'];B=old['mirror_B']
        if j not in cfg['selected_layouts']:continue
        failed=[a['extra'] for a in old['attempts'] if a['error'].startswith('shape mismatch:')]
        if not failed:continue
        row=rows[j];cap=ReleasedReceiver(row['cut'],row['bend'],row['pole'],row['quarter_axis']*np.pi/2,start=row['flat_cut'])
        controls=old['axis_parameters'];L=old['L'];tried.add((j,B))
        right=cap.jet(cap.cut,edge_u);cx,cn=cap.cloud();cx,cn=sparse(cx,cn,1900);hard=(np.vstack((nx,cx)),np.vstack((nn,cn)))
        rec=dict(layout=j,mirror_B=B,L=L,axis_parameters=controls,attempts=[]);selected.append(rec);save()
        for extra in [min(failed)]:
            try:
                obj=ArcPhysicalGraph(left,right,cfg['angle_resolution'],B,cfg['degree'],controls,extra,cfg['angular_width'])
                obj.build_clock(L,cfg['clock_angles']);rec['diagnostics']=obj.diagnostics
                t=np.linspace(0,1,cfg['freeze'][0]);ph=layout(cfg['freeze'][1],0.)
                work,dat=actual(obj,t,ph,L);rec['working']=work
                spl=[CubicSpline(t,np.log(dat[k])) for k in ('P','lapse')]
                fn=f'world-{j}-{B:.3f}'
                np.savez_compressed(out/(fn+'-registered-clock-and-shape.npz'),t=t,P=dat['P'],lapse=dat['lapse'],
                     psi_knots=obj.psi.x,psi_coefficients=obj.psi.c,angular_coefficients=obj.coeff_smooth.c,anchor_angular_coefficients=obj.coeff_hard.c,
                     arc_breaks=obj.arc_breaks,arc_table_phi_knots=obj.arc_table.x,arc_table_coefficients=obj.arc_table.c,southern=(cap.cut,cap.bend,cap.pole,cap.az),
                     mirror_controls=np.array(controls),world_curvature_limit=B,off_mirror=extra)
                rec['end_six']=[obj.end_error(left,0),obj.end_error(right,1)]
                rec['held']=[];save()
                for nr,nu,sh in cfg['held']:
                    t=np.unique(np.r_[0.,(np.arange(nr)+sh)/nr,1.,np.linspace(0,.045,7),np.linspace(.955,1.,7)])
                    m,dd=actual(obj,t,layout(nu,1.+sh),L);m['frozen_gram']=frozen(dd,spl)
                    m['signed_world']=with_hard(dd,hard,r);m['quarter_excess']=cross_chords(dd,r,cap,X,u)
                    rec['held'].append(m);save();np.savez_compressed(out/(fn+'-'+str(nr)+'.npz'),**dd)
                print('RELEASED_ROUND_WORLD',json.dumps(rec,default=clean),flush=True)
                done+=1;break
            except (ValueError,ArithmeticError) as exc:
                rec['attempts'].append(dict(extra=extra,error=str(exc)));save();print('RESTORED_ARC_EXCEPTION',j,extra,repr(exc),flush=True)
        if done>=cfg['maximum_worlds'] or len(tried)>=cfg['maximum_attempts']:break
    receipt.update(status='completed',full_worlds=done,restored_groups=len(tried),old_layout_searches=0);save()
    print('RELEASED_ROUND_TOTAL',json.dumps(dict(restored_groups=len(tried),old_layout_searches=0,full_worlds=done,elapsed_ns=receipt['elapsed_ns'])),flush=True)
if __name__=='__main__':main()
