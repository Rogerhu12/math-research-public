"""Assemble the genuine physical fields before selecting the independently improved material map."""
from canonical_joint_normal import np,json,Path,CanonicalWorld,material,SH,basis,report,integrated_velocities


def main():
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    pick=json.loads(Path('canonical_world_selection.json').read_text())
    world=CanonicalWorld(previous,pick['source'])
    ts=np.linspace(0.,1.,15);sites=material(SH,0.);raw=[];density=[]
    for t in ts:
        data=world.jets(t,sites);raw.append(data)
        tangent=data[:,1:3];density.append(.5*np.linalg.slogdet(tangent@tangent.swapaxes(1,2))[1])
    density=np.array(density)
    mid=(density.max(0)+density.min(0)).reshape(SH)/2
    spatial=[];diagnostics=[]
    for t,W in zip(ts,raw):
        c,r=basis(world,t,sites,W,mid);spatial.append(c);diagnostics.append(r)
        print('actual canonical Cartesian normal-response phase',t,r,flush=True)
    if max(r['adjoint'] for r in diagnostics)>2e-9:raise ArithmeticError(diagnostics)
    rates,rate_info=integrated_velocities(raw,sites,ts,SH)
    all_controls=np.concatenate([np.array(spatial),rates],axis=1)
    np.savez_compressed(out/'canonical-normal-density-physical-shape-directions.npz',source=pick['source'],
                        time=ts,cartesian=all_controls,base_six=np.array(raw))
    rate=np.array(rate_info['selected_rates'])
    data=dict(source=pick,phase_controls=diagnostics,measured_velocity=rate_info,
        maximum_adjoint_error=max(r['adjoint'] for r in diagnostics),
        sampled_conformal_error=max(r['chart_anisotropy'] for r in diagnostics),
        worst_relative_removed_area=max(r['area'] for r in diagnostics),
        complete_shape=all_controls.shape,nonrigid_projection_ranges=[rate[:,:,3].min(0),rate[:,:,3].max(0)],
        full_metric_speed_ranges=[rate[:,:,0].min(0),rate[:,:,0].max(0)])
    report(out,'complete-canonical-normal-response-and-velocity-comparison.json',data)
    print('full real canonical normal and integrated velocity fields', {k:v for k,v in data.items() if k not in ('phase_controls','measured_velocity')},flush=True)


if __name__=='__main__':
    main()
