"""A single hard-ended C2 material realization of the complete R861 shooting trial.

The image has the exact same moving surface and stationary marked cap as the
spatial trial. Shooting and curvature observations are preserved independently
of this finite reconstruction of material coordinates.
"""
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable,positive_inverse,bernstein
from r859_two_ended_periodic_angular_transport import TimeFourier,outer_angle,controls
from r859_true_material_flow_measurement import SIX,scalar


def cap_label(phi):
    x=variable(float(phi),(0,1,0))
    n=np.floor(float(phi)/(2*np.pi))
    h,err=positive_inverse(x,2*np.pi*n,2*np.pi*(n+1),
                            outer_angle,lambda s:outer_angle(s,1))
    return x,h,err


def from_column(x,dx):
    data={(0,0,0):float(x)}
    if len(dx):data[0,0,1]=dx
    return Jet(coefficients=data)


def local_slopes(x,z):
    h=np.diff(x);sec=[(b-a)/d for a,b,d in zip(z,z[1:],h)]
    first=[sec[0]];second=[Jet(0.)]
    for i in range(1,len(z)-1):
        a,b=h[i-1:i+1];l,r=sec[i-1:i+1]
        first.append((b*l+a*r)/(a+b));second.append(2*(r-l)/(a+b))
    return first+[sec[-1]],second+[Jet(0.)]


def positive_length(x,z):
    h=np.diff(x);sec=[(b-a)/d for a,b,d in zip(z,z[1:],h)]
    if min(float(v.value) for v in sec)<=0:raise ValueError('sampled path reverses its true length clock')
    derivative=[sec[0]]
    for l,r in zip(sec,sec[1:]):
        # Homogeneous power harmonic mean. Both adjacent Bernstein middle
        # gaps stay positive since 2^(1/6)<1.25, with the exact constant-speed limit.
        derivative.append(2**(1/6)*l*r/(((l**6+r**6).log()/6).exp()))
    derivative.append(sec[-1])
    rows=[]
    for i,d in enumerate(h):
        rows.append(controls([z[i],derivative[i],Jet(0.),z[i+1],derivative[i+1],Jet(0.)],d))
    return rows


def invert_cell(v0,v1,C,target):
    h=v1-v0;D=[5*(r-l)/h for l,r in zip(C,C[1:])]
    def f(v):return bernstein(C,(v-v0)/h)
    def g(v):return bernstein(D,(v-v0)/h)
    return positive_inverse(target,v0,v1,f,g)


def material_peak_field(world,q,cols,table,t,field_v,field_s):
    y=world.field(field_v,field_s,q,cols)
    six=np.array([[scalar(z.at(i,j)) for z in y] for i,j in SIX])
    six_q=np.array([[np.broadcast_to(z.at(i,j,1),(len(cols),)) for z in y] for i,j in SIX])
    D=table['radii'][np.searchsorted(table['material_knots'],t)]
    speed=np.mean(table['peak_length_derivatives'][float(t).hex()][0])
    u,v=six[1]/speed,six[2]/D
    gram=np.array([u@u-1,u@v,v@v-1])
    other=None
    if cols and world.at_physical_knot(float(field_v.value)):
        other=world.field(field_v,field_s,q,cols,side='left')
        other=np.array([[np.broadcast_to(z.at(i,j,1),(len(cols),)) for z in other] for i,j in SIX])
    return dict(actual_six=six,actual_six_columns=six_q,gram=gram,
                other_spatial_one_sided_six_columns=other,clock=[field_v.value,field_s.value])


