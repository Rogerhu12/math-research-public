"""Price the supported prefix deformation on the complete newly selected physical interval."""
from early_anisotropic_prefix import *
from next_anisotropic_torus import price

def main():
    ctx.prec=183;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,origin,pe=actual()
    sub=json.loads((p/'interior_physical_endpoints_and_verified_material_motion_on_a_contiguous_submovie_of_the_released_conformal_torus.json').read_text())
    orr=json.loads((p/'the_changed_torus_after_two_released_physical_conformal_endpoints_and_their_full_directed_motion_bounds.json').read_text())
    ww=np.load(p/'actual_contiguous_time_pair_candidates_and_shapes_on_the_eighty_over_256_conformal_family.npz')
    old=sub['directed_new_endpoints'];sel=list(map(int,old['indices']));ia,ib=sel
    if not(0<ia<ib==len(ts)-1):raise ValueError('expected the audited one-sided restriction')
    g=init_data(K,ts,origin,pe,old);w=ww['weights']
    Dfull=float(arb(pe['initial_physical_diameter']).upper())
    geom_factor=orr['geometric_ratios_at_own_directed_diameter'][0]/origin['prices'][:,2].max()*g['D']/Dfull
    times=np.unique(np.r_[ts[ia],origin['held'][::2],origin['knots'],ts[[0,140,-1]],np.linspace(ts[ia],1.,59)])
    times=times[times>=ts[ia]];hcheck=np.array([ts[ia],ts[140],ts[ib]])
    times=np.unique(np.r_[times,hcheck])
    base,he=price(K,ts,times,g,hcheck)
    logs=[];controls_bank=[];histories=[]
    for width in (.09,.19,.33):
        end=ts[ia]+width;tail=geom_factor*np.max(origin['prices'][origin['held']>=end,2:4])
        model=Prefix(K,ts,g,sel,w,tail,end)
        z,hist=model.solve();histories.append(hist);s=np.where(ts>=ts[ia],fade(ts,ts[ia],end),0.)
        cf=np.rint(Q*s[:,None]*z).astype(np.int64);controls_bank.append(cf)
        Y=net(K,cf);pr,h=price(Y,ts,times,g,hcheck)
        ratio=pr[0,4]/base[0,4];worldD=g['D']*ratio
        metric=pr[:,:2].max();geometry=pr[:,2:4].max()*ratio
        eng=h[1,1]-h[0,1]
        v=model.state(z,True)
        measure=worldD+.75*metric+.19*eng+30*max(0.,geometry-.997)+25*max(0.,.303+v[-1][2:].max())
        logs.append(dict(width=width,coefficients=z.tolist(),actual_metric=metric,estimated_diameter=worldD,
                    numeric_focal_ball=geometry,period_pair=eng,motions=(-v[-1][2:]).tolist(),merit=measure))
        print('actual complete supported prefix movement',logs[-1],flush=True)
    j=int(np.argmin([r['merit'] for r in logs]));Y=net(K,controls_bank[j])
    q=points((25,29));ends=[]
    for k in sel:
        st=Sheet(Y[k]/DEN,ts[k],g)
        ends.append(field_marks(st,marker_bank(Y[k],ts[k],g),np.zeros(5)))
    fresh=pair_proof(Y,ts,g['f'],g['c'],g['ix'],g['chart'],origin,sel,ends,w,moments(I(g['source'][0]/DEN),gauss10(),2))
    factor=float(arb(fresh['physical_initial_upper']).upper())/logs[j]['estimated_diameter']
    logs[j]['geometry_with_true_new_bound']=factor*logs[j]['numeric_focal_ball']
    fits=arb(fresh['raw_diameter_over_sqrt_initial_area'])<=arb(sub['original_threshold'])
    ok=(min(float(arb(r['lower']).lower()) for r in fresh['signed'])>.3 and arb(fresh['physical_image_lower'])>0
            and logs[j]['geometry_with_true_new_bound']<1 and logs[j]['actual_metric']<.38)
    info=dict(parent=sel,parent_times=ts[sel].tolist(),baseline_spectrum=float(base[:,:2].max()),
              baseline_geometry=float(base[:,2:4].max()),baseline_class_pair=float(he[1,1]-he[0,1]),held=len(times),
              trials=logs,iterations=histories,selected=j,point_checks_accepted=bool(ok),
              within_original_normalized_radius=bool(fits),new_directed_endpoints=fresh)
    print('actual whole resection with prefix: selected, end diameter and motions, inherited radius, actual geometry and spectrum',j,
         fresh['physical_initial_upper'],[r['lower'] for r in fresh['signed']],fresh['physical_image_lower'],fits,logs[j],flush=True)
    np.savez_compressed(o/'supported_initial_anisotropies_on_the_actual_shorter_conformal_torus_window.npz',knots=ts,
                       selected=j,net_coefficients=np.stack(controls_bank),denominator=Q,held=times,original_interval=sel)
    report(o,'physical_early_compensation_for_the_changed_initial_diameter_of_the_selected_shorter_torus_window.json',info)
if __name__=='__main__':main()
