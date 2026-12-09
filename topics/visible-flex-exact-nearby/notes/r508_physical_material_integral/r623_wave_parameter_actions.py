"""Signed original controls tested on the two literal R623 negative-band P7 heights."""
import argparse
import bisect
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

from material_terminal_moments import Bank,Border
from r596_refined_compact_control import shape_models
from r607_negative_wave_reference_residual import gauss
from r607_negative_wave_trials import NORTH,SOUTH
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import ENDPOINT,signature
from r623_original_wave_phase import wave_fields
from r607_negative_gauss_time import base_angles

U=1.0000001
TINY=1.e-100
NS=355
FC='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
A=np.array([2.084810476073277,-.21652544470742024,.01112847350650719,.004986358903710523])
INVERSE_MASS=np.r_[1.,np.sqrt(2.)*np.ones(NS-1)]
ORDER=np.arange(NS)
PROFILE=dict(north=6.230920331077978,height=1/64,length=7/32,width=1/32,start=1/16)
LO=PROFILE['north']-(PROFILE['start']+4*PROFILE['length']+PROFILE['width'])*PROFILE['height']-3e-12
HI=PROFILE['north']-PROFILE['start']*PROFILE['height']+3e-12
GLOBAL=np.array([[1.934144,0.,188.511489],[0.,0.,66.],[.216998,.025817,.275796]])*U
TAIL_BINS=np.array([0,8,47,97,256,355,709,1025,2049,3073,4097])


def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def only(d,n):
    paths=list(d.rglob(n))
    if len(paths)!=1:raise ValueError(('wrong input count',n,len(paths)))
    return paths[0]


def original(model):
    mother=list((model/'banks').rglob('rows.bin'))
    if len(mother)!=24 or {digest(p) for p in mother}!=set(BANK_SHA):raise ValueError('changed bank')
    B=Bank(mother,only(model,'ritz-clock.json'),only(model,'directional-head.json'))
    bounds=[]
    for j0,j1,magic in [(0,97,b'KWB00001'),(97,355,b'KWB09701')]:
        paths=[]
        for p in (model/'borders').rglob('*.bin'):
            if 'spline-border-0-47935367082' in p.parts:continue
            with p.open('rb') as f:key=f.read(8)
            if key==magic:paths.append(p)
        if len(paths)!=24:raise ValueError(('physical curvature tapes',j0,len(paths)))
        bounds.append(Border(paths,j0,j1))
    return B,bounds


def coefficients(B,k):
    b=B.data(k);v=b[:,:,:NS]
    w=np.arange(4);T=-3*w*A
    plus=ORDER[:,None]+w;sub=abs(w-ORDER[:,None]);sgn=np.sign(w-ORDER[:,None])
    def mix(c,vec,odd=False,diff=False):
        a=b[:,c,plus];d=b[:,c,sub]*(sgn if odd else 1.)
        return ((a-d if diff else a+d)@vec)/2
    p1=v[:,4]-mix(0,A);p0=-mix(1,T,True)
    a1=mix(1,A,True,True);a0=-mix(2,T,False,True)
    v1=v[:,6];v0=v[:,5]-mix(3,A)
    z=np.stack([p1,a1,v1,p0,a0,v0],axis=1)*INVERSE_MASS
    return v[:,4:7,:]*INVERSE_MASS,z


def edges(B,K,Ga):
    sub=np.linspace(LO,HI,1+int(np.ceil((HI-LO)*2**19)))
    E=np.unique(np.r_[SOUTH[1],NORTH[0],B.starts,B.clock[:,0],K[0].starts,K[1].starts,Ga['left'],Ga['right'],sub])
    return E[(E>=SOUTH[1])&(E<=NORTH[0])]