def interpolate_path(shoot,raw,fit_times,phi,material,book,world,q,cols,mark_key):
    path=shoot['raw_path'];angles=np.asarray(phi)
    nz=len(raw);nt=len(fit_times);na=len(angles)
    width=path[0]['columns'].shape[-1]
    values=np.zeros((2,nt,na));delta=np.zeros((2,nt,na,width))
    first=np.asarray(material['material_knots']);second=np.asarray(material['arclength_knots'])
    ids=np.searchsorted(first,fit_times)
    if np.any(ids>=len(first)) or not np.array_equal(first[ids],fit_times):
        raise ValueError('material fit times must be actual fixed reference rows')
    fractions=second[ids]/second[-1];worst=0.;peaks=[]
    for a,initial in enumerate(angles):
        angle=[from_column(v['values'][0,a],v['columns'][0,a]) for v in path]
        length=[from_column(v['values'][2,a],v['columns'][2,a]) for v in path]
        la=np.asarray([z.value for z in length]);slope,second_s=local_slopes(raw,angle)
        cells=positive_length(raw,length)
        def angular_full(row,k,index):
            z=from_column(row['values'][index,a],row['columns'][index,a])
            for j in (1,2):
                f=2 if j==2 else 1
                z.c[0,j,0]=row['angle_base'][k,j-1,a]/f
                if width:z.c[0,j,1]=row['angle_columns'][k,j-1,a]/f
            return z
        full_angle=[angular_full(row,0,0) for row in path]
        full_length=[angular_full(row,1,2) for row in path]
        full_slope,full_second=local_slopes(raw,full_angle)
        full_cells=positive_length(raw,full_length)
        # These are unscaled b(t) observations; only the separate hard chart below
        # rescales the endpoint of each ray. The interval records the exact target.
        for t in (.7870063867460947,.7884615384615384):
            idx=int(np.searchsorted(first,t))
            if idx>=len(first) or first[idx]!=t:raise ValueError('unbound original peak radius')
            ell=second[idx]
            item=dict(material_t=t,ray=a,launch=float(initial),reference_arclength=float(ell),
                      true_target_enclosure=material['arclength_enclosures'][idx],outer_length=float(la[-1]))
            if not la[0]<=ell<=la[-1]:
                item['status']='outside the actual finite ray length'
            else:
                i=int(np.clip(np.searchsorted(la,ell,side='right')-1,0,nz-2))
                h=raw[i+1]-raw[i]
                m,mt=[float(np.mean(x)) for x in material['peak_length_derivatives'][float(t).hex()]]
                target=Jet(coefficients={(0,0,0):float(ell),(1,0,0):m,(2,0,0):mt/2})
                u,report=invert_cell(raw[i],raw[i+1],full_cells[i],target)
                C=controls([full_angle[i],full_slope[i],full_second[i],full_angle[i+1],full_slope[i+1],full_second[i+1]],h)
                z=bernstein(C,(u-raw[i])/h)
                if not all(np.isfinite([u.value,z.value])):raise ValueError('nonfinite unscaled original peak')
                geo=book.unit('R861_unscaled_original_peak_actual_cartesian_six_and_full_columns',
                              [mark_key,t,a],lambda:material_peak_field(world,q,cols,material,t,u,z))
                item['measured_unscaled_material_Gram']=geo['gram'].tolist()
                item['full_unscaled_six_paid']=True
                item.update(status='inside the realized finite ray',v=float(u.value),s=float(z.value),
                            length_inverse_error=report['residual'])
            peaks.append(item)
        for j in range(1,nt-1):
            t=fit_times[j];target=length[-1]*fractions[j]
            i=int(np.clip(np.searchsorted(la,float(target.value),side='right')-1,0,nz-2))
            u,report=invert_cell(raw[i],raw[i+1],cells[i],target)
            worst=max(worst,report['residual'])
            h=raw[i+1]-raw[i]
            C=controls([angle[i],slope[i],second_s[i],angle[i+1],slope[i+1],second_s[i+1]],h)
            s=bernstein(C,(u-raw[i])/h)
            step=t**3*(10+t*(-15+6*t))
            for l,z in enumerate((u-t,s-initial-step*(angle[-1]-initial))):
                values[l,j,a]=z.value;delta[l,j,a]=np.broadcast_to(z.at(0,0,1),(width,))
    return values,delta,worst,peaks


