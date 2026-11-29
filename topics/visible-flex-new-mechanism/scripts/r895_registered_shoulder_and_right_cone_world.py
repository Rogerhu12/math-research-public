"""One complete finite R895 Cartesian world in the original active-material labels.

The same periodic collocation rings and shared radial Hermite polynomial define the
cone and its two literal boundary traces. Endpoint adjustments and deviations from
the developed R884 source are measured, rather than used as metric identities.
"""
import numpy as np
from r859_material_two_jets_with_variations import Jet, variable, lift, dot
from r884_complete_nonrotational_cone_and_all_six_jets import evaluate,control
from r884_log_transverse_speed_closed_port import SlopeShoulders
from r895_complete_positive_material_clock import PhysicalClock
from r895_rotational_outgoing_wing_and_released_material_cauchy_traces import OuterWing
from r895_single_positive_length_and_complete_rounded_shoulder import RoundedShoulder
from r895_exact_meridian_length_and_unit_speed_bounds import certify
from r895_unit_speed_spatial_shoulders import Shoulder,add,sub,mul,unit


SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def hard(phi,inner):
    sin,cos=phi.sincos();zero=Jet(0.)
    if not inner:
        return ((1.02*cos,1.02*sin,zero-.61),(cos,sin,zero),(zero,zero,zero))
    rho=.75;g=1+rho*rho
    sin3,cos3=(3*phi).sincos();_,cos2=(2*phi).sincos()
    p=(rho*cos-rho**3*cos3/3,rho*sin+rho**3*sin3/3,rho*rho*cos2)
    v=(cos-rho*rho*cos3,sin+rho*rho*sin3,2*rho*cos2)
    bend=(-2*rho*cos3,2*rho*sin3,2*cos2)
    return p,mul(1/g,v),sub(mul(1/g**2,bend),mul(2*rho/g**3,v))


def collocation(joined,clock,amplitude,radial_cells,angular_count):
    if type(radial_cells) is not int or radial_cells<1 or angular_count<9 or angular_count%2!=1:
        raise ValueError('positive radial cells and odd full-period node count required')
    phase=np.arange(angular_count)*2*np.pi/angular_count
    s=np.linspace(float(clock.left),float(clock.right),radial_cells+1)
    radius=float(clock.d0)-.75*(s[:,None]-float(clock.right))
    source=joined.source(amplitude)
    val,diag=evaluate(source,radius,phase[None,:],float(clock.d0),-.75)
    direction=control(source,source.move('log_vertical_speed',1j*1.e-26),1.e-26,diag,
                      radius,phase[None,:],float(clock.d0),-.75)
    raw=np.stack((val[[0,1,3]],direction[[0,1,3]]))
    # [variation,radial order,knot,Fourier mode,Cartesian component].
    ft=np.fft.rfft(raw,axis=3)/angular_count
    return dict(radial=s,angles=phase,real=ft.real,imag=ft.imag,
                inverse_residual=float(np.max(np.abs(diag['inverse_residual']))),
                minimum_C=float(np.min(diag['C'])),minimum_H=float(np.min(diag['H'])),
                native_six=val,native_amplitude_column=direction)


def angular(half,phi,amplitude_direction):
    real,imag=half
    n=real.shape[2]
    field=[]
    for j in range(3):
        r=[]
        for i in range(3):
            v=real[0,j,0,i]+amplitude_direction*real[1,j,0,i]
            for k in range(1,n):
                sn,cs=(k*phi).sincos()
                r0=real[0,j,k,i]+amplitude_direction*real[1,j,k,i]
                i0=imag[0,j,k,i]+amplitude_direction*imag[1,j,k,i]
                v+=2*(cs*r0-sn*i0)
            r.append(v)
        field.append(tuple(r))
    position,speed,bend=field
    speed1=unit(speed);bend1=sub(bend,mul(dot(speed1,bend),speed1))
    return (position,speed1,bend1),dict(speed_squared_debit=float(np.max(np.abs(dot(speed,speed).value-1))),
                bend_tangent_debit=float(np.max(np.abs(dot(speed1,bend).value))))


