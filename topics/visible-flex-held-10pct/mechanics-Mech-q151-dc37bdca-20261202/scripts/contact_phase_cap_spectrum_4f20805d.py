"""Independent cap phase checks using the frozen producer's finite Cartesian series."""
import numpy as np

def analytic_cap_spectrum(geom,q,side,count):
    """Cartesian coefficient derivatives of the producer's finite polynomial cap.

    The material-fixed flat markers cancel in F_alpha-F_0. The polar-height
    constant also has zero phase derivative. The radial cutoff and each
    q/u derivative are applied before conversion to cylindrical components.
    """
    from q151_geometry import _cutoff
    from q151_ritz import ORD
    q=np.ascontiguousarray(q,dtype=float)
    support=int(max(np.max(geom.cap_series[a][0]) for a in range(3)))
    if support+1>=count//2:
        raise ValueError('The analytic cap source exceeds this angular sampling bandwidth')
    center=support+2
    cart=np.zeros((6,len(q),2*center+1,3),complex)
    v,d,dd=_cutoff(q)
    radial=geom._radial(q.tobytes())
    zeros=np.zeros(len(q))
    for axis in range(3):
        modes=geom.cap_series[axis][0]
        for j,raw_mode in enumerate(modes):
            m=int(raw_mode)
            data=[radial[axis][i][:,j] for i in range(3)]
            if axis==2:
                data=[side*x for x in data]
            flat=([q,np.ones_like(q),zeros] if axis<2 and m==1 else [zeros]*3)
            diff=[x-y for x,y in zip(data,flat)]
            blend=[flat[0]+v*diff[0],
                   flat[1]+v*diff[1]+d*diff[0],
                   flat[2]+v*diff[2]+2*d*diff[1]+dd*diff[0]]
            for k in ([-m,m] if m else [0]):
                factor=(1 if m==0 else (-.5j*np.sign(k) if axis==1 else .5))
                for jet,(i,l) in enumerate(ORD):
                    cart[jet,:,center+k,axis]+=factor*(1j*k)**l*blend[i]
    # Include the signed polar height before the m=0 projection.
    cart[0,:,center,2]+=side*geom.pole
    result=np.zeros((6,len(q),count,3),complex)
    for k in range(-support-1,support+2):
        low,high=cart[:,:,center+k-1],cart[:,:,center+k+1]
        result[:,:,k%count,0]=(low[...,0]+high[...,0])/2+(low[...,1]-high[...,1])/(2j)
        result[:,:,k%count,1]=-(low[...,0]-high[...,0])/(2j)+(low[...,1]+high[...,1])/2
        result[:,:,k%count,2]=cart[:,:,center+k,2]
    return result*(150/geom.height)


def audit_cap_phase(geom,sp,en,plan,R,relative_operator):
    report=[]
    phases=list(np.arange(2.5,180.,2.5))+plan['heldout_angles_deg']
    for probe,(fractions,u) in enumerate(((plan['probe_q_fractions'],plan['probe_u_rad']),
              ([.029,.177,.411,.731,.972],[.191,.741,1.437,2.399,3.913,4.821,5.701]))):
        q=R*np.array(fractions);u=np.array(u)
        for side in (-1,1):
            spec=analytic_cap_spectrum(geom,q,side,sp.count)
            direct=sp.columns(spec,u)
            sampled=sp.columns(sp.spectra('cap',q,side),u)
            natural=np.asarray(geom.jets('cap',q,u,side=side))*150/geom.height
            max_abs=max_rel=0.
            for a in phases:
                source=(np.asarray(geom.jets('cap',q,u,alpha=np.deg2rad(a),side=side))*150/geom.height-natural).ravel()
                delta=direct@sp.weights(a)-source
                max_abs=max(max_abs,float(np.linalg.norm(delta)))
                max_rel=max(max_rel,float(np.linalg.norm(delta)/np.linalg.norm(source)))
            ideal=direct@en.unit
            discrepancy=(sampled-direct)@en.unit
            report.append(dict(probe=probe,side=side,phase_count=len(phases),analytic_to_direct_max_absolute_sixjet=max_abs,
                analytic_to_direct_max_relative_sixjet=max_rel,analytic_mode_upper_bound=int(max(np.max(t[0]) for t in geom.cap_series))+1,
                fft_against_analytic_unit_span=relative_operator(ideal,discrepancy)))
    return report