def tensor(fit_times,base,columns):
    """True C2 radial Hermite spline; the ageometric hard repair has no end traces."""
    h=np.diff(fit_times);bb=[];cc=[]
    for v,p in zip(base,columns,strict=True):
        def jets(q):
            hd=h.reshape((-1,)+(1,)*(q.ndim-1));sec=np.diff(q,axis=0)/hd
            d=np.zeros_like(q);dd=np.zeros_like(q)
            d[1:-1]=(hd[1:]*sec[:-1]+hd[:-1]*sec[1:])/(hd[1:]+hd[:-1])
            dd[1:-1]=2*(sec[1:]-sec[:-1])/(hd[1:]+hd[:-1])
            return [q,d,dd]
        bb.append(jets(v));cc.append(jets(p))
    return [TimeFourier(fit_times,v,p) for v,p in zip(bb,cc,strict=True)]


def realize(world,q,cols,fields,t,phi,scale,target,side='right'):
    x,h,herr=cap_label(phi);time=variable(float(t),(1,0,0))
    step=time**3*(10+time*(-15+6*time))
    v=time+scale*fields[0].read(time,x)
    s=x+step*(h-x)+scale*fields[1].read(time,x)
    y=world.field(v,s,q,cols,side=side)
    six=np.array([[scalar(z.at(i,j)) for z in y] for i,j in SIX])
    dc=np.array([[np.broadcast_to(z.at(i,j,1),(len(cols),)) for z in y] for i,j in SIX])
    U,V=six[1:3];du,dv=dc[1:3];m,D=target
    A=U@U/m**2-1;B=U@V/(m*D);C=V@V/D**2-1
    J=np.stack((2*U@du/m**2,(U@dv+V@du)/(m*D),2*V@dv/D**2))
    det=scalar(v.at(1,0)*s.at(0,1)-v.at(0,1)*s.at(1,0))
    return dict(six=six,six_columns=dc,gram=np.array([A,B,C]),gram_columns=J,
                original_radius=scalar(v.value),original_angle=scalar(s.value),
                eta=float(np.linalg.norm([[A,B],[B,C]],ord=2)),det=det,
                clock_six=np.array([[scalar(z.at(i,j)) for z in (v,s)] for i,j in SIX]),
                hard_inverse_residual=herr['residual'])


def orientation_bound(fields,scale):
    """An absolute-coefficient sufficient estimate over every radius and angle.

    This numerical full-domain estimate includes roundoff in its reported
    status. A directed computation is needed to convert it into a certificate.
    """
    limit=np.inf;worst_v=np.inf
    a=.75**2/3;lower=(1-a)/(1+3*a)
    for i,d in enumerate(np.diff(fields[0].t)):
        estimates=[]
        for f in fields:
            z=np.asarray([[[[float(p.value) for p in pair] for pair in f.rows[j][n]]
                           for j in range(3)] for n in (i,i+1)])
            c=z[...,0]+1j*z[...,1]
            row=np.array(controls([c[n,j] for n in range(2) for j in range(3)],d))
            k=np.arange(row.shape[1]);weight=np.where(k==0,1.,2.)
            dt=np.max(np.abs(5*np.diff(row,axis=0)/d)@weight)
            da=np.max(np.abs(row)@(k*weight))
            estimates.append((dt*scale,da*scale))
        (vt,va),(st,sa)=estimates
        vv=1-vt;ss=lower-sa
        det=vv*ss-va*(st+1.875*np.arcsin(a)) if vv>0 and ss>0 else -np.inf
        limit=min(limit,det);worst_v=min(worst_v,vv)
    return dict(determinant_lower=float(limit) if np.isfinite(limit) else None,
                raw_radial_increase_lower=float(worst_v),directed=False,
                sufficient_numerical_estimate=bool(limit>0 and worst_v>0))
