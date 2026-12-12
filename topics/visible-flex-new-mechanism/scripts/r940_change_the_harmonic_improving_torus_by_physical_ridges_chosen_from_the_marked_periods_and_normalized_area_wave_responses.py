"""Apply true spatial ridges to the fully repaired harmonic torus with one frozen complete comparison metric."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import repaired_harmonic_world as base
import certified_affine_ridge as ridge
import joint_harmonic_area_rows as wave

parent=base.repair.parent
UNIT=ridge.UNIT
RUN=48941024517
HASH='dbb6c56f5f1689c610d2e3be277e0e29a0487ebe6be4bb2c9a3269b1a367153e'
REFERENCE=F(21,16)
OUT='physical_harmonic_ridges_on_the_same_full_initial_torus_comparison_tensor.json'
PAR='actual_nonlinear_harmonic_and_period_ridge_fields_on_the_repaired_harmonic_torus.npz'
I=np.eye(3)


def harmonic_stresses(section,initial):
    summary,ca,_=wave.price(section,initial)
    force=section.gradient(ca).reshape(-1,2,3)
    h=section.h;W=np.linalg.inv(np.linalg.cholesky(initial.h.H))
    eig,V=np.linalg.eigh(W@h.H@W.T)
    d=W.T@V[:,-1];alpha=h.forms@d
    hforce=(2*h.energy_stress(alpha,alpha)@h.tangent)/(eig[-1]*np.prod(h.shape))
    if eig[-1]-eig[0]<1.e-8:hforce*=0
    return summary,force,float(np.log(eig[-1])),hforce.reshape(-1,2,3)


def responses(W,T,raw,initial,area_sites,r):
    s=wave.Section(raw[:,1:3].reshape(*initial.shape,2,3),area_sites,initial.k)
    info,Fwave,H,Fperiod=harmonic_stresses(s,initial)
    val,V=np.linalg.eigh(T@T.swapaxes(1,2));lo=val[:,0];hi=val[:,1]
    baseline,scale=ridge.score(lo,hi,1.)
    neutral=np.array([1.,0.,0.,1.,0.,0.,0.,0.,float(scale)])
    weights=((0.,0.),(.9,.4),(2.4,.8),(5.,1.8))
    best=[(float(baseline),neutral.copy()) for _ in weights]
    ia=np.argsort(lo)[:16];ib=np.argsort(hi)[-16:];v0=V[ia,:,0];v1=V[ib,:,1]
    a0=np.einsum('ni,nij->nj',v0,T[ia]);a1=np.einsum('ni,nij->nj',v1,T[ib])
    for direction in [*I,[1,1,0],[1,-1,0],[1,0,1],[0,1,1]]:
        e=np.asarray(direction,float);e/=np.linalg.norm(e)
        for k in (.75,2.25,4.):
            for ph in (0.,np.pi/2):
                u=(T@e)*np.cos(k*(W[:,0]@e)-ph)[:,None]
                v=(raw[:,1:3]@e)*np.cos(k*(raw[:,0]@e)-ph)[:,None]
                g0=np.mean((v0*u[ia]).sum(1)[:,None]*a0/lo[ia,None],axis=0)
                g1=np.mean((v1*u[ib]).sum(1)[:,None]*a1/hi[ib,None],axis=0)
                gw=np.einsum('pia,pi->a',Fwave,v);gh=np.einsum('pia,pi->a',Fperiod,v)
                for delta in (g0-g1,-gw,-gh,g0-g1-2*gw-.6*gh,g0-g1-5*gw-1.8*gh):
                    mag=np.linalg.norm(delta)
                    if mag<1.e-10:continue
                    for amplitude in (.012,.04,.095):
                        a=amplitude*delta/mag
                        low,high=ridge.endspectrum(T+u[:,:,None]*a)
                        peak,gain=ridge.score(low,high,ridge.envelope(I,e,k,a,r))
                        for j,(wa,ha) in enumerate(weights):
                            cost=float(peak+wa*(gw@a)+ha*(gh@a))
                            if cost<best[j][0]-1.e-10:
                                best[j]=(cost,np.r_[e,k,ph,a,gain])
    return best,dict(wave=info,period=H,base_peak=float(baseline))


def real(x):
    x=F(x);return arb(x.numerator)/x.denominator


def endpoint(K,den,ep,guards,row,r):
    old=parent.clock.old;old.cert.DEN=den
    e=np.array([F(int(v),UNIT) for v in row[:3]],dtype=object);a=np.array([F(int(v),UNIT) for v in row[5:8]],dtype=object)
    ph=F(int(row[4]),UNIT);k=F(int(row[3]),UNIT);s=F(int(row[8]),UNIT)
    if any(a):
        U=np.outer(e,a);L=np.eye(3,dtype=np.int64)*parent.DEN
        m=min(ridge.positive_bound(L,w*U,True) for w in (-1,1))
        M=max(ridge.positive_bound(L,w*U,False) for w in (-1,1))
        b=k*sum(e**2)*ridge.ceil_positive_root(sum(a**2))
        s=max(s,(M+r*b)/(m*m))
    else:m=M=F(1);s=max(s,F(1))
    row[8]=-((-s.numerator*UNIT)//s.denominator);s=F(int(row[8]),UNIT)
    if s*m<1:raise ArithmeticError('terminal chords could shrink')
    cap=F(*ep['D_rational']);signed=[];rounding=[];scale=1<<40
    for guard in guards:
        q=guard['q'];X=[old.cert.exact_point(K[0],p) for p in q]
        actual=[old.cert.exact_point(K[-1],p) for p in q]
        Y=[];err=F(0)
        for x in actual:
            f=(real(k*sum(v*ei for v,ei in zip(x,e))-ph)).sin()/real(k)
            y=[real(s)*(real(v)+real(ai)*f) for v,ai in zip(x,a)]
            proxy=[F(round(float((yi*scale).mid())),scale) for yi in y];Y.append(proxy)
            diff=sum((abs(yi-real(pi)) for yi,pi in zip(y,proxy)),arb(0))
            err=max(err,F(float(np.nextafter(float(diff.upper()),np.inf))))
        d=(old.macros.rigorous(X,Y,np.asarray(guard['weights'],np.int64),guard['sign'])-err)/cap
        signed.append([int(guard['sign']),d.numerator,d.denominator]);rounding.append([err.numerator,err.denominator])
    return dict(valid=all(10*n>3*d for _,n,d in signed),signed=signed,image=ep['image'],rounding=rounding,
                terminal_scale=[s.numerator,s.denominator],chord_lower=[(s*m).numerator,(s*m).denominator])


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=175
    d=json.loads((p/base.OUT).read_text())
    if not d.get('continuous') or d['source']!=base.RUN or d['chart']!=0 or not d['endpoint']['valid']:
        raise ValueError('different repaired harmonic world')
    K,tk,den,ep,_,cap,_,c,cn,guards=base.read(p)
    with np.load(p/base.PAR,allow_pickle=False) as q:
        if int(q['source'])!=base.RUN or int(q['chart'])!=0 or q['pieces'].tolist()!=d['law']:raise ValueError('wrong physical scale data')
    gain={j:[] for j in range(len(tk)-1)}
    for j,i,b,u,v,a,g in d['law']:gain[j].append([i/b,u/v,a,g])
    if gain[0][0][2]!=base.repair.UNIT or gain[len(tk)-2][-1][3]!=base.repair.UNIT:raise ValueError('different endpoint normalizations')
    r=cap/10;modes=np.asarray(json.loads((p/base.REPORT).read_text())['selected_modes'])
    def world(q,t):
        j,h=parent.at(t,tk);s=base.repair.gain_on(gain[j],h)
        return s*parent.clock.physical(K,tk,den,q,t,c,cn)[:,:3]
    def white(q):
        T=world(q,0.)[:,1:3]
        return np.linalg.inv(np.linalg.cholesky(float(REFERENCE)*(T@T.swapaxes(1,2))))
    def section(q,sh,t):return wave.Section(world(q,t)[:,1:3].reshape(*sh,2,3),q,modes)
    site=parent.core.parent.points
    q=np.unique(np.vstack([site((31,37),.315),site((23,29),.617),*(np.asarray(g['q']) for g in guards)]),axis=0)
    shape=(25,29);qh=site(shape,.489);s0=section(qh,shape,0.)
    knots=np.unique(np.r_[tk[::13],np.linspace(0,1,33),(np.arange(19)+.393)/19,1.]);w=white(q)
    line=np.tile([1.,0.,0.,1.,0.,0.,0.,0.,1.],(len(knots),1)).astype(float)
    paths=[line.copy() for _ in range(6)];training=[]
    for j,t in enumerate(knots):
        if not j:continue
        Z=world(q,t);T=w@Z[:,1:3];raw=world(qh,t)
        cases,stats=responses(Z,T,raw,s0,qh,float(r));training.append([float(t),stats])
        _,s=ridge.score(*ridge.endspectrum(T),1.);paths[1][j,8]=s
        for i,(_,row) in enumerate(cases):paths[2+i][j]=row
    for j in (3,4,5):
        a=paths[j].copy();a[:,5:8]*=.5;a[:,8]=(a[:,8]+1)/2;paths.append(a)
    paths=np.rint(UNIT*np.array(paths)).astype(np.int64)
    for a in paths:
        if np.max(np.sum(a[:,:3].astype(object)**2,axis=1))*np.max(np.sum(a[:,5:8].astype(object)**2,axis=1))*4>=UNIT**4 or min(a[:,3])<=0:
            raise ValueError('complete physical coordinate change lost its uniform invertibility bound')
    ends=[endpoint(K,den,ep,guards,a[-1],r) for a in paths]
    np.savez_compressed(o/PAR,source=RUN,source_sha=HASH,knots=knots,parameters=paths,unit=UNIT,reference=[REFERENCE.numerator,REFERENCE.denominator])
    paths=paths.astype(float)/UNIT
    def change(z,T,t,path):
        j,h=parent.at(t,knots);v=(1-h)*path[j]+h*path[j+1]
        e,k,ph,a,s=v[:3],v[3],v[4],v[5:8],v[8]
        s=max(s,ridge.envelope(I,e,k,a,float(r))) if t!=1 else path[-1,8]
        return s*(T+((T@e)*np.cos(k*(z[:,0]@e)-ph)[:,None])[:,:,None]*a)
    qs=np.unique(np.vstack([q,site((61,71),.43),site((57,67),.761)]),axis=0);W=white(qs)
    ts=np.unique(np.r_[tk,(tk[1:]+tk[:-1])/2,knots,(np.arange(137)+.281)/137,(np.arange(113)+.633)/113])
    low=np.full(len(paths),np.inf);hi=np.full(len(paths),-np.inf);times=np.zeros((len(paths),2))
    D=dict(finished=False,source=RUN,source_sha=HASH,reference=[21,16],exact_initial_relative_error=[5,21],independent=[len(ts),len(qs)],endpoints=ends,training=training)
    def save():(o/OUT).write_text(json.dumps(D))
    for i,t in enumerate(ts):
        z=world(qs,t);T=W@z[:,1:3]
        for j,path in enumerate(paths):
            a,b=ridge.endspectrum(change(z,T,t,path));m=a.min();M=b.max()
            if m<low[j]:low[j]=m;times[j,0]=t
            if M>hi[j]:hi[j]=M;times[j,1]=t
        if (i+1)%160==0:D.update(completed_times=i+1,lower=low.tolist(),upper=hi.tolist());save()
    peak=np.maximum(1-low,hi-1)
    audit={};shape=(35,39);qh=site(shape,.489);init=section(qh,shape,0.)
    Whitening=np.linalg.inv(np.linalg.cholesky(init.h.H))
    for j,path in enumerate(paths):
        rows=[]
        for t in np.unique(np.r_[tk[::13],tk[-1],(np.arange(19)+.393)/19]):
            z=world(qh,t);T=change(z,z[:,1:3],t,path);h=wave.Section(T.reshape(*shape,2,3),qh,modes)
            wv=wave.price(h,init)[0]
            e=np.linalg.eigvalsh((Whitening@h.h.H)@Whitening.T)
            rows.append([float(t),float(wv['unsmoothed']),float(wv['phase_lower_on_computed_waves']),float(np.log(e[-1])),float(h.h.area),*h.h.H.ravel().tolist()])
        audit[j]=rows
        if j==0 and abs(max(a[1] for a in rows)-d['harmonic_wave_price_exactly_preserved_as_a_spatially_constant_scale'])>5.e-8:
            raise ArithmeticError('did not recover the original 40-wave price')
    wavepeak=[max(a[1] for a in rows) for rows in audit.values()]
    periodpeak=[max(a[3] for a in rows) for rows in audit.values()]
    good=[j for j in range(2,len(paths)) if ends[j]['valid'] and peak[j]<min(peak[0],peak[1])-1.e-7]
    joint=[j for j in good if wavepeak[j]<wavepeak[0]-1.e-8]
    D.update(finished=True,selected=min(good,key=lambda j:peak[j],default=None),
             selected_joint=min(joint,key=lambda j:peak[j],default=None),lower=low.tolist(),upper=hi.tolist(),
             worst_time=times.tolist(),wave_peaks=wavepeak,period_peaks=periodpeak,harmonic_sections=audit);save()
    for j in range(len(paths)):print('harmonic and period steered complete physical ridge',j,low[j],hi[j],wavepeak[j],periodpeak[j],ends[j]['valid'],flush=True)


if __name__=='__main__':main()