def prepare(model,gauss_tape,out):
    B,K=original(model)
    if digest(gauss_tape)!=FC:raise ValueError('incorrect actual geometry')
    with np.load(gauss_tape,allow_pickle=False) as g:E=edges(B,K,g)
    L=E[:-1];R=E[1:];sel=np.flatnonzero((L>=LO)&(R<=HI))
    if L[sel[0]]!=LO or R[sel[-1]]!=HI:raise ValueError('compact-control support')
    (v,ev),(p,ep)=shape_models(PROFILE,L[sel],R[sel])
    # The original fixed clock fits the earlier 2e-14 bound. Also admit the
    # wider actual R612 north enclosure by the real global first two derivatives.
    ev=U*(ev+3.e-12*7/2048)+TINY;ep=U*(ep+3.e-12)+TINY
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'control-clock.npz',edges=E,shell=sel,d=v,dt=p,ed=ev,edt=ep)
    print('ORIGINAL_THREE_CONTROL_CLOCK',len(L),len(sel),digest(out/'control-clock.npz'),flush=True)


def physical_differences(geo,indx,on_shell):
    # Each R608 global contour encloses these R497 to R607 increments.
    # On the narrower X=.0054 contour the *actual* Gauss tape also supplies
    # separate positive terms and a much smaller total numerator.
    width=.0054;X,M,C,_,_,_=base_angles(width)
    t=geo['terms'][2,indx]
    # Enlarging every slot by 1e-9 also covers the 1e-13 difference between
    # the printed shell-coordinate endpoints; |d''|<=1 and |A_3|<2.44.
    dx=min(.0103,t[0]/C*U+1e-9);dc=min(.000010,t[1]/X*U+1e-9)
    dm=min(.000018,t[2]/(2*M)*U+1e-9)
    w=1.726;w2=w*w;J=.612**(-1.5);dj=1.5*2e-6/.612**2.5
    Xb,Mb,Cb=8.206,1.475,12.251;pr,ar=1.529*w,.707*w
    wbmin=1.58 if on_shell else .898
    # The explicit five quintics and narrow three waves give these bounds
    # in physical theta=.005 (h_min>.000384395); the small pulse is included.
    vp,ap,hp=3.5e-7,3e-7,2e-7
    vb=(7.278+1.529**2+.707**2)/2
    rawF=1.885e-9*math.exp(194*3*width)+float(t.sum())*U+2e-8
    N=min(.79,w2*J*rawF)
    dD=J*dc+Cb*dj;dS=J*dm+Mb*dj;dG=J*dx+Xb*dj+N/(wbmin**2*.242)
    dV=2*(14.64*dj+3.1e-7*J)+3*N/.612
    d4=1.e-6/.612**1.5
    d5=2*(dj*(w2*(Xb+Cb)+2*14.64*vb)+J*(1e-10*(Xb+Cb)+w2*(dx+dc)+2*3.1e-7*vb+2*14.641*hp))
    d6=dj*(pr*Cb+ar*Mb)+J*(vp*(Cb+dc)+pr*dc+ap*(Mb+dm)+ar*dm)
    n0=N*(1+6*(vb+hp)/.612+2*(1+1/.242))
    n1=N*(pr+vp)/(wbmin**2*.242)
    return U*np.array([dD,dS,dG,dV,d4,d5,d6,n0,n1])+TINY


def local_coord(a,b,l,r,x):
    return ((float(l-a)-float(b-r))+float(r-l)*(2*x-1))/float(b-a)


def power(s,n):return np.stack([s**i for i in range(n)],axis=1)


