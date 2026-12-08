"""Price physical constraints that are invariant under the pending choice of a positive interior material chart."""
from canonical_joint_normal import (np,json,Path,CanonicalWorld,material,SH,Station,GeometryConstraints,
                                   E,Retract,B,moment,invariants,variation,report)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    pick=json.loads(Path('canonical_world_selection.json').read_text())
    world=CanonicalWorld(p,pick['source']);cap=world.cap*world.lam
    bank=np.load(p/'canonical-normal-density-physical-shape-directions.npz')
    if str(bank['source'])!=world.source:raise ValueError('mismatched physical bank')
    ts,shape=bank['time'],bank['cartesian'];positions=material((65,73),.549)
    values=[];rows=[];offset=[0];dx=[];report_geom=[];err=[];hr=[];sing=[]
    mx=[];mom=[];dmom=[];dmark=[]
    for i,t in enumerate(ts):
        s=Station(world,t);end=t==0 or t==1
        wg=world.jets(t,positions);geo=GeometryConstraints(wg,cap/10,cap if t==0 else None,100)
        regular=E.Basis(s.Z,*SH,2);coords=E.Basis(positions,*SH,2)
        WV=Retract(s.W,B,1.);LV=Retract(wg,B,1.)
        sg=[];rs=[];vel=[];me=[];hres=[]
        if end:
            Fp=world.jets(t,world.labels);atmark=E.Basis(world.labels,*SH,2);LP=Retract(Fp,B,1.)
            mx.append(Fp[:,0]);mom.append(moment(s.harmonic))
        for j,c in enumerate(shape[i]):
            raw=regular.jets(c);eta=-s.op.R@variation(s.harmonic,raw,s.shape);sg.append(eta)
            _,delta=LV.apply(np.zeros(6),eta[:,None]);gv=coords.jets(c)+delta[0];rs.append(geo.column(gv))
            if j in (0,len(shape[i])-1) and i in (0,len(ts)//2,len(ts)-1):
                v=geo.check(gv);err.append(v)
                if v>4e-5:raise ArithmeticError(('true physical focal/chord/diameter derivative',v))
            _,correct=WV.apply(np.zeros(6),eta[:,None]);mw=raw+correct[0]
            hres.append(abs(variation(s.harmonic,mw,s.shape)).max())
            if end:
                _,u=LP.apply(np.zeros(6),eta[:,None]);vel.append((atmark.jets(c)+u[0])[:,0])
                h=2e-5;lo=moment(invariants(s.W-h*mw,s.shape)[1]);hi=moment(invariants(s.W+h*mw,s.shape)[1])
                me.append((hi-lo)/(2*h))
        if end:dmom.append(me);dmark.append(vel)
        values.append(geo.values);rows.append(np.array(rs).T);offset.append(offset[-1]+len(geo.values));dx.append(sg)
        report_geom.append([geo.max_curvature,geo.full_sampled_chord_upper,max(geo.diameter,default=0)])
        hr.append(max(hres));sing.append(s.min_response)
        print('actual independent physical constraints before the material fit',i,t,len(geo.values),report_geom[-1],hr[-1],flush=True)
    np.savez_compressed(out/'actual-canonical-physical-contact-harmonic-and-signed-differentials.npz',source=world.source,
                        time=ts,sampled_geometry=report_geom,affine_response=dx,contact_values=np.concatenate(values),
                        contact_jacobian=np.vstack(rows),row_offsets=offset,marks=mx,moments=mom,motion_jacobian=dmark,moment_jacobian=dmom)
    result=dict(phase=len(ts),constraints=offset[-1],normal_modes=len(shape[0]),minimum_actual_return_response=min(sing),
                true_period_and_area_linear_residual=max(hr),physical_contact_derivative=max(err),geometry=np.max(report_geom,axis=0))
    report(out,'actual-canonical-physical-constraint-and-period-derivative-audit.json',result)
    print('complete independent physical and endpoint derivative bank',result,flush=True)


if __name__=='__main__':main()
