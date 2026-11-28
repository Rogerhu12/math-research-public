"""Independently pay the actual signed interior translations of the two U windows."""
import numpy as np
import r765_radial_transfer as transfer

pair,model=transfer.pair,transfer.model


def inspect(build,phase,degree,paid,physics,identity):
    if not phase:return dict(phase=0.,preferred=[0,0],source_identity=True)
    zero=np.zeros(3*len(model.shoulders.tags(degree)))
    lu,per=build.ring.LU,build.ring.length
    s=np.r_[(2.+lu*np.array([.10,.50]))/per,(4.+lu+lu*np.array([.10,.50]))/per]
    r=build.radius_at(np.array([.40]));paid.ensure(phase,s)
    records=[]
    for order in (14,22):
        key=[phase,degree,identity(s),order]
        base=paid.get('r765_actual_undisturbed_U_positions',key,
                        lambda:physics.reconstructed(build,phase,zero,degree,r,s,order)[0])
        kernel=paid.get('r765_interior_witness_kernel',key,
                         lambda:transfer.kernel(build,phase,degree,r,s,order,physics.true_breaks))
        values=[np.asarray(base)[0,:,0]];changes=[]
        for sign in (-1,+1):
            y=pair.initial(phase,degree,(sign,sign))
            rec=paid.get('r765_true_signed_interior_displacement',key+[sign],
                           lambda:transfer.partial(kernel,zero,y))
            delta=rec['position_and_s'][0,:,0,0]
            changes.append(delta);values.append(values[0]+delta)
        signed=(changes[0]+changes[1])/2.
        # These finite checks use independent material quadratures. The
        # continuum estimates and exact complete paired endpoint are separate.
        if (max(abs(signed[[0,2]]))>1.e-12 or np.max(signed[[1,3]])>=-2.3e-6*np.sqrt(phase)):
            raise ArithmeticError('R765 true middle physical entities do not exhibit the established signed change')
        vals=np.asarray(values)
        slope=abs(vals[:,1::2]-vals[:,::2])/(lu*.40*1.23)
        sel=np.argmax(slope,axis=0);chosen=np.array([0,-1,1])[sel]
        if np.min(np.max(slope,axis=0))<=3.6e-6*np.sqrt(phase):
            raise ArithmeticError('R765 actual U secants lost their material slope witness')
        records.append(dict(absolute_x=vals,signed_average=signed,secant_lower_bounds=slope,preferred=chosen))
    if np.max(abs(records[0]['signed_average']-records[1]['signed_average']))>3.e-9:
        raise ArithmeticError('independent R765 interior displacement integrals disagree')
    return dict(phase=phase,orders=[14,22],preferred=records[1]['preferred'].tolist(),checks=records)