def packet(model,tape,checkpoint,prep,geometry,out):
    B,borders=original(model)
    if digest(geometry)!=FC:raise ValueError('different geometry')
    with np.load(geometry,allow_pickle=False) as z:geo={k:z[k] for k in ('left','right','terms')}
    q=np.load(prep/'control-clock.npz',allow_pickle=False)
    edge=q['edges'];E=list(map(Fraction,edge));L=edge[:-1];R=edge[1:]
    shell=np.zeros(len(L),dtype=bool);shell[q['shell']]=True
    ki=np.searchsorted(B.starts,L,'right')-1;ci=np.searchsorted(B.clock[:,0],L,'right')-1
    bi=[np.searchsorted(b.starts,L,'right')-1 for b in borders]
    gi=np.searchsorted(geo['left'],L,'right')-1
    positions=np.full(len(L),-1);positions[q['shell']]=np.arange(sum(shell));weights=q['d'],q['dt'],q['ed'],q['edt']
    x,w=gauss(8);nf=3*np.arange(4097); ww=w[:,None]
    # All real even and odd functions use the orthonormal physical basis.
    gamma={s:1/np.cosh(2*s*np.arange(4097)) for s in (.0054,.015)}
    magnitudes=np.zeros((3,3));errors=np.zeros((3,3,4));signed=np.zeros((3,len(TAIL_BINS)-1))
    direct=json.loads((checkpoint/'checkpoint.json').read_text());direction=direct['identity']['direction']
    sn=direction=='south-to-north';epath=checkpoint/'endpoints.npz'
    if direct['end']!=3930 or digest(epath)!=ENDPOINT[direction] or set(direct['identity']['bank'].values())!=set(BANK_SHA):
        raise ValueError('incomplete direction')
    bm=tape/'blocks.json';m=json.loads(bm.read_text())
    pin=[v for v in direct['ledger'] if (v['first'],v['end'])==(m['first'],m['end'])]
    if len(pin)!=1 or digest(bm)!=pin[0]['manifestSHA256'] or direct['identity']!=m['identity']:raise ValueError('wrong packet')
    first=last=None;steps=regions=0;lastkey=-1
    for block in m['blocks']:
        f=tape/block['name']
        if digest(f)!=block['sha256']:raise ValueError('altered P7 polynomial')
        with np.load(f,allow_pickle=False) as v:
            for tt,dl,h in zip(v['interval'],v['local'],v['bernstein']):
                a,b=map(Fraction,tt);lo,hi=(a+(b-a)*Fraction(z) for z in dl);n=h.shape[1]
                if h.shape!=(8,n,1,2) or n>4097 or n<355:raise ValueError('unexpected physical wave')
                (l,r,h0,h1)=(lo,hi,h[0],h[-1]) if sn else (hi,lo,h[-1],h[0])
                ss=signature(l,h0)
                if last is not None and last!=ss:raise ValueError('noncontinuous wave')
                if first is None:first=ss
                last=signature(r,h1);steps+=1
                sup=np.max(abs(h[:,:,0,0]),axis=0)*U+TINY
                sp=7*np.max(abs(np.diff(h[:,:,0,0],axis=0)),axis=0)/float(hi-lo)*U+TINY
                allmax=np.stack((sp,nf[:n]*sup,sup));up=2e-10
                amp=np.linalg.norm(allmax,axis=1)*U+TINY
                e=bisect.bisect_right(E,lo)-1;l=lo
                while l<hi:
                    r=min(hi,E[e+1]);dx=float(r-l);L0,R0=E[e],E[e+1]
                    if not L0<=l<r<=R0:raise ValueError('uncovered signed time cell')
                    k=ki[e];clock=B.clock[ci[e]];c=B.rows[k][0]
                    if R[e]>min(c[1],clock[1],*(z.rows[int(ix[e])][1] for z,ix in zip(borders,bi)),
                                geo['right'][gi[e]]):raise ValueError('split crosses an original model')
                    if k!=lastkey:b456,sh=coefficients(B,k);lastkey=k
                    z=local_coord(Fraction(c[0]),Fraction(c[1]),l,r,x);time=power(z,4)
                    ph=local_coord(Fraction(clock[0]),Fraction(clock[1]),l,r,x)
                    gains=power(ph,3)@np.stack((clock[3:6],clock[7:10])).T
                    ht,hh=wave_fields(h,(l-lo)/(hi-lo),(r-lo)/(hi-lo),hi-lo,x)
                    xx=np.stack((ht,hh*nf[:n],hh));sq=np.einsum('q,sqj->sj',w,xx*xx,optimize=True)
                    def enorm(weights,mini,maxi):
                        norm=np.sqrt(sq[:,mini:maxi]@weights[mini:maxi])
                        ferr=np.sqrt((allmax[:,mini:maxi]**2)@weights[mini:maxi])*up
                        return (norm+ferr)*U+TINY
                    one=np.ones(n)
                    low=enorm(one,0,NS); all15=enorm(gamma[.015],0,n)
                    low54=enorm(gamma[.0054],0,NS);high15=enorm(gamma[.015],NS,n)
                    active=shell[e];allcols=GLOBAL.copy()
                    if not active:allcols[2]=0.
                    magnitudes+=dx*allcols*all15
                    errors[:,:,2]+=dx*allcols*high15
                    bank=np.einsum('qt,tbj->bqj',time,b456)
                    dt,d=gains.T
                    p=dt[:,None]*bank[0]/16;val=(d[:,None]*bank[1]+dt[:,None]*bank[2])/16
                    et=p*ht[:,:NS]+val*hh[:,:NS]
                    pr=np.sum(abs(b456),axis=0)
                    e4,e5,e6=c[6:9]
                    dt0,gg0=24.2,1.236
                    em=np.array([dt0*e4+clock[6]*(np.linalg.norm(pr[0])+e4),0.,
                         gg0*e5+dt0*e6+clock[10]*(np.linalg.norm(pr[1])+e5)+clock[6]*(np.linalg.norm(pr[2])+e6)])/16
                    errors[0,:,0]+=dx*em*low
                    dd,ds,dg,dv,d4,d5,d6,n0,n1=physical_differences(geo,gi[e],active)
                    errors[0,:,1]+=dx*low54*np.array([dt0*d4,0.,gg0*(d5+n0)+dt0*(d6+n1)])/16
                    cur=[];ke=0.
                    for b0,ix in zip(borders,bi):
                        ii=int(ix[e]);ba,bb,fee,*_=b0.rows[ii];zb=local_coord(Fraction(ba),Fraction(bb),l,r,x)
                        cb=power(zb,4)@b0.data(ii);cur.append(cb)
                        ke+=fee*math.sqrt(np.sum(sq[2,b0.first:b0.last]))*U+fee*up*amp[2]
                    kval=np.concatenate(cur,axis=1)*INVERSE_MASS
                    kv=kval*hh[:,:NS]
                    errors[1,2,0]+=dx*ke
                    shellv=np.zeros_like(et)
                    absolute=np.array([np.sum(ww*(abs(p)*abs(ht[:,:NS])+abs(val)*abs(hh[:,:NS]))),
                                       np.sum(ww*abs(kv)),0.])
                    if active:
                        key=positions[e];su=local_coord(L0,R0,l,r,x)
                        d0=power(su,6)@weights[0][:,key];d1=power(su,5)@weights[1][:,key]
                        smax,tmax=[np.sum(abs(z[:,key]))+er[key] for z,er in [(weights[0],weights[2]),(weights[1],weights[3])]]
                        s1=2.44;t1=.86
                        mat=np.einsum('qt,tbj->bqj',time,sh)
                        rr=d1[None,:,None]*mat[:3]+d0[None,:,None]*mat[3:]
                        h3=xx[:,:,:NS]
                        shellv=np.sum(rr*h3,axis=0)
                        absolute[2]=np.sum(ww[None]*abs(rr*h3))
                        nm=np.linalg.norm(np.sum(abs(sh),axis=0),axis=1)
                        er=weights[3][key]*nm[:3]+weights[2][key]*nm[3:]
                        er+=tmax*np.array([e4+s1*c[2],s1*c[3],e6])
                        er+=smax*np.array([t1*c[3],t1*c[4],e5+s1*c[5]])
                        errors[2,:,0]+=dx*low*er
                        errors[2,:,1]+=dx*low54*np.array([(d4+s1*dd)*tmax+t1*ds*smax,
                            s1*ds*tmax+t1*dg*smax,(d6+n1)*tmax+(d5+n0+s1*dv)*smax])
                    for i,terms in enumerate((et,kv,shellv)):
                        for j,(l0,r0) in enumerate(zip(TAIL_BINS[:-1],TAIL_BINS[1:])):
                            signed[i,j]+=dx*np.sum(ww*terms[:,l0:r0])
                    # Bound all floating evaluation and accumulated cancellation by
                    # maxima of the uncombined model polynomials and field slots.
                    scale=np.linalg.norm(pr,axis=1)
                    num=dt0*scale[0]*amp[0]+(gg0*scale[1]+dt0*scale[2])*amp[2]
                    kn=sum(np.linalg.norm(np.sum(abs(b0.data(int(ix[e]))),axis=0)*INVERSE_MASS[b0.first:b0.last])
                           for b0,ix in zip(borders,bi))
                    snorm=(tmax*nm[:3]+smax*nm[3:])@amp if active else 0.
                    errors[:,2,3]+=dx*4e-10*(np.array([num/16,kn*amp[2],snorm])+absolute)
                    l=r;e+=1;regions+=1
    if first is None:raise ValueError('empty packet')
    with np.load(epath,allow_pickle=False) as z:
        a,b=map(Fraction,(SOUTH[1],NORTH[0]))
        if not sn:a,b=b,a
        for istrue,q,t,trace in [(m['first']==0,'initial',a,first),(m['end']==3930,'terminal',b,last)]:
            if not istrue:continue
            if signature(t,z[q])!=trace:raise ValueError('incorrect literal end')
            h=z[q][:,0,0];jj=3*np.arange(len(h));pad=1.31e-11
            e=np.array([0.,np.linalg.norm(jj*h*np.sqrt(gamma[.015][:len(h)])),np.linalg.norm(h*np.sqrt(gamma[.015][:len(h)]))])
            rates=GLOBAL.copy();rates[2]=0.
            magnitudes+=pad*rates*e*U;errors[:,:,2]+=pad*rates*e*U
    out.mkdir(exist_ok=True,parents=True);path=out/('params-%04d.npz'%m['first'])
    np.savez_compressed(path,bands=TAIL_BINS,signed=signed,errors=U*errors+TINY,independent=U*magnitudes+TINY)
    rec=dict(direction=direction,first=m['first'],end=m['end'],firstTrace=first,lastTrace=last,steps=steps,
             regions=regions,profileSHA=digest(prep/'control-clock.npz'),output=digest(path),pin=pin[0])
    path.with_suffix('.json').write_text(json.dumps(rec,sort_keys=True)+'\n')


