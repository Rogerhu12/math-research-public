"""Real marked six-jet fields and their material Gram derivatives for R859.

The velocity and displacement are separate finite Fourier/Hermite functions.
Body evaluation and its parameter differential use the same displacement and
the same implicitly inverted length primitive at each requested material label.
"""
import numpy as np
from r851_native_paid_book import aid,plain,sha
from r859_material_two_jets_with_variations import Jet,dot,lift,material_partial,variable
from r859_positive_meridian_clocks import make_clock,assign,Primitive
from r859_two_ended_periodic_angular_transport import (TimeFourier,boundary_label,build_flow,
    controls,corrected_label,geometric_speed,total_mark_defect)

SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def vectors(field,angles,width):
    """World six at one radius. Values have one column, variations have width."""
    m=len(angles)
    base=np.array([[np.broadcast_to(z.at(i,j),(m,1))[:,0] for z in field] for i,j in SIX])
    cols=np.array([[np.broadcast_to(z.at(i,j,1),(m,width)) for z in field] for i,j in SIX])
    return np.moveaxis(base,1,-1),np.moveaxis(cols,1,-2)


def raw_circle(world,q,r,angles,columns,side='right'):
    y=world.field(variable(float(r),(1,0,0)),variable(angles[:,None],(0,1,0)),q,columns,side=side)
    return vectors(y,angles,len(columns))


def saved_flow(book,world,q,knots,angles,columns,steps):
    """One resumable physical table per radius, then one small RK propagation."""
    token=[aid(q),aid(knots),aid(angles),list(columns),int(steps)]
    data=[]
    for r in knots:
        def sample_velocity():
            y,dy=raw_circle(world,q,r,angles,columns)
            return list(geometric_speed(y,dy))
        data.append(book.unit('R859_local_geometric_velocity_and_variations',
                         [aid(q),float(r),aid(angles),list(columns)],sample_velocity))
    def propagate():
        f,err=build_flow(knots,angles,*[np.array([r[j] for r in data]) for j in range(4)],
                         substeps=steps)
        # Save the literal Fourier coefficients directly. Rehydration never fits
        # those same values again or reruns an already integrated characteristic.
        base=np.array([[[[t.value for t in p] for p in az] for az in row] for row in f.rows])
        vq=np.array([[[[t.at(0,0,1) for t in p] for p in az] for az in row] for row in f.rows])
        return dict(base=base,variation=vq,endpoint_error=err)
    record=book.unit('R859_complete_finite_angular_characteristic_and_variations',token,propagate)
    return rehydrate_flow(knots,record),float(record['endpoint_error'])


def rehydrate_flow(knots,record):
    obj=object.__new__(TimeFourier);obj.t=np.asarray(knots);obj.radial_order=2
    obj.rows=[[[[Jet(coefficients={(0,0,0):x,(0,0,1):p}) for x,p in zip(b,c,strict=True)]
                for b,c in zip(v,w,strict=True)] for v,w in zip(row,other,strict=True)]
              for row,other in zip(record['base'],record['variation'],strict=True)]
    return obj


def positive_angular_map(flow,max_angles=32768):
    """Numerical all-angle lower estimate for each Bernstein coefficient of P_x.

    Uses derivative-of-trigonometric-polynomial Lipschitz allowance. Transcendental
    and sum roundoff have no directed enclosure in this numerical solver.
    """
    lower=np.inf;worst=None;sampled=np.inf;largest=0
    for i,h in enumerate(np.diff(flow.t)):
        x=np.array([[[[float(z.value) for z in p] for p in flow.rows[j][n]]
                     for j in range(3)] for n in (i,i+1)])
        c=x[...,0]+1j*x[...,1]
        nodes=controls([c[n,j] for n in range(2) for j in range(3)],h)
        for a,p in enumerate(nodes):
            k=np.arange(len(p));C=1j*k*p
            curvature=2*np.sum(k*k*np.abs(p))
            m=max(64,4*len(k))
            while True:
                # irfft scales its inverse by 1/m. Here every original k is a
                # non-Nyquist frequency on this more finely sampled full circle.
                values=1+np.fft.irfft(m*C,n=m)
                zero=float(np.min(values));lo=zero-np.pi*curvature/m
                if lo>0 or zero<=0 or m>=max_angles:break
                m=min(2*m,max_angles)
            sampled=min(sampled,zero);largest=max(largest,m)
            if lo<lower:lower=lo;worst=[i,a,int(np.argmin(values)),m]
    return dict(lower=float(lower),sampled_lower=float(sampled),worst=worst,
                most_angle_samples=largest,directed_interval=False)


def scalar(z):
    return float(np.asarray(z).item())


def pack(z):
    return [[list(k),np.asarray(v)] for k,v in z.c.items()]


def unpack(z):
    return Jet(coefficients={tuple(k):np.asarray(v) for k,v in z})


def physical_point(world,q,cols,flow,clock,t,targets,side='right'):
    x,root,phys,ref,_=clock;tjet=variable(float(t),(1,0,0))
    v,read=assign(phys,ref,tjet,side=side)
    s=corrected_label(flow,v,x,root,side=side)
    y=world.field(v,s,q,cols,side=side)
    six=np.array([[scalar(z.at(i,j)) for z in y] for i,j in SIX])
    der=np.array([[np.broadcast_to(z.at(i,j,1),(len(cols),)) for z in y] for i,j in SIX])
    _,u,w,*_=six;_,du,dw,*_=der;m,D=targets
    err=np.array([u@u/m**2-1,u@w/(m*D),w@w/D**2-1])
    J=np.stack((2*u@du/m**2,(u@dw+w@du)/(m*D),2*w@dw/D**2))
    eig=max(abs(np.linalg.eigvalsh([[err[0],err[1]],[err[1],err[2]]])))
    return dict(six=six,six_columns=der,gram=err,gram_columns=J,spectral=float(eig),
                original_radius=scalar(v.value),original_angle=scalar(s.value),clock=read,
                map_six=np.array([[scalar(z.at(i,j)) for z in (v,s)] for i,j in SIX]),
                radius_column_directions=np.broadcast_to(v.at(0,0,1),(len(cols),)),
                meridian_speed_actual=float(np.linalg.norm(u)),
                assigned_speed=scalar(ref.at(tjet).value))