def bridge(left,right,h,x):
    v,a,c=left;w,b,d=right
    y=1-x
    l=y**3*(1+3*x+6*x*x);r=x**3*(1+3*y+6*y*y)
    lp=x*y**3*(1+3*x);rp=-y*x**3*(1+3*y)
    lpp=x*x*y**3/2;rpp=y*y*x**3/2
    # Shared Hermite cardinal representation avoids rounding two unrelated endpoint control nets.
    return tuple(l*v[j]+r*w[j]+h*(lp*a[j]+rp*b[j])+h*h*(lpp*c[j]+rpp*d[j]) for j in range(3))


def physical_controls(side,names,values,dvalues,phi,ratios):
    # Optional periodic angular harmonics use original material radians on both complete shoulders.
    logs=[Jet(0.) for _ in range(10)]
    bows=[[Jet(0.) for _ in range(3)] for _ in range(8)]
    for (site,kind,i,j,harmonic,sine),q,dq in zip(names,values,dvalues,strict=True):
        if site!=side:continue
        if harmonic<0 or sine not in (0,1) or (not harmonic and sine):raise ValueError('invalid periodic control')
        sn,cs=(harmonic*phi).sincos();coeff=Jet(coefficients={(0,0,0):q,(0,0,1):dq})*(sn if sine else cs)
        if kind=='duration' and 0<=i<10 and j==0:logs[i]+=coeff
        elif kind=='bow' and 0<=i<8 and 0<=j<3:bows[i][j]+=coeff
        else:raise ValueError('different three-dimensional shape control')
    return [ratios*ell.exp() for ell in logs],bows


def rounded_controls(side,names,values,dvalues,phi):
    rates=[Jet(0.),Jet(0.)]
    roll=Jet(0.)
    for (site,kind,i,j,harmonic,sine),q,dq in zip(names,values,dvalues,strict=True):
        if site!=side:continue
        if harmonic<0 or sine not in (0,1) or (not harmonic and sine) or j!=0:
            raise ValueError('invalid rounded shoulder control')
        sn,cs=(harmonic*phi).sincos()
        value=Jet(coefficients={(0,0,0):q,(0,0,1):dq})*(sn if sine else cs)
        if kind=='rate' and i in (0,1):rates[i]+=value
        elif kind=='roll' and i==0:roll+=value
        else:raise ValueError('different rounded shoulder parameter')
    return rates,roll


