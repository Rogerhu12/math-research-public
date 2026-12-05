"""Read archived native Cauchy states, reconstruct a single periodic position, and resolve angular error."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly

import r939_develop_two_genuinely_widened_negative_shoulders_and_join_them_to_the_same_polar_caps_by_one_complete_spatial_field as old

PER=2*np.pi


def norm(v):return np.linalg.norm(v,axis=-1)


def angular(v,order):
    k=np.fft.rfftfreq(len(v),1/len(v))
    if order<0:
        key=np.zeros(len(k),complex);key[1:]=(1j*k[1:])**order
    else:key=(1j*k)**order
    if order%2:key[-1]=0.
    return np.fft.irfft(np.fft.rfft(v,axis=0)*key[:,None],n=len(v),axis=0)


def angular_position(src,base,order=1):
    return angular(src,-order)+base.mean(axis=0)


def measures(value,theta,u):
    d=norm(value) if value.ndim==2 else np.abs(value)
    ix=int(d.argmax());k=np.arange(len(d)//2+1)
    f=np.fft.rfft(value,axis=0)/len(value)
    power=np.abs(f)**2
    if f.ndim==2:power=power.sum(axis=1)
    freq=[float(np.sqrt(power[(k>a)&(k<=b)].sum())) for a,b in
          ((0,16),(16,64),(64,256),(256,1024),(1024,len(d)//2))]
    return dict(peak=float(d[ix]),rms=float(np.sqrt((d*d).mean())),theta=float(theta[ix]),u=float(u[ix]),
                distance_to_period_seam=float(min(theta[ix],PER-theta[ix])),spectral_rms_bands=freq)


def fields(theta,u,rho,rhot,st):
    p,v,pp,q=st['metric'];X,T,e,N=st['frame'];state=st['state'];ell,m,n=st['shape_lmn']
    s=float(st['s']);c,Y=state;D=1-(rho*v)**2;cb=rho/np.sqrt(D);C=cb+c
    deriv=lambda a:angular(a[:,None],1)[:,0]/rho
    cu,yu=deriv(c),deriv(Y)
    cbu=rhot/rho/D**1.5
    dc=(Y*(cu+cbu)-C*yu)/p**2+v*pp*c*(C*C+C*cb+cb*cb)-v*C*Y**2/p**3
    dy=-p*pp*C*(cu+cbu)+Y*yu/p**2+(v*pp*C*C-v*Y**2/p**3)*Y
    npts=len(theta);k=np.arange(npts//2+1)
    filt=lambda a:np.fft.irfft(np.fft.rfft(a)*(k<=npts//3),n=npts)
    cs=filt(dc)+rho**3*v*pp/D**1.5
    ms=filt(dy)/(p*p*C)-m*(2*v/p+cs/C)
    r=rho[:,None];rt=rhot[:,None];ns=n[:,None];mm=m[:,None]
    tang=np.stack((p*e,v*e+p*mm*N,pp*e+2*v*mm*N+p*ms[:,None]*N-p*mm*ns*T-p*mm**2*e))
    means=np.stack((X,T,ns*N))
    prim=np.stack([angular_position(r*b,a) for b,a in zip(tang,means)])
    ct=p*ell
    e_theta=r*(-v*T+ct[:,None]*N)
    es=mm*N;Ts=ns*N;Ns=-ns*T-mm*e
    cslope=-cs/C**2
    es_theta=r*(-pp*T-v*Ts+cslope[:,None]*N+ct[:,None]*Ns)
    # One more integral for the angular frame values; its radial velocity is differentiated analytically.
    ef=angular_position(e_theta,e)
    efs=angular_position(es_theta,es)
    twice=np.stack((angular_position(p*r*ef,X),angular_position(r*(v*ef+p*efs),T)))
    physical=st['physical_six'];model=np.stack((X,T,p*e,ns*N,v*e+p*mm*N,p*(-v*T+ct[:,None]*N)))
    def real(a):
        d=angular(a[0],1)/r
        return np.stack((a[0],a[1],d,a[2],angular(a[1],1)/r,
                         angular(a[0],2)/r**2-rt*d/r**2))
    one=real(prim)
    # For Xtheta=p(r e_f-mean(r e_f)), differentiating 1/r adds PLUS rtheta*mean/r^3.
    twice_uu=p*(angular(ef,1)/r+rt*(r*ef).mean(axis=0)/r**3)
    q2=angular(twice[0],2)/r**2-rt*angular(twice[0],1)/r**3
    closure=dict(Xtheta=(p*r*e).mean(axis=0),Ttheta=(r*tang[1]).mean(axis=0),
                 Xsstheta=(r*tang[2]).mean(axis=0),etheta=e_theta.mean(axis=0),estheta=es_theta.mean(axis=0),
                 fixed_primitive_formula_max=float(norm(q2-twice_uu).max()),
                 label_seam=float(u[-1]-u[0]-PER+.5*(rho[-1]+rho[0])*PER/len(u)))
    delta=lambda a,b:measures(a-b,theta,u)
    report=dict(s=s,original=[delta(a,b) for a,b in zip(physical,model)],
                frame_primitive=[delta(a,b) for a,b in zip(one,model)],
                double_Xuu_vs_model=delta(q2,model[5]),frame_gradient=delta(angular(e,1),e_theta),
                radial_state_magnitude=[float(np.max(abs(v))) for v in state],
                closure=closure)
    return prim,one,twice,q2,model,report


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    book=json.loads((src/'source-summary.json').read_text());start=time.perf_counter_ns()
    def emit(k,v):print('WIDENED_FRAME_RESOLUTION',k,json.dumps(old.inlet.plain(v),allow_nan=False),flush=True)
    def file(name,**vals):p=out/name;np.savez_compressed(p,**vals);return old.inlet.file_info(p)
    report={'phases':[]}
    for ph in book['phase']:
        beta=ph['beta']
        if beta<=0:continue
        row=dict(beta=beta,levels=[]);report['phases'].append(row);coarse=None
        for level in ph['levels']:
            with np.load(src/level['restart']['name']) as a:
                th,u,r,rt=[a[k] for k in ('theta','u','rho','rhot')]
            stations=[];cross=[];record=[]
            for i,rec in enumerate(level['stations']):
                with np.load(src/rec['name']) as st:
                    M,W,D,ww,model,rep=fields(th,u,r,rt,st)
                    raw=st['physical_six']
                    now=(raw,model,W,st['state'].T.copy(),st['frame'].copy(),ww)
                    if coarse is None:record.append(tuple(a.copy() for a in now))
                    else:
                        same=lambda a,b:measures(a[::2]-b,th[::2],u[::2])
                        prv=coarse[i]
                        cmp=dict(s=rep['s'],raw=[same(a,b) for a,b in zip(raw,prv[0])],
                            frame_model=[same(a,b) for a,b in zip(model,prv[1])],
                            reconstructed=[same(a,b) for a,b in zip(W,prv[2])],
                            state=[same(a,b) for a,b in zip(now[3].T,prv[3].T)],
                            frame=[same(a,b) for a,b in zip(now[4],prv[4])],double_uu=same(ww,prv[5]))
                        cross.append(cmp)
                rep['reconstructed']=file(f'periodic-shoulder-{beta:.3f}-{len(th)}-{i:02d}.npz',s=rep['s'],
                    radial_primary=M,physical_six=W,double_integrated_X_T=D,double_integrated_Xuu=ww,registered_raw=rec['sha256'])
                stations.append(rep)
            if coarse is None:coarse=record;old_u=u.copy()
            else:row['same_theta_material_difference']=float(abs(old_u-u[::2]).max())
            levelrow=dict(native=len(th),all_stations=stations,cross=cross);row['levels'].append(levelrow)
            emit('level',dict(beta=beta,n=len(th),inlet=stations[0],edge=stations[-1],
                terminal_cross=cross[-1] if cross else None,material_error=row.get('same_theta_material_difference')))
            (out/'summary.json').write_text(json.dumps(old.inlet.plain(report),allow_nan=False)+'\n')
    report['inner_ns']=time.perf_counter_ns()-start
    (out/'summary.json').write_text(json.dumps(old.inlet.plain(report),allow_nan=False)+'\n')
    emit('complete',dict(inner_ns=report['inner_ns'],levels=[dict(beta=ph['beta'],native=l['native'],
        last=l['all_stations'][-1]['reconstructed']) for ph in report['phases'] for l in ph['levels']]))


if __name__=='__main__':main()
