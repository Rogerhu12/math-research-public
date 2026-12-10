"""Initial diameter under a fully released SPD matrix on the physical world eleven."""
from pathlib import Path
import numpy as np
from flint import arb
from forward_bounds import I,Spline,mob,mob_bounds,radius,integer_diameter,linear
from endpoint_conformal_proof import DEN as WDEN
from protect_tensor_peaks_and_move_actual_marked_periods import DEN
from true_compact_disks_and_initial_diameter import displacement
from common_global_load_rotation import FourierField


def root_enclosure(row,gain):
    cells=list(row)
    if len(cells)!=6:raise ArithmeticError('three diagonal and three symmetric axes required')
    a,b,c,d,e,f=[arb(int(x))/DEN*gain for x in cells]
    E=np.asarray([[a,d,e],[d,b,f],[e,f,c]],object)
    eta=max(sum(abs(x) for x in v).upper() for v in E)
    if not eta<arb(1)/5:raise ArithmeticError('principal square-root series range')
    I0=np.asarray([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    total=I0.copy();power=I0.copy();coef=arb(1)
    for i in range(1,16):
        power=power@E;coef=coef*(arb(3)/2-i)/i
        total=total+power*coef
    rem=(eta**16/(1-eta)).upper()
    lo=np.array([[np.nextafter(float((v-rem).lower()),-np.inf) for v in w] for w in total])
    hi=np.array([[np.nextafter(float((v+rem).upper()),np.inf) for v in w] for w in total])
    return I(lo,hi),(1+eta).sqrt().upper()


class InitialGauge:
    def __init__(self,B,saved,p):
        self.B=B;self.s0=arb(B.proof['physical_s0'][1]).upper()
        if not self.s0>0:raise ArithmeticError('true initial world scale')
        broad=np.load(p/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
        field=FourierField()
        if not np.array_equal(broad['waves'],field.waves):raise ArithmeticError('physical Fourier spatial normalization')
        extra=arb(0)
        for k,row in zip(np.repeat(field.waves,2,axis=0),broad['ticks'][11]):
            k2=int(k@k)
            if k2==0:raise ArithmeticError('zero wave requires separate amplitude')
            extra+=sum((arb(int(x))/DEN)**2 for x in row).sqrt()/(arb('6.28')*arb(k2).sqrt()*(1+arb('0.074')*k2))
        self.delta=(extra+max(displacement(v) for v in saved['selected'])).upper()
        self.cloud=None;self.receipts=[]
    def rows(self,x,features):
        # These are design cuts on the real material images. They are never the final diameter.
        n=1007;v=np.arange(n)+.5;z=2*v/n-1;theta=v*np.pi*(3-np.sqrt(5.))
        u=np.column_stack((np.sqrt(1-z*z)*np.cos(theta),np.sqrt(1-z*z)*np.sin(theta),z))
        ds=[]
        for axes in np.array_split(u,20):
            val=x@axes.T;ds.extend(x[np.argmax(val,axis=0)]-x[np.argmin(val,axis=0)])
        d=np.unique(np.round(ds,13),axis=0)
        target=float(self.B.cap)*1.00025
        return features(d),target**2-np.einsum('ij,ij->i',d,d)
    def prepare(self):
        m=self.B.g['maps'];ticks=m['centers'][0]
        if not np.array_equal(np.rint(ticks),ticks):raise ArithmeticError('true initial conformal vector')
        den=int(m['denominator']);b=I(ticks)/den
        K=Spline(I(self.B.K[0])/WDEN);_,_,h=mob_bounds(K.radius,K.D,[K.H[0][0],K.H[1][1]],b)
        n=512;unit=2**24;P=[];delta=0.
        for start in range(0,n*n,4096):
            v=np.arange(start,min(n*n,start+4096));u=I(np.column_stack((v//n,v%n)))/n
            Z=mob(K.at(u),b);q=np.rint((Z.l+Z.h)*(unit/2)).astype(np.int64)
            delta=max(delta,radius(Z-I(q)/unit));P.append(q)
        # The true value on each material square is within this error of the bilinear convex hull.
        self.error=((arb(float(h[0]))+arb(float(h[1])))/(8*n*n)+arb(delta)).upper()
        self.cloud=np.vstack(P);self.unit=unit;self.grid=n
    def upper(self,row,gain,old):
        if not gain or not np.any(row):return old.upper()
        if self.cloud is None:self.prepare()
        A,norm=root_enclosure(row,gain);P=[];rounding=0.
        for start in range(0,len(self.cloud),4096):
            Z=linear(I(self.cloud[start:start+4096])/self.unit,A)
            q=np.rint((Z.l+Z.h)*(self.unit/2)).astype(np.int64)
            rounding=max(rounding,radius(Z-I(q)/self.unit));P.append(q)
        d,it=integer_diameter(np.vstack(P))
        raw=(arb(int(d)).sqrt()/self.unit+2*(arb(rounding)+norm*self.error)).upper()
        cap=(self.s0*raw+2*norm*self.delta).upper()
        self.receipts.append(dict(gain=float(gain),grid=self.grid,scaled_squared_diameter=int(d),visits=it,
            original_vertex_error=str(self.error),transformed_vertex_error=rounding,additions=str(self.delta),cage_cap=str(cap),spectral_cap=str(old)))
        return min(old,cap).upper()
