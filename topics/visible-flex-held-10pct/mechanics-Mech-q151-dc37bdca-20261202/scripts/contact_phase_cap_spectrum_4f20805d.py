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
    bound=max(int(max(geom.cap_series[0][0]))+1,int(max(geom.cap_series[1][0]))+1,int(max(geom.cap_series[2][0])))
    if bound>=count//2:
        raise ValueError('Choose enough slots to keep distinct analytic positive and negative modes')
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


def full_phase_displacement(spectrum,u,angle,components):
    n=spectrum.shape[2]
    k=np.fft.fftfreq(n,1/n)
    a=np.deg2rad(angle)
    modal=(np.exp(-1j*k*a)-1)[:,None]*np.exp(1j*k[:,None]*u)
    y=np.einsum('jrkc,ku->jruc',spectrum,modal,optimize=True)
    return components(y.real,u,True).ravel()


def audit_cap_phase(geom,sp,en,plan,R,relative_operator):
    from q151_geometry import INNER
    report=[]
    phases=list(np.arange(2.5,180.,2.5))+plan['heldout_angles_deg']
    for probe,(q,u) in enumerate(((R*np.array(plan['probe_q_fractions']),np.array(plan['probe_u_rad'])),
              (R*np.array([.029,.177,.411,.731,.972]),np.array([.191,.741,1.437,2.399,3.913,4.821,5.701])),
              (INNER*np.array([.27,1/3,.37]),np.array([0.,.08,.2,1.57,3.14])))):
        for side in (-1,1):
            spec=analytic_cap_spectrum(geom,q,side,512)
            sampled=sp.columns(sp.spectra('cap',q,side),u)
            natural=np.asarray(geom.jets('cap',q,u,side=side))*150/geom.height
            lo=hi=norm=fft_error=0.;bank=[]
            for a in phases:
                truth=(np.asarray(geom.jets('cap',q,u,alpha=np.deg2rad(a),side=side))*150/geom.height-natural).ravel()
                ana=full_phase_displacement(spec,u,a,sp.components)
                delta=float(np.linalg.norm(ana-truth));ref=float(np.linalg.norm(truth))
                norm=max(norm,ref);lo=max(lo,delta)
                if ref:hi=max(hi,delta/ref)
                fft_error=max(fft_error,float(np.linalg.norm(sampled@sp.weights(a)-truth)))
                bank.append(ana)
            rec=dict(probe=probe,side=side,phase_count=len(phases),complete_analytic_slots=512,
                input_axis_maxima=[int(max(t[0])) for t in geom.cap_series],q_model=q.tolist(),u_rad=u.tolist(),
                direct_max_sixjet_norm=norm,analytic_to_direct_max_absolute=lo,
                analytic_to_direct_max_relative=hi if norm else None,
                fft256_to_direct_max_absolute=fft_error,zero_phase_analytic_norm=float(np.linalg.norm(full_phase_displacement(spec,u,0.,sp.components))))
            if probe<2:
                ideal=np.linalg.solve(en.sample_coeff.T,np.column_stack(bank[:71]).T).T
                rec['fft256_against_analytic_unit_span']=relative_operator(ideal,sampled@en.unit-ideal)
            report.append(rec)
    return report
