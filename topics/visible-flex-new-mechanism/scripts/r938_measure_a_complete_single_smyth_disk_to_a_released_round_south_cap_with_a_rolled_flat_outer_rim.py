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
from r938_select_physical_section_curvatures_and_close_the_two_smyth_mirror_positions_on_a_round_marked_receiver import physical,axis_family,PhysicalGraph,ReceiverGate
from r938_construct_a_round_southern_marking_cap_with_an_exact_nonrotational_developable_outer_rim import Receiver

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
    for cut,bend,pole,az in cfg['layouts']:
        cap=Receiver(cut,bend,pole,az*np.pi/2);row=dict(cut=cut,bend=bend,pole=pole,quarter_axis=az,analytic_hard=cap.bounds(r),axis=[])
        rows.append(row);j=len(rows)-1;cx,cn=cap.cloud(16,80)
        hard=(np.vstack((nx,cx)),np.vstack((nn,cn)));sx,sn=sparse(cx,cn,430);xx,mm=sparse(nx,nn,430)
        row['finite_hard']=dict(both_orders=[pen(xx,mm,sx,r),pen(sx,sn,xx,r)],
            diameter_lower=max(diameter(sx),diameter(xx),maxcross(sx,xx)),
            inward_D_lower=max(diameter(sx-r*sn),diameter(xx-r*mm),maxcross(sx-r*sn,xx-r*mm))+2*r)
        if row['analytic_hard']['global_graph_hessian']>=1/r or row['analytic_hard']['upper_lower_height_gap']<=2*r:
            row['skip']='complete hard height or graph estimate';save();continue
        if max(row['finite_hard']['diameter_lower'],row['finite_hard']['inward_D_lower'])>10*r:
            row['skip']='sampled fixed-radius diameter budget';save();continue
        right=cap.jet(cap.cut,edge_u);ra=physical(tables(right),axis)
        for B in cfg['mirror_budgets']:
            a=axis_family([la,ra],B,cfg['degree']);a['B']=B;row['axis'].append(a)
            if 'controls' in a:
                exact=abs(a['lengths'][0]-a['lengths'][1])
                rank.append((max(0.,B*r-1)+2*exact,-a.get('common_width',0.),j,B,a['controls'],max(a['lengths'])))
                if 'common_target' in a:break
        save()
        print('SINGLE_SMYTH_RECEIVER',json.dumps(row,default=clean),flush=True)
    rank.sort(key=lambda p:p[:3]);done=0;tried=set()
    for _,negwidth,j,B,controls,L in rank:
        if (j,B) in tried:continue
        tried.add((j,B));row=rows[j];cap=Receiver(row['cut'],row['bend'],row['pole'],row['quarter_axis']*np.pi/2)
        right=cap.jet(cap.cut,edge_u);cx,cn=cap.cloud();cx,cn=sparse(cx,cn,1900);hard=(np.vstack((nx,cx)),np.vstack((nn,cn)))
        rec=dict(layout=j,mirror_B=B,L=L,axis_parameters=controls,attempts=[]);selected.append(rec);save()
        for extra in cfg['off_meridian_allowances']:
            try:
                obj=PhysicalGraph(left,right,cfg['angle_resolution'],B,cfg['degree'],controls,extra)
                obj.choose_width(L);rec['diagnostics']=obj.diagnostics
                t=np.linspace(0,1,cfg['freeze'][0]);ph=layout(cfg['freeze'][1],0.)
                work,dat=actual(obj,t,ph,L);rec['working']=work
                spl=[CubicSpline(t,np.log(dat[k])) for k in ('P','lapse')]
                fn=f'world-{j}-{B:.3f}'
                np.savez_compressed(out/(fn+'-registered-clock-and-shape.npz'),t=t,P=dat['P'],lapse=dat['lapse'],
                     psi_knots=obj.psi.x,psi_coefficients=obj.psi.c,angular_coefficients=obj.coef.c,southern=(cap.cut,cap.bend,cap.pole,cap.az),
                     mirror_controls=np.array(controls),world_curvature_limit=B,off_mirror=extra)
                rec['end_six']=[obj.end_error(left,0),obj.end_error(right,1)]
                rec['held']=[];save()
                for nr,nu,sh in cfg['held']:
                    t=np.unique(np.r_[0.,(np.arange(nr)+sh)/nr,1.,np.linspace(0,.045,7),np.linspace(.955,1.,7)])
                    m,dd=actual(obj,t,layout(nu,1.+sh),L);m['frozen_gram']=frozen(dd,spl)
                    m['signed_world']=with_hard(dd,hard,r);m['quarter_excess']=cross_chords(dd,r,cap,X,u)
                    rec['held'].append(m);save();np.savez_compressed(out/(fn+'-'+str(nr)+'.npz'),**dd)
                print('SINGLE_SMYTH_WORLD',json.dumps(rec,default=clean),flush=True)
                done+=1;break
            except (ValueError,ArithmeticError) as exc:
                rec['attempts'].append(dict(extra=extra,error=str(exc)));save()
        if done>=cfg['maximum_worlds'] or len(tried)>=cfg['maximum_attempts']:break
    receipt.update(status='completed',full_worlds=done,ranked_layout_budgets=len(rank));save()
    print('SINGLE_SMYTH_TOTAL',json.dumps(dict(layouts=len(rows),axis_tries=sum(len(q['axis']) for q in rows),
         ranked=len(rank),full_worlds=done,elapsed_ns=receipt['elapsed_ns'])),flush=True)
if __name__=='__main__':main()
