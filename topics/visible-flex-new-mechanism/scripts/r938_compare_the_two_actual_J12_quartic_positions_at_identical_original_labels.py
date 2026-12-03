"""Read both completed J12 positions on exactly the same material labels.

Each native mass ring supplies X, X_t|x, X_tt|x. The real trigonometric
interpolants of these three physical traces, joined by radial quintics,
specify ONE comparison position on all t and angles. At the native rings
none of these three traces is fitted. New off-ring samples refer to this
explicit interpolant. All six derivatives are obtained from it and the
original finite C(t,x) label map. No PDE or old SE(3) solve is repeated.
"""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np


def meta(p):
    return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())


def quintic(q,m,dt,z):
    v,d,b=q[0],dt*q[1],.5*dt*dt*q[2]
    w=m[0]-v-d-b;e=dt*m[1]-d-2*b;c=dt*dt*m[2]-2*b
    co=np.stack((v,d,b,10*w-4*e+.5*c,-15*w+7*e-c,6*w-3*e+.5*c))
    weights=np.stack(([z**i for i in range(6)],[0,*[i*z**(i-1)/dt for i in range(1,6)]],
                      [0,0,*[i*(i-1)*z**(i-2)/dt**2 for i in range(2,6)]]))
    return np.tensordot(weights,co,axes=(1,0))


def time_values(t,knots,table):
    j=np.searchsorted(knots,t)
    if j<len(knots) and knots[j]==t:return table[j]
    if j==0 or j==len(knots):raise ValueError('Outside actual physical target')
    dt=knots[j]-knots[j-1]
    return quintic(table[j-1],table[j],dt,(t-knots[j-1])/dt)


def phi(c,w,x):
    return np.exp(1j*np.outer(x,w))@c


def prep_maps(C,w):
    q,qt,qtt=C;J=q[0].real;Jt=qt[0].real;Jtt=qtt[0].real
    A=q/J;At=qt/J-q*Jt/J**2
    Att=qtt/J-2*qt*Jt/J**2-q*Jtt/J**2+2*q*Jt**2/J**3
    def primitive(c):
        ans=np.zeros_like(c);ans[1:]=c[1:]/(1j*w[1:]);return ans
    return A,primitive(A),primitive(At),primitive(Att),At,1j*w*A


def label_values(maps,w,x):
    # The mean or the primitive mean is used once. All positive modes have
    # their conjugate partners, with no Nyquist mode in the saved C series.
    vals=2*phi(np.stack(maps,axis=-1),w,x).real-np.real([c[0] for c in maps])
    ux,disp,ut,utt,utx,uxx=vals.T
    return x+disp,ux,ut,utt,utx,uxx


def inverse(maps,w,n,target):
    xx=np.arange(n+1)*np.pi/n
    # Uniform FFT gives the same finite primitive on the half-period grid.
    marked=xx[:-1]+np.fft.irfft(maps[1],n=n,norm='forward')
    marked=np.r_[marked,np.pi]
    if np.any(np.diff(marked)<=0):raise ValueError('Nonmonotone marked circle')
    x=np.interp(target,marked,xx);lo=xx[np.clip(np.searchsorted(marked,target)-1,0,n-1)]
    hi=lo+np.pi/n
    for _ in range(12):
        u,ux,*_=label_values(maps,w,x)
        if np.min(ux)<=0:raise ArithmeticError('Nonpositive label derivative')
        err=u-target;live=abs(err)>3e-15
        if not live.any():break
        lo=np.where(live&(err<0),x,lo);hi=np.where(live&(err>0),x,hi)
        z=x-err/ux;x=np.where(live,np.where((z>lo)&(z<hi),z,(lo+hi)/2),x)
    data=label_values(maps,w,x)
    if abs(data[0]-target).max()>2e-13:raise ArithmeticError('Original label inversion did not close')
    return x,data


def orbit(x):
    return np.concatenate((x,x*np.array([-1.,-1.,1.])),axis=-2)


def raw_at_nodes(maps,n):
    def values(z):return np.fft.irfft(z,n=n,norm='forward')
    return tuple(values(z) for z in maps)


