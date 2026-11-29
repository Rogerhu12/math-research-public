"""Full finite Fourier entrance from the genuine R877 cut; no inference from R881's U=1 traces."""
from fractions import Fraction as Q
import numpy as np
from r884_complete_nonrotational_cone_and_all_six_jets import FourierPort
from r884_certified_focus_and_both_marked_port_observers import cover,packed,upper_abs


def spectrum(v,origin):
    n=v.shape[0]
    if n%2!=1:raise ValueError("odd complete periodic grid required for the full real Fourier trace")
    z=np.fft.rfft(v,axis=0)/n
    angles=np.arange(len(z))*origin
    z=z*np.exp(-1j*angles).reshape((len(z),)+(1,)*(v.ndim-1))
    result=np.stack((2*z.real,-2*z.imag))
    result[0,0]*=.5;result[1,0]=0
    return result


def measured_cut(six_t,m,d,phi):
    """Freeze and identify the measured actual boundary rather than moving another cut."""
    f,ft,fs,_,fts,fss=np.asarray(six_t)
    n=np.cross(ft,fs)
    area=np.linalg.norm(n,axis=-1)
    if np.any(area<=0):raise ValueError("degenerate measured incoming normal")
    n=n/area[:,None]
    phi=np.asarray(phi,float)
    unwrapped=np.unwrap(phi)
    prescribed=unwrapped[0]+2*np.pi*np.arange(len(phi))/len(phi)
    err=float(np.max(abs(unwrapped-prescribed)))
    if err>8.e-14:raise ValueError("initial angular labels differ from a uniform full periodic grid")
    fields=dict(position=f,P=ft/m,T=fs/d,c=np.sum(n*fss,axis=-1)/d,q=np.sum(n*fts,axis=-1)/m)
    coeff={k:spectrum(v,unwrapped[0]) for k,v in fields.items()}
    port=FourierPort(coeff)
    discrepancies={k:port.angular(k,phi)[0]-v for k,v in fields.items()}
    # The new Fourier object is a literal finite trace. Its continuous angular evaluation
    # at the caller's exact labels is retained even when the nominal FFT spacing has roundoff.
    return port,dict(coefficients=coeff,source_rows=fields,six=six_t,actual_phi=phi,
                     nominal_grid_residual=err,literal_interpolation_discrepancies=discrepancies)


def fourier_cell(c,quarter,i,n):
    coef=[[Q.from_float(float(z)) for z in a] for a in c]
    mid=Q(2*i+1,2*n)
    a=(1-mid*mid)/(1+mid*mid);b=2*mid/(1+mid*mid)
    for _ in range(quarter):a,b=-b,a
    x,y=Q(1),Q(0)
    value=coef[0][0];der=Q(0);error=Q(0);der_error=Q(0)
    for k in range(1,len(coef[0])):
        x,y=x*a-y*b,x*b+y*a
        A,B=coef[0][k],coef[1][k]
        value+=A*x+B*y
        der+=k*(-A*y+B*x)
        # d(angle)/d(tan(half-angle))<=2, half-cell width=1/(2n).
        error+=Q(k,n)*(abs(A)+abs(B))
        der_error+=Q(k*k,n)*(abs(A)+abs(B))
    return [packed(value-error),packed(value+error)],[packed(der-der_error),packed(der+der_error)]


def finite_chart_cover(port,identifier,side,material,d0,d1,slope,subdivisions):
    rows=[]
    for quarter in range(4):
        for i in range(subdivisions):
            c,cp=fourier_cell(port.coefficients['c'],quarter,i,subdivisions)
            q,qp=fourier_cell(port.coefficients['q'],quarter,i,subdivisions)
            a=Q(quarter*subdivisions+i,4*subdivisions)
            b=a+Q(1,4*subdivisions)
            rows.append(dict(turn=[packed(a),packed(b)],quadrant=quarter,
                tangent_half_angle=[packed(Q(i,subdivisions)),packed(Q(i+1,subdivisions))],
                c=c,cprime=cp,q=q,qprime=qp))
    result=cover(rows,identifier,side,material,d0,d1,slope)
    result['cell_coordinate']='(quadrant + tan(local angle / 2)) / 4; original material azimuth is retained'
    return result