def endpoint_residual(flow,x,cols):
    row=total_mark_defect(flow,Jet(x))
    return scalar(row.value),np.broadcast_to(row.at(0,0,1),(len(cols),))


def clock_record(primitive,width):
    # Only x and q derivatives are present in the coefficients at fixed native radius.
    def pack_table(rows):
        sizes=[len(x) for x in rows];n=max(sizes)
        base=np.zeros((len(rows),n,3));variation=np.zeros(base.shape+(width,))
        for i,row in enumerate(rows):
            for j,z in enumerate(row):
                for b in range(3):
                    base[i,j,b]=z.c.get((0,b,0),0.)
                    variation[i,j,b]=z.c.get((0,b,1),0.)
        return dict(sizes=sizes,base=base,variation=variation)
    return [pack_table(primitive.rows),pack_table(primitive.integrals)]


def read_clock(x,record):
    out=object.__new__(Primitive);out.x=np.asarray(x)
    def decode(data):
        rows=[]
        for i,n in enumerate(data['sizes']):
            r=[]
            for j in range(n):
                c={(0,0,0):data['base'][i,j,0]}
                for b in range(3):
                    a=data['base'][i,j,b];v=data['variation'][i,j,b]
                    if b and a!=0:c[0,b,0]=a
                    if np.any(v):c[0,b,1]=v
                r.append(Jet(coefficients=c))
            rows.append(r)
        return rows
    out.rows,out.integrals=map(decode,record)
    out.totals=[r[0] for r in out.integrals]+[out.integrals[-1][-1]]
    return out


def batch_meridians(book,world,q,flow,knots,cols,xvals,h,reference,flow_id):
    """Evaluate angularly independent material rays together on every shared raw radius.

    A unit contains the actual acceleration and velocity operands before creating
    single-meridian cubics. A timeout can resume at the first unpaid physical ring.
    """
    xs=[variable(float(x),(0,1,0)) for x in xvals];width=len(cols)
    roots=[];root_reads=[]
    for a,x in zip(xvals,xs,strict=True):
        def compute(x=x):
            v,read=boundary_label(flow,x)
            return pack(v),read
        row,read=book.unit('R859_true_outer_material_label_and_its_variations',
                           [flow_id,float(a)],compute)
        roots.append(unpack(row));root_reads.append(read)
    def together(arr):
        keys=set.union(*(set(v.c) for v in arr))
        return Jet(coefficients={k:np.vstack([np.broadcast_to(v.c.get(k,0.),
                    (width if k[2] else 1,)) for v in arr]) for k in keys})
    kind='R859_literal_clock_and_native_integral_coefficients'
    def ckey(x):return [flow_id,float(x),float(h)]
    def name(x):return kind+'-'+sha(plain([book.id,kind,ckey(x)]).encode())+'.npz'
    def get_clock(i,make):
        row=book.unit(kind,ckey(xvals[i]),make)
        return xs[i],roots[i],read_clock(knots,row[0]),read_clock(knots,row[1]),row[2]
    if all(name(x) in book.saved for x in xvals):
        def missing():raise FileNotFoundError('missing saved native meridian controls')
        return [get_clock(i,missing) for i in range(len(xs))]
    xall=together(xs);hall=together(roots)
    speed=[[] for _ in xs];slopes=[[] for _ in xs]
    def split(kv,i):
        return Jet(coefficients={tuple(k):np.asarray(v)[i] if k[2] else np.asarray(v)[i,0]
                                  for k,v in kv})
    for i,r in enumerate(knots):
        def point(r=r):
            v=variable(float(r),(1,0,0));a=corrected_label(flow,v,xall,hall)
            y=world.field(v,a,q,cols)
            d=[material_partial(z,1) for z in y];dd=[material_partial(z,2) for z in y]
            vel=dot(d,d).sqrt();slope=dot(d,dd)/vel
            def full(jet):
                return [[list(k),np.broadcast_to(v,(len(xs),width if k[2] else 1)).copy()]
                        for k,v in jet.c.items()]
            return full(vel),full(slope)
        ts,ds=book.unit('R859_all_requested_meridian_speed_germs_on_one_real_circle',
                     [flow_id,aid(np.asarray(xvals,float)),i],point)
        for j in range(len(xs)):
            speed[j].append(split(ts,j));slopes[j].append(split(ds,j))
    result=[]
    for i,(r0,sv,dv) in enumerate(zip(root_reads,speed,slopes,strict=True)):
        def build(r0=r0,sv=sv,dv=dv):
            phys,ref,read=make_clock(knots,sv,dv,reference,h)
            return [clock_record(phys,width),clock_record(ref,width),dict(inverse_outer=r0,
                scale=scalar(read['scale'].value),length=scalar(read['full_length'].value),
                assigned_lower=read['assigned_lower'],measured_lower=read['measured_lower'])]
        result.append(get_clock(i,build))
    return result
