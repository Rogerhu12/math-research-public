"""Write and integer-check the three physical images of the e296 marked meridian.

The sampling grid is in the native atlas before the material diffeomorphism.
Thus each vertex is in the reparametrized image and the four stationary
image markers keep their dedicated sampling rings. The mesh indexes track
the native grid, not the material witness used in the full-family proof.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp


IDS = ('221df1fa71782a592bcbf515396bbebc73beb8f502bac02b467d4b604b99df91',
       '9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e',
       '30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77',
       '2f5019365443595fcc94b39d54247860528f9279568994a66b450bd720de6990',
       'e296e81fe300396f76d26549b77dd9f70bf29fa3a6d76daafd8299c5d5de42f5')


def integration(end):
    d = .045
    root = (-.3883029695-.3883029692)/2
    amp=1.12**4

    def shape(v):
        if v < d:
            x=v/d
            qa=1-x+2*x*x/7
            qb=5-6*x+2*x*x
            return d*d*x**5*qa,d*x**4*qb,v*qa/qb,qa*(20-30*x+12*x*x)/qb**2
        f=v*v-d*v+2*d*d/7
        fp=2*v-d
        return f,fp,f/fp,2*f/fp**2

    def radius(v,inner):
        w=np.sqrt(2-v*v)
        y=v*w
        yp=2*(1-v*v)/w
        ypp=2*v*(1-v*v)/w**3-4*v/w
        b=.2 if inner else root
        a=-.75 if inner else .75
        rr=(1. if inner else 1.12)+a*y+b*y**6
        ry=a+6*b*y**5
        return rr,ry*yp,ry*ypp+30*b*y**4*yp*yp

    def rate(v,state):
        p,s,q=state
        f,fp,beta,alpha=shape(v)
        rr,rv,rw=radius(v,False)
        a=8*(rv*alpha-rw*beta)/rr
        bv=-1.25*amp*fp*p
        cv=3*amp*rv*p
        speed=np.sqrt(rv**2+(1.25*fp)**2+(10*bv**2+cv**2)/320000)
        return a*s/f,fp*p,speed

    h=d*2**-22
    a0=8*.75*np.sqrt(2)*.8/1.12
    p0=1+a0*h
    initial=(p0,shape(h)[0]*(1+5*a0*h/6),h*rate(h,(p0,shape(h)[0],0))[2])
    left=solve_ivp(rate,(h,d),initial,rtol=3e-13,atol=(1e-15,1e-22,1e-16),
                   max_step=.00015,method='DOP853',dense_output=True)
    right=solve_ivp(rate,(d,end),left.y[:,-1],rtol=3e-13,atol=1e-15,
                    max_step=.0004,method='DOP853',dense_output=True)
    if not left.success or not right.success:
        raise ArithmeticError('original arclength integration failed')

    def static(j,t):
        if j==3:
            v=1-t
            return np.hypot(radius(v,True)[1],1.25*shape(v)[1])
        x=max(0,(1+.12*t-1.02)/.1)
        p=amp*1.12/3
        z=3*amp
        zz=3*8*.8*amp/1.12
        a=10*p-.4*z+.005*zz
        b=-15*p+.7*z-.01*zz
        c=6*p-.3*z+.005*zz
        cv=x*x*(3*a+x*(4*b+5*c*x))/.1
        return .12*np.sqrt(1+cv**2/320000)

    @lru_cache(maxsize=256)
    def arc(j,t):
        if j==5:
            extra=(left.sol(max(h,t)) if t<=d else right.sol(t))[2] if t else 0.
            return arc(4,1.)+extra
        pt=1-d if j==3 else 1/6
        integral=quad(lambda v:static(j,v),0,t,points=[pt] if 0<pt<t else None,
                      epsabs=3e-14,epsrel=3e-14)[0]
        return integral+(arc(3,1.) if j==4 else 0.)
    return arc,arc(5,end),lambda v:shape(v)[0]


def read(directory, ids=IDS, native="native", controls=("chart", "first", "last")):
    def desc(s):return json.loads((directory/s).read_text())
    raw=[(directory/k/'pva.f64le').read_bytes() for k in (native,'band')]
    if [sha256(v).hexdigest() for v in raw]!=list(ids[:2]) or raw[0][-2952:]!=raw[1][-2952:]:
        raise ValueError('physical waist or retained cut mismatch')
    h=desc(native+'/identity.json')
    bh=desc('band/identity.json')
    xs=[np.array(x) for x in h['knots']]
    a,b=np.frombuffer(raw[0],'<f8').reshape(179,3,3,41).copy(),np.frombuffer(raw[1],'<f8').reshape(217,3,3,41).copy()
    yy=[a[:65],a[65:114],a[114:]]
    for j,i,f in [(0,-1,0),(2,0,-1)]:
        yy[j][i]=yy[1][f]*np.array([1.,25*np.sqrt(2)/4,625/8])[None,:,None]
    yy[0][0,:,0,::2]=0
    yy[0][0,:,1,1::2]=0
    yy[0][0,:,2,::2]=-400*yy[0][0,:,1,::2]/391
    b[0,2,1,0]=391/160
    b[0,2,2,0]=5/2
    c=[desc(k+'.json') for k in controls]
    if len(c)!=len(ids)-2 or any(sha256(np.asarray(v['coefficients'],'<f8').tobytes()).hexdigest()!=tag or v['parent']!=ids[0]
           for v,tag in zip(c,ids[2:])) or c[2]['previous']!=ids[3]:
        raise ValueError('physical controls mismatch')
    for i,v in enumerate(c[3:],3):
        if v['previous']!=ids[i+1] or v['material']!=ids[2] or v['ancestors']!=list(ids[3:i+2]):
            raise ValueError('inconsistent later Cartesian displacement')
    groups=[(v['radial_spans'],v['angular_order'],np.asarray(v['coefficients']),
             v.get('inner_equator_free',False)) for v in c[1:]]
    return xs,yy,np.array(bh['knots'])[::-1],b[::-1],groups


def hermite(ts,vals,t):
    i=max(0,min(len(ts)-2,np.searchsorted(ts,t,side='right')-1))
    h=ts[i+1]-ts[i]
    p,v,a=vals[i].transpose(1,0,2);y,w,b=vals[i+1].transpose(1,0,2)
    ds=h/5
    dd=h*h/20
    co=np.stack((p,p+ds*v,p+2*ds*v+dd*a,y-2*ds*w+dd*b,y-ds*w,y))
    x=(t-ts[i])/h
    while len(co)>1:co=co[:-1]+x*(co[1:]-co[:-1])
    return co[0]


def radial_coefficients(spans,modes,coeff,q,inner_free):
    def basis(x):
        a=np.abs(x)
        return np.where(a<1,2/3-a*a+a**3/2,np.maximum(2-a,0)**3/6)
    if not inner_free:
        centers=np.arange(spans-3)+2
        return basis(spans*q-centers)@coeff.reshape(spans-3,3*modes+2)
    centers=np.arange(spans-1)
    left=basis(spans*q-centers)
    reflected=basis(spans*q+centers)
    odd=left+reflected
    odd[0]=left[0]
    even=left-reflected
    orders=np.r_[0:modes+1,1:modes+1,0:modes+1]
    values=coeff.reshape(spans-1,3*modes+2)
    return np.where(orders%2,odd@values,even@values)


def emit(root,out,ids=IDS,native="native",controls=("chart", "first", "last"),frame_id="e296",full_group=None,material=None,additional_full=()):
    xs,yy,bx,bp,groups=read(root,ids,native,controls)
    arc,total,primitive=integration(xs[2][-1])
    full_groups=((full_group,)+tuple(additional_full)) if full_group is not None else ()
    if full_groups:
        full_arc,full_length,_=integration(1.)
        if not 3.138 < full_length < 3.142:
            raise ArithmeticError('invalid full meridian arclength')
    if not 2.28287<total<2.2829:
        raise ArithmeticError('invalid meridian arclength')
    unique=lambda values:np.unique(np.round(np.asarray(values),15))
    local=np.array([-.00315,-.0021,-.00125,-.00065,0.,.00065,.00125,.0021,.00315])
    u=unique(np.r_[np.arange(36)*2*np.pi/36,*[(v+local)%(2*np.pi) for v in (0,2*np.pi/3,4*np.pi/3)]])
    spec=spec_from_file_location('integer_mesh',Path(__file__).with_name('3f95_short_waist_mesh_embedding.py'))
    verifier=module_from_spec(spec);spec.loader.exec_module(verifier)
    out.mkdir(exist_ok=True,parents=True)
    receipts=[]
    for phase in range(3):
        h=phase*np.pi/4
        rows=[];heights=[]
        for chart in range(6):
            upper=chart<3;j=5-chart if upper else chart
            ts=list(np.arange(14)/14)
            if j==4:ts.extend((1.12-1.01-local)/.12 if upper else (1.01+local-1)/.12)
            ts=unique(ts)
            angle=u-h+(np.pi if upper else 0.)
            tr=np.outer(angle,np.arange(41));cs=np.cos(tr);sn=np.sin(tr)
            for vt in ts:
                t=1-vt if upper else vt
                on_band=j==5 and t>=bx[0]
                co=hermite(bx,bp,t) if on_band else hermite(xs[j-3],yy[j-3],t)
                x,y,z=cs@co[0],sn@co[1],cs@co[2]
                if not on_band:
                    v=1-t if j==3 else t;cut=.55 if j==3 else .54
                    w=1. if j==4 else (1-v/cut)**3*(1+3*v/cut+6*(v/cut)**2) if v<cut else 0.
                    F=0. if j==4 else primitive(v)
                    z=z+w*(-1.196+1.25*F-.012*(x*x+y*y-1.05**2)-z)
                    q=arc(j,float(t))/total
                    for nr,m,coeff,inner_free in groups:
                        real=radial_coefficients(nr,m,coeff,q,inner_free)
                        x=x+cs[:,:m+1]@real[:m+1]
                        y=y+sn[:,1:m+1]@real[m+1:2*m+1]
                        z=z+cs[:,:m+1]@real[2*m+1:]
                for nr,m,coeff,inner_free,_ in full_groups:
                    q=full_arc(j,float(t))/full_length
                    real=radial_coefficients(nr,m,coeff,q,inner_free)
                    x=x+cs[:,:m+1]@real[:m+1]
                    y=y+sn[:,1:m+1]@real[m+1:2*m+1]
                    z=z+cs[:,:m+1]@real[2*m+1:]
                pos=np.stack((np.cos(h)*x-np.sin(h)*y,np.sin(h)*x+np.cos(h)*y,z),axis=1)
                if upper:pos=-pos
                if j==4:
                    r=1+.12*t
                    for site,rank in ([(0,1),(2*np.pi/3,2),(4*np.pi/3,3)] if upper else [(0,4)]):
                        d=((r-1.01*np.cos(u-site))**2+(1.01*np.sin(u-site))**2)/.003**2
                        add=np.where(d<1,1e-7*d**(1+rank/12)*np.maximum(1-d,0)**6,0.)
                        pos[:,2]+=add;heights.append(np.max(add))
                rows.append(pos)
        pts=np.array(rows);index=np.arange(np.prod(pts.shape[:2])).reshape(pts.shape[:2])
        u1=np.roll(index,-1,axis=1);r1=np.roll(index,-1,axis=0);both=np.roll(r1,-1,axis=1)
        faces=np.vstack([np.stack((index,u1,both),axis=-1).reshape(-1,3),
                         np.stack((index,both,r1),axis=-1).reshape(-1,3)])
        pts=pts.reshape(-1,3);tri=pts[faces];normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        volume=np.einsum('ij,ij->',tri[:,0],normal)/6
        if volume<0:tri=tri[:,[0,2,1]];normal=-normal;volume=-volume
        lengths=np.linalg.norm(normal,axis=1)
        if lengths.min()<1e-14 or max(heights)<1e-10:raise ArithmeticError('degenerate triangle or unresolved marks')
        frame=out/f'marked-meridian-{frame_id}-phase-{phase}.stl'
        def line(x):return ' '.join(format(float(v),'.17g') for v in x)
        with frame.open('w') as target:
            target.write(f'solid marked-meridian-{frame_id}\n')
            for n,t in zip(normal/lengths[:,None],tri):
                target.write('facet normal '+line(n)+'\nouter loop\n')
                for p in t:target.write('vertex '+line(p)+'\n')
                target.write('endloop\nendfacet\n')
            target.write(f'endsolid marked-meridian-{frame_id}\n')
        if frame.stat().st_size>=5000000:raise ArithmeticError('STL size')
        receipt=verifier.verify(frame)
        receipt.update(phase_over_pi=('0','1/4','1/2')[phase],signed_volume=volume,marker_max=max(heights))
        receipts.append(receipt);print(json.dumps(receipt),flush=True)
    report=dict(entity=list(ids),arclength=total,meshes=receipts)
    if full_group is not None:
        report.update(replacement_material=material,added_full_meridian_group=full_group[4],full_arclength=full_length)
    if additional_full:
        report['subsequent_full_meridian_groups']=[group[4] for group in additional_full]
    (out/'mesh-check.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('field_root',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args();emit(args.field_root,args.output)