class RegisteredShoulders:
    def __init__(self,h,radial_cells=4,angular_count=65,method="rounded",sign=1,integration_order=24):
        if not isinstance(h.joined,SlopeShoulders):raise ValueError('R895 requires the original log-slope cone')
        if method not in ('rounded','hodograph','outgoing') or sign not in (-1,1):raise ValueError('invalid shoulder construction')
        self.method=method;self.sign=sign;self.order=integration_order
        self.book=h.book;self.joined=h.precision_port;self.law=h.precision_law
        self.clock=PhysicalClock(self.law);self.cells=radial_cells;self.count=angular_count
        self.outer=OuterWing(self) if method=='outgoing' else None
        self.clock_record=self.book.unit('R895_shared_whole_arclength_and_source_control_enclosures',
                             [self.law.terminal['new_material'],self.joined.clock,self.joined.zcut],lambda:self.clock.record)
        if self.clock_record!=self.clock.record:raise ValueError('different registered arclength')

    def material(self,t,phi,amplitude,shape=(),values=(),direction=(),da=0.,certification=None):
        # Fixed material tensors t x phi, with one true full parameter variation in every jet.
        if not (-.15<=amplitude<=.15) or len(set(map(tuple,shape)))!=len(shape):
            raise ValueError('wrong log amplitude or duplicate physical controls')
        if any(row[0] not in ('inner','outer') for row in shape):
            raise ValueError('different shoulder identity')
        tt=np.asarray(t,dtype=float);pp=np.asarray(phi,dtype=float)
        if tt.ndim!=1 or pp.ndim!=1 or not len(tt) or not len(pp):
            raise ValueError('nonempty separate radial and angular vectors required')
        c=self.clock
        tjet=variable(tt[:,None],(1,0,0))
        s=c.at(tjet)
        angle=variable(pp[None,:],(0,1,0));sn,cs=angle.sincos()
        key=[self.joined.port_id,self.cells,self.count,float(amplitude),str(c.left),str(c.right),str(c.d0),self.joined.zcut]
        rec=self.book.unit('R895_complete_R884_strip_at_shared_finite_material_rings',key,
                lambda:collocation(self.joined,c,amplitude,self.cells,self.count))
        ajet=Jet(coefficients={(0,0,0):0.,(0,0,1):float(da)})
        ends=[];errors=[]
        for j in range(self.cells+1):
            edge,deb=angular((rec['real'][:,:,j],rec['imag'][:,:,j]),angle,ajet)
            ends.append(edge);errors.append(deb)
        left,right=float(c.left),float(c.right)
        inside=(s.value>=left)&(s.value<=right)
        out=(Jet(0.),Jet(0.),Jet(0.))
        seals={}
        for side,start,endpoints,length,mask in (
                ('inner',0.,(hard(angle,True),ends[0]),left,s.value<left),
                ('outer',right,(ends[-1],hard(angle,False)),float(c.total)-right,s.value>right)):
            if not np.any(mask):continue
            if side=='outer' and self.outer is not None:
                pos,seals[side]=self.outer.evaluate(tjet,s,angle,ends[-1],shape,values,direction,bridge)
                out=tuple(z.where(mask,w) for z,w in zip(pos,out,strict=True))
                continue
            d=sub(endpoints[1][0],endpoints[0][0])
            frac=(1-dot(d,d).sqrt()/length)/160
            unit_angle=(-sn,cs,Jet(0.))
            if self.method=='hodograph':
                fractions,bows=physical_controls(side,shape,values,direction,angle,frac)
                shoulder=Shoulder(*endpoints,length,unit_angle,turn_fractions=fractions,bows=bows)
            else:
                rates,roll=rounded_controls(side,shape,values,direction,angle)
                shoulder=RoundedShoulder(*endpoints,length,unit_angle,rate_logs=rates,roll=roll,
                                         bow_sign=self.sign,n=self.order)
            u=(s-start).where(mask,0.)
            if side=='outer':
                u=Jet(coefficients={**u.c,(0,0,0):np.where(tt[:,None]==1.,length,u.value)})
            pos,seals[side]=shoulder.at(u)
            if certification is not None and self.method in ("rounded","outgoing"):
                seals[side]["meridian_bounds"]=certify(self.book,shoulder,[side,key],**certification)
            out=tuple(z.where(mask,w) for z,w in zip(pos,out,strict=True))
        for j in range(self.cells):
            a,b=rec['radial'][j:j+2]
            mask=inside&(s.value>=a)&((s.value<b) if j+1<self.cells else (s.value<=b))
            if not np.any(mask):continue
            u=((s-a)/(b-a)).where(mask,0.)
            pos=bridge(ends[j],ends[j+1],b-a,u)
            out=tuple(z.where(mask,w) for z,w in zip(pos,out,strict=True))
        ref=np.broadcast_to(0.,(len(tt),len(pp)))
        def rows(k):
            return np.stack([np.stack([v.at(i,j,k)+ref for v in out],axis=-1) for i,j in SIX])
        return dict(six=rows(0),column=rows(1),shoulder_records=seals,shared_ring_normalization=errors,
              native_inverse_residual=rec['inverse_residual'],minimum_native_C=rec['minimum_C'],
              minimum_native_H=rec['minimum_H'],original_target_must_be_read_separately=True)

    def blend(self,parent,parent_column,native,b,db):
        if not 0<=b<=1:raise ValueError('closed blend interval required')
        new=native['six'];difference=new-parent
        body=parent if b==0 else (new if b==1 else parent+b*difference)
        # parent_column is the complete retained field in the specified joint direction.
        derivative=(1-b)*parent_column+b*native['column']+db*difference
        return body,derivative