def join(base,out):
    out.mkdir(exist_ok=True,parents=True);report={}
    for direction in ('south-to-north','north-to-south'):
        f=[]
        for p in base.rglob('params-*.json'):
            rec=json.loads(p.read_text())
            if rec['direction']==direction:f.append((rec,p.with_suffix('.npz')))
        f.sort(key=lambda z:z[0]['first'])
        y=np.zeros((3,len(TAIL_BINS)-1));e=np.zeros((3,3,4));a=np.zeros((3,3));first=0;last=None
        for r,p in f:
            if r['first']!=first or (last is not None and last!=r['firstTrace']) or digest(p)!=r['output']:
                raise ValueError('unmatched complete physical parameter packets')
            with np.load(p,allow_pickle=False) as z:y+=z['signed'];e+=z['errors'];a+=z['independent']
            first=r['end'];last=r['lastTrace']
        if first!=3930:raise ValueError('missing half')
        u=y.sum(axis=1);rad=e.sum(axis=(1,2))*U+1e-11*np.sum(abs(y),axis=1)+TINY
        zero=a.sum(axis=1)*U+TINY
        lo=np.maximum(u-rad,-zero);hi=np.minimum(u+rad,zero)
        if np.any(lo>hi) or not np.isfinite(np.r_[lo,hi]).all():raise ValueError('inconsistent comparisons')
        report[direction]=dict(order=['16eta','frozenKappa','compactXi'],center=u.tolist(),radius=rad.tolist(),
             independent=zero.tolist(),lower=np.nextafter(lo,-np.inf).tolist(),upper=np.nextafter(hi,np.inf).tolist(),
             byComponent=e.tolist(),signedByBand=y.tolist())
    (out/'material-parameter-actions.json').write_text(json.dumps(report,sort_keys=True)+'\n')
    print('TRUE_NEGATIVE_PHYSICAL_PARAMETER_ACTIONS',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();sp=p.add_subparsers(dest='action',required=True)
    for name,fields in [('prepare',('model','gauss_tape','out')),('packet',('model','tape','checkpoint','prep','geometry','out')),
                        ('join',('base','out'))]:
        a=sp.add_parser(name)
        for f in fields:a.add_argument(f,type=Path)
    z=vars(p.parse_args());op=z.pop('action');{'prepare':prepare,'packet':packet,'join':join}[op](**z)