def spectral(co,x,orders):
    n=2*(co.shape[1]-1);w=np.arange(n//2+1)
    B=np.exp(1j*np.outer(x,w));B[:,0]=.5
    # The Nyquist interpolation is cosine, including its odd derivative.
    # Take the real part after multiplication by (ik)^d, then count it once.
    B[:,-1]*=.5
    parts=[]
    for slot,order in orders:
        parts.append(2*(B@(((1j*w)**order)[:,None]*co[slot])).real)
    return parts


def norms(v):return np.max(np.linalg.norm(v,axis=-1),axis=-1)
def exact_waist():
    a={i:12-abs(i) for i in range(-11,12)}
    return {j:(Q(9,25) if j==0 else Q(0))+Q(16*(-1 if j%2 else 1),25*1156)*
             sum(c*a.get(j-i,0) for i,c in a.items()) for j in range(-22,23)}


def exact_initial(target):
    c=exact_waist();x=target.copy();lo=np.zeros_like(x);hi=np.full_like(x,np.pi)
    def vals(x):
        u=x.copy();C=np.ones_like(x)
        for j in range(1,23):
            u+=float(c[j]/j)*np.sin(2*j*x);C+=2*float(c[j])*np.cos(2*j*x)
        return u,C
    for _ in range(55):
        u,C=vals(x);delta=u-target;live=abs(delta)>2e-15
        if not live.any():break
        lo=np.where(live&(delta<0),x,lo);hi=np.where(live&(delta>0),x,hi)
        z=x-delta/C;x=np.where(live,np.where((z>lo)&(z<hi),z,.5*(lo+hi)),x)
    u,C=vals(x)
    if abs(u-target).max()>1e-13:raise ArithmeticError('True J12 waist inversion failed')
    pos=sum(float(c[j]/(1+2*j))*np.exp(1j*(1+2*j)*x) for j in c)
    X=np.column_stack((pos.real,pos.imag,np.full_like(x,.01)));T=np.zeros_like(X);T[:,2]=1.
    e=np.column_stack((-np.sin(x),np.cos(x),0*x));n=np.cross(T,e)
    return np.stack((X,T,e,0*X,0*X,n/C[:,None]))


class Frozen:
    def __init__(self,folder,row):
        def get(k):
            m=row[k];p=folder/m['name']
            if meta(p)!=m:raise ValueError('Wrong frozen field or position')
            with np.load(p,allow_pickle=False) as f:return {z:f[z] for z in f.files}
        field=get('mass_definition');phys=get('registered_position_definition_reading')
        self.F=field['field_time_jet'][:,:,0];self.w=field['mode'];self.ft=field['t'];self.t=phys['t']
        self.six=phys['world_sixjets'];self.u=phys['marked_u'];self.n=self.six.shape[2]
        if self.six.shape!=(75,6,self.n,3) or not np.array_equal(field['metric_controls'],[1,0,0,0,1/64]):
            raise ValueError('Wrong complete J12 quartic positions')
        self.coeff=[];self.old_reconstruction_worst=np.zeros(2)
        for i,t in enumerate(self.t):
            C=time_values(t,self.ft,self.F);maps=prep_maps(C,self.w);vx,disp,vt,vtt,vtx,vxx=raw_at_nodes(maps,self.n)
            X,T,P,TT,TP,PP=self.six[i]
            Xt=T+vt[:,None]*P;Xtt=TT+2*vt[:,None]*TP+vt[:,None]**2*PP+vtt[:,None]*P
            self.coeff.append(np.fft.rfft(orbit(np.stack((X,Xt,Xtt))),axis=1,norm='forward'))
            self.old_reconstruction_worst=np.maximum(self.old_reconstruction_worst,
                [abs(self.u[i]-(np.arange(self.n)*np.pi/self.n+disp)).max(),
                 abs(vx*np.linalg.norm(P,axis=-1)).max()])
        self.coeff=np.array(self.coeff)

    def at(self,t,target):
        C=time_values(t,self.ft,self.F);maps=prep_maps(C,self.w)
        xx,(original,ux,ut,utt,utx,uxx)=inverse(maps,self.w,self.n,target)
        co=time_values(t,self.t,self.coeff)
        X,Tx,Ax,Xx,Xxx,Xtx=spectral(co,xx,[(0,0),(1,0),(2,0),(0,1),(0,2),(1,1)])
        P=Xx/ux[:,None];T=Tx-P*ut[:,None]
        PP=(Xxx-P*uxx[:,None])/ux[:,None]**2
        TP=(Xtx-PP*(ut*ux)[:,None]-P*utx[:,None])/ux[:,None]
        TT=Ax-2*TP*ut[:,None]-PP*ut[:,None]**2-P*utt[:,None]
        return np.stack((X,T,P,TT,TP,PP)),xx,float(abs(original-target).max())

    def local(self,i,x,k):
        # Independent even-width Lagrange interpolation of each already
        # material-differentiated stored six-jet, on uniform mass angles.
        n=self.n;a=orbit(self.six[i]);s=x*n/np.pi;start=np.floor(s).astype(int)-k//2+1
        d=s-start;out=np.zeros((6,len(x),3))
        for j in range(k):
            weight=np.ones(len(x))
            for l in range(k):
                if l!=j:weight*=((d-l)/(j-l))
            out+=a[:,(start+j)%(2*n)]*weight[None,:,None]
        return out


def metrics(s,t):
    X,T,U,TT,TU,UU=s;p=1+t**4/64;E=U/p
    g00=np.sum(T*T,axis=1);g01=np.sum(E*T,axis=1);g11=np.sum(E*E,axis=1)
    de=(g00+g11-2)/2;di=np.hypot((g00-g11)/2,g01)
    gram=float(np.max(abs(de)+di));normal=np.cross(T,U);ar=np.linalg.norm(normal,axis=1);normal/=ar[:,None]
    dot=lambda a:np.sum(a*normal,axis=1)
    h1=dot(TT);h2=dot(TU);h3=dot(UU)
    tr=(p*p*g11*h1-2*p*g01*h2+g00*h3)/(ar**2)
    K=(h1*h3-h2*h2)/(ar**2)
    cur=float(np.max(.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*K)))))
    return dict(Gram=gram,minimum_normalized_area=float((ar/p).min()),actual_maximum_curvature=cur,
                two_reflected_shoulders_diameter_sample_lower=float(2*np.linalg.norm(X,axis=1).max()))


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parents','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',PDE_calls=0,old_frame_integrations=0,
        native_all_spatial_sixjets_from_one_map=True,interior_times_use_new_radial_quintic_interpolants=True,
        uniform_continuum_sixjet_error_proved=False,rows=[])
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        p=cfg['parents'][0];root=args.parents/'0';summary=root/'summary.json'
        if meta(summary)!=dict(name='summary.json',bytes=p['summary_bytes'],sha256=p['summary_sha256']):raise ValueError('Wrong quartic receipt')
        prior=json.loads(summary.read_bytes());models=[Frozen(root,r) for r in prior['readings']]
        if len(models)!=2 or not np.array_equal(models[0].t,models[1].t):raise ValueError('Different physical times')
        target=np.arange(cfg['labels'])*np.pi/cfg['labels'];oracle=exact_initial(target)
        if cfg['labels']!=256:raise ValueError('Different originally compared material labels')
        doc['registered_mass_grid_roundtrip']=[z.old_reconstruction_worst[0] for z in models]
        doc['old_original_held_rows']=prior['same_material_sixjet_refinement']
        native=models[0].t;held=np.sort(np.r_[native,(native[1:]+native[:-1])/2])
        peaks=np.zeros((2,2,6));ends=[None,None];all_diff=np.zeros(6);maxgram=[0.,0.]
        for t in held:
            native_j=np.flatnonzero(native==t);streams=[]
            for lev,b in enumerate(models):
                val,x,inv=b.at(float(t),target);streams.append(val)
                if len(native_j):
                    for j,order in enumerate((6,8)):
                        chk=b.local(int(native_j[0]),x,order)
                        peaks[lev,j]=np.maximum(peaks[lev,j],norms(chk-val))
                if t==held[0]:ends[lev]=norms(val-oracle).tolist()
                if t==held[-1]:
                    file=out/f'J12-quartic-common-label-outlet-{lev}.npz'
                    np.savez_compressed(file,material_u=target,t=t,six=val,
                        metric_coefficients=np.array([1.,0.,0.,0.,1/64]),native_parent_sha256=p['summary_sha256'],
                        convention='original u and fixed-u radial derivatives; half-period with z-axis half-turn')
                    doc.setdefault('outlets',[]).append(meta(file))
                if lev==0:rec=dict(t=float(t),native_index=int(native_j[0]) if len(native_j) else None,levels=[])
                m=metrics(val,t);maxgram[lev]=max(maxgram[lev],m['Gram'])
                rec['levels'].append(dict(label_residual=inv,**m))
            diff=norms(streams[0]-streams[1]);all_diff=np.maximum(all_diff,diff)
            rec['common_material_sixjet_difference']=diff.tolist();doc['rows'].append(rec)
            if len(native_j) and int(native_j[0]) in (0,30,55,68,72,74):
                print('SAME_J12_MATERIAL_POINT',rec,flush=True);save()
        doc.update(true_zero_time_sixjet_error=ends,all_149_times_sampled_sixjet_gap=all_diff.tolist(),
             all_149_times_sampled_Gram_max=maxgram,
             independent_six_and_eight_point_interpolation_discrepancy=peaks.tolist(),
             status='all 75 native rings and 74 interior times reread at the original 256 physical labels');save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
