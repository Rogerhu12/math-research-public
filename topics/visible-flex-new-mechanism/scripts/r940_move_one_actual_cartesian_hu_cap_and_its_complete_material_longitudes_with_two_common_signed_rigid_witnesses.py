"""Continue one saved Cartesian Hu cap and its coordinates with independent signed multi-mark bounds."""
from pathlib import Path
import sys
import json

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares

import r940_release_a_full_registered_cartesian_cap_through_an_odd_horizontal_disk_map_and_two_independent_vertical_profiles as actual


def phase_basis(P):
    rr=P.radii;nu=P.angular
    init=P.initial_registered.reshape(6,len(rr),nu,3)
    a=init[1];b=init[2]
    density=np.linalg.norm(np.cross(a,b),axis=2)/np.maximum(1e-12,np.sum(b*b,axis=2))
    rate=np.minimum(45,np.median(density,axis=1))
    clock=PchipInterpolator(rr,rate).antiderivative()
    # All phase derivatives are zero on open neighborhoods of both the pole and the fixed rim.
    pairs=((.018,.115,.32,1.050),(.075,.41,.59,1.052),(.29,.60,.83,1.049))
    cols=[];grad=[]
    for a,b,c,d in pairs:
        column=[];der=[]
        for dep in rr:
            x=float(clock(dep));dx=float(clock(dep,1))
            l=actual.world.old.cutoff(x,float(clock(a)),float(clock(b)))
            u=actual.world.old.cutoff(x,float(clock(c)),float(clock(d)))
            column.append((1-l[0])*u[0]);der.append(dx*((1-l[0])*u[1]-l[1]*u[0]))
        cols.append(column);grad.append(der)
    return np.asarray(cols).T,np.asarray(grad).T


def registered(block,t,variables,jet=False):
    P=block[1];rr=P.radii;nu=P.angular;clock=t*t*(3-2*t)
    count=6 if jet else 3
    shape=P.apply(clock*variables[:13])[:count].reshape(count,len(rr),nu,3)
    if not hasattr(P,'phase_values'):P.phase_values=phase_basis(P)
    V,D=P.phase_values;phase=V@(clock*variables[13:]);dr=D@(clock*variables[13:])
    freq=np.fft.rfftfreq(nu)*nu
    multiplier=np.exp(1j*phase[:,None]*freq)
    shifted=np.fft.irfft(np.fft.rfft(shape,axis=2)*multiplier[None,:,:,None],n=nu,axis=2)
    shifted[1]+=dr[:,None,None]*shifted[2]
    initial=P.initial_registered.reshape(6,len(rr),nu,3)
    U=initial[2];R=initial[1];ell=np.linalg.norm(U,axis=2)
    m=(U*R).sum(2)/ell;H=(R*R).sum(2)-m*m
    if np.any(H<=0):raise ArithmeticError('singular true initial registration')
    e2=shifted[2]/ell[:,:,None];e1=(shifted[1]-m[:,:,None]*e2)/np.sqrt(H)[:,:,None]
    E=(e1*e1).sum(2);F=(e1*e2).sum(2);G=(e2*e2).sum(2);mid=(E+G)/2;rad=np.hypot((E-G)/2,F)
    if jet:
        # The psi'' term is tangent. These three rows represent the second form after projection.
        shifted[3]+=2*dr[:,None,None]*shifted[4]+dr[:,None,None]**2*shifted[5]
        shifted[4]+=dr[:,None,None]*shifted[5]
        return shifted.reshape(6,-1,3).transpose(1,0,2),initial[1:3].reshape(2,-1,3).transpose(1,0,2)
    return (mid+rad-1).ravel(),(1-mid+rad).ravel(),shifted[0].reshape(-1,3),initial[0].reshape(-1,3)


def marks(x,y):
    # Each listed point represents equal masses at genuine opposite labels. For the
    # equator the conservative radius 1.35 decreases each squared rotation residual.
    ang=np.arange(32)*2*np.pi/32;c=np.cos(ang);s=np.sin(ang)
    fixed=np.vstack((np.c_[1.06*c,1.06*s,np.full(len(c),.315)],
                     np.c_[1.35*c,1.35*s,np.zeros(len(c))]))
    return np.vstack((x,fixed)),np.vstack((y,fixed))


def signed_rms(x,y,sign,w,pose=False):
    U,v,V=np.linalg.svd((w[:,None]*y).T@x);direction=sign*np.linalg.det(U@V)
    R=(U*np.array([1.,1.,direction]))@V
    dist=np.sum((x@R.T-y)**2,axis=1)
    result=float(np.sqrt(max(0.,w@dist)))
    return (result,dist) if pose else result


def make_weights(x,y,sign,count=18):
    w=np.zeros(len(x));w[-64:]=.55/64
    picks=np.arange(0,len(x)-64,max(1,(len(x)-64)//40));w[picks]=.45/len(picks)
    for _ in range(count):
        value,d=signed_rms(x,y,sign,w,True)
        j=int(np.argmax(d));best=value;win=None
        for step in (.50,.30,.16,.085,.045,.022,.010,.004,.001):
            q=(1-step)*w;q[j]+=step
            # Centered antipodal weights avoid a translation ambiguity at degenerate poses.
            v=signed_rms(x,y,sign,q)
            if v>best+1e-12:best=v;win=q
        if win is None:break
        w=win
    return w


def fit(c,parent,make,all_values,rr):
    source=json.loads(next(parent.rglob('triangular-world-map-of-the-actual-centrally-opposite-hu-sphere.json')).read_text())
    if len(source['independent'])!=4 or source['construction'][0]['start']!=0:
        raise ValueError('the independently assessed first full spatial fit is required')
    prior=np.array(source['construction'][0]['coefficients'])
    sections=next(v for v in source['independent'] if v['tag']=='construction-0')['sections']
    extras=[max(sections,key=lambda q:q[k])['t'] for k in ('focal','ordinary','opposite','gram')]
    tt=sorted(set([0.,.27,.5,.72,1.]+list(map(float,extras))))
    base=make(79,48,rr,tt);goal=.3*2.70259
    report={'parent':prior.tolist(),'time_samples':tt,'phase_proposals':[],'fits':[],'independent':[]}
    out=c['out']/'full-registered-shape-and-two-signed-global-poses-of-the-hu-caps.json'
    def save():
        tmp=out.with_suffix('.partial');tmp.write_text(json.dumps(report,separators=(',',':')));tmp.replace(out)
    def endpoint(block,v,nit):
        hi,lo,y,x=registered(block,1.,v);x,y=marks(x,y)
        weights=[make_weights(x,y,sg,nit) for sg in (1,-1)]
        lower=[signed_rms(x,y,sg,w) for sg,w in zip((1,-1),weights)]
        return max(hi.max(),lo.max()),min(lower),weights,lower
    zero=np.r_[prior,np.zeros(3)]
    init=registered(base[0.],0.,zero)
    if max(init[0].max(),init[1].max())>5e-10:raise ArithmeticError('moving material phase contaminated the initial metric')
    choices=[]
    for a in (0.,-.85,.85,-1.8,1.8,-3.0,3.0):
        for b,d in ((0.,0.),(-.55*a,.25*a),(-a,.60*a)):
            v=np.r_[prior,a,b,d];G,mark,_,both=endpoint(base[1.],v,9)
            report['phase_proposals'].append(dict(phase=[a,b,d],gram=G,signed=both))
            choices.append((G+30*max(0.,goal-mark),v))
    save()
    starts=[]
    for _,v in sorted(choices,key=lambda q:q[0]):
        if all(np.linalg.norm(v[13:]-q[13:])>.35 for q in starts):starts.append(v)
        if len(starts)==2:break
    lower=np.r_[np.maximum(prior-.65,[-.88,-1.6,-2,-1.5,-2,-2,-2,-3,-3,-3,-3,-.8,-.8]),[-4.1]*3]
    upper=np.r_[np.minimum(prior+.65,[1.32,1.6,2,1.5,2,2,2,3,3,3,3,.8,.8]),[4.1]*3]
    for iseed,v in enumerate(starts):
        for stage in range(2):
            _,_,weights,_=endpoint(base[1.],v,28)
            def residual(q):
                res=[]
                for t in tt[1:]:
                    physical,stat=all_values(t,base,q[:13]);g1,g2,y,x=registered(base[t],t,q)
                    for i,u in enumerate((g1,g2,*physical[2:])):
                        scores=np.maximum(0.,u if i<2 else u-1.)
                        top=np.partition(scores,-8)[-8:];res.extend(np.sort(top)/np.sqrt(8))
                    res.extend([abs(stat['area_ratio']-1),4*max(0.,.270259-stat['centered_radius']),
                        4*max(0.,.540518-stat['outward_center']),max(0.,stat['rim']-1)])
                    if t==1.:
                        x,y=marks(x,y)
                        for sign,w in zip((1,-1),weights):
                            res.append((38.+20*iseed)*max(0.,goal-signed_rms(x,y,sign,w)))
                return np.r_[res,.025*(q[:13]-prior),.025*q[13:]]
            step=least_squares(residual,v,bounds=(lower,upper),max_nfev=13,ftol=3e-5,xtol=2e-5,gtol=2e-6,diff_step=3e-5)
            v=step.x.copy();G,mg,_,b=endpoint(base[1.],v,32)
            report['fits'].append(dict(seed=iseed,stage=stage,coefficients=v.tolist(),gram=G,signed=b,
                                    residual=float(np.linalg.norm(residual(v)))))
            save();print('TRUE CARTESIAN AND MATERIAL HOTSPOT UPDATE',iseed,stage,G,b,flush=True)
    fine_rr=np.unique(np.r_[rr,np.linspace(.0012,1.059,81),np.array(c['Plate'].SPANS).ravel()])
    t2=sorted(set(tt+[.091,.181,.371,.461,.619,.817,.919,.969]))
    fine=make(173,128,fine_rr,t2)
    for label,q in [('retained',zero)]+[(f"s{v['seed']}-{v['stage']}",np.array(v['coefficients'])) for v in report['fits']]:
        rows=[]
        for t in t2:
            _,st=all_values(t,fine,q[:13]);g1,g2,y,x=registered(fine[t],t,q)
            row=dict(t=t,gram=float(max(g1.max(),g2.max())),focal=st['focal'],ordinary=st['ordinary'],
                     opposite=st['opposite'],rim=st['rim'],area=st['area_ratio'],radius=st['centered_radius'],
                     center=st['outward_center'],maximum_material_displacement=float(np.linalg.norm(y-x,axis=1).max()))
            if t==1.:
                x,y=marks(x,y);row['witnesses']=[]
                for sg in (1,-1):
                    w=make_weights(x,y,sg,64);ids=np.flatnonzero(w>0)
                    row['witnesses'].append(dict(sign=sg,lower=signed_rms(x,y,sg,w),ids=ids.tolist(),weights=w[ids].tolist()))
            rows.append(row)
        report['independent'].append(dict(label=label,sections=rows));save()
        print('INDEPENDENT COMPLETE MATERIAL PHASE AND MULTIPLE RIGID MARKS',label,
              {k:max(s[k] for s in rows) for k in ('gram','focal','ordinary','opposite','rim')},
              [(q['sign'],q['lower']) for q in rows[-1]['witnesses']],rows[-1]['maximum_material_displacement'],flush=True)


if __name__=='__main__':
    base=Path(sys.argv[-1])
    actual.world.main(sys.argv[1:-1],experiment=lambda c:actual.run(c,base,continuation=fit))
