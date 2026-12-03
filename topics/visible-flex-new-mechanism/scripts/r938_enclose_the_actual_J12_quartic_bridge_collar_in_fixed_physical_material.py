"""A posteriori comparison on the stored J12 bridge's quartic prefix.

Every frequency is in the original material coordinate. No Cauchy solve,
fit or earlier comparison is evaluated again.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, ctx
import r938_outward_space_time_residuals_for_a_frozen_regular_mass_pair as fl

B = fl.B
mul = fl.product
add = fl.add
ap = fl.dom.ap


def sub(a,b):
    return add(a,b,-1)


def ratio_upper(a):
    if not a.is_finite():
        raise ArithmeticError('Nonfinite interval')
    return fl.scalar_up(a)


def enc(a):
    if not a.is_finite():
        raise ArithmeticError('Nonfinite directed result')
    return fl.dom.base.encoded_upper(a.upper())


def up_record(d):
    return arb(int(d['numerator']))*arb(10)**int(d['power_of_ten'])


def scale(f):
    return fl.aball(ap(Q(f)))


def polylin(rows,co):
    return [sum((v*scale(w[i]) for v,w in zip(rows,co,strict=True) if i<len(w) and w[i]),B(0.))
            for i in range(max(map(len,co)))]


def shifted(power,mid,rad):
    return [sum((power[k]*math.comb(k,i)*mid**(k-i)*rad**i for k in range(i,len(power))),Q(0))
            for i in range(len(power))]


def deriv(z):
    return [(i+1)*v for i,v in enumerate(z[1:])] or [Q(0)]


def temps(poly,mid,rad):
    return [scale(v) for v in shifted(poly,mid,rad)]


def metric(T,a,b):
    mid=T+(a+b)/2;rad=(b-a)/2
    p=[Q(1),0,0,0,Q(1,64)];v=deriv(p);acc=deriv(v)
    return [temps(z,mid,rad) for z in (p,v,acc)]


def spectrum(fft,z,order):
    # Real part of the one-sided sum, including its single constant.
    z=np.asarray(z,np.complex128)
    if not np.all(np.isfinite(z)):
        raise ArithmeticError('Nonfinite archived spectrum')
    k=np.arange(len(z),dtype=float)*2
    ar=z.real.copy();bi=z.imag.copy()
    if order==-1:
        ar[0]=bi[0]=0.
        ar[1:],bi[1:]=bi[1:]/k[1:],-ar[1:]/k[1:]
    else:
        for _ in range(order):
            ar,bi=-bi*k,ar*k
    ar[1:]*=.5;bi[1:]*=.5
    bi[0]=0.
    err=fl.major(32*fl.U*(fl.amount(ar)+fl.amount(bi))+1e-260)
    return fft.from_half(ar,bi,err)


class AngularBoxes:
    def __init__(self,n,nmodes):
        self.n=n;self.j=nmodes;self.errors={}
        for mult in (1,2,3):
            degree=mult*nmodes
            z=arb.pi()**2*degree**2/(2*n**2)
            if not z<1:
                raise ArithmeticError('Angular sampling does not control extrema')
            self.errors[mult]=ratio_upper(z/(1-z))

    def whole(self,poly,mult=1):
        # On each angular segment common to all fields, use the linear
        # interpolant and a global second-derivative Bernstein remainder.
        lo,hi=fl.envelope(poly)
        lo,hi=np.broadcast_to(lo,(self.n,)),np.broadcast_to(hi,(self.n,))
        size=max(fl.mag(lo),fl.mag(hi))
        err=fl.major(self.errors[mult]*size)
        return fl.down(np.minimum(lo,np.roll(lo,-1))-err),fl.up(np.maximum(hi,np.roll(hi,-1))+err)

    def absolute(self,poly,mult=1):
        a,b=self.whole(poly,mult)
        return np.maximum(abs(a),abs(b))


def bounded(a):
    if not np.all(np.isfinite(a)):
        raise ArithmeticError('Nonfinite division or upper envelope')
    return arb(float(np.max(a)))


def plus(x,y):return fl.up(x+y)
def times(x,y):return fl.up(x*y)
def over(x,y):return fl.up(x/y)


class Reference:
    def __init__(self,d,final,fft,T):
        self.t=[Q.from_float(float(t)) for t in d['t']]
        self.k=[Q.from_float(float(t)) for t in final['base_knots']]
        self.ct=d;self.co=final['base_coef'];self.fft=fft;self.T=T
        self.left=final['left'];self.endpoints={};self.pieces={}
        self.p0=1+T**4/64
        self.mzero=B(float(self.left[1,0].real))*scale(self.p0**2)
        self.P=final['left'].shape[-1]
        if (len(self.t)!=99 or self.P!=193 or self.t[0]!=self.k[0] or self.t[0]!=0
            or self.t[-1]!=Q.from_float(.028) or self.t[-1] not in self.k
            or np.any(np.diff(d['t'])<=0) or any(a>=b for a,b in zip(self.k,self.k[1:]))
            or self.co.shape!=(4,len(self.k)-1,self.P)
            or final['free_knots'][0]!=float(self.t[-1])
            or any(d[z].shape!=(len(self.t),self.P) for z in ('l','m','n'))):
            raise ValueError('Different full finite collar or free-space support')

    def endpoints_at(self,i):
        if i not in self.endpoints:
            t=self.T+self.t[i];p=scale(1+t**4/64);v=scale(t**3/16)
            l,m,n=(self.ct[name][i] for name in ('l','m','n'))
            self.endpoints[i]=[(spectrum(self.fft,l,du)*p,
                    spectrum(self.fft,m,du+1)+spectrum(self.fft,n,du)*v) for du in (0,1)]
        return self.endpoints[i]

    def ell(self,i,a,b,du,dt=0):
        h=self.t[i+1]-self.t[i]
        mid=((a+b)/2-self.t[i])/h;rad=(b-a)/(2*h)
        po=[[1,0,-3,2],[0,h,-2*h,h],[0,0,3,-2],[0,0,-h,h]]
        if dt:po=[[z/h for z in deriv(s)] for s in po]
        co=[shifted(s,mid,rad) for s in po]
        return polylin([*self.endpoints_at(i)[du],*self.endpoints_at(i+1)[du]],co)

    def basis(self,k,du,mean_only=False):
        key=(k,du,mean_only)
        if key not in self.pieces:
            arr=[]
            for coeff in reversed(self.co[:,k]):
                z=coeff.copy()
                if mean_only:z[1:]=0
                else:z[0]=0
                arr.append(spectrum(self.fft,z,du))
            self.pieces[key]=arr
        return self.pieces[key]

    def eval_basis(self,k,a,b,du,dt=0,mean_only=False):
        raw=self.basis(k,du,mean_only);mid=(a+b)/2-self.k[k];rad=(b-a)/2
        polys=[[Q(0)]*i+[Q(1)] for i in range(4)]
        return polylin(raw,[shifted(deriv(p) if dt else p,mid,rad) for p in polys])

    def data(self,i,k,a,b):
        p,v,pp=metric(self.T,a,b)
        M=self.eval_basis(k,a,b,0);M[0]=M[0]+self.mzero
        N=add(self.eval_basis(k,a,b,-1,1),mul(p,self.eval_basis(k,a,b,0,0,True)))
        return (p,v,pp,self.ell(i,a,b,0),self.ell(i,a,b,1),self.ell(i,a,b,0,1),
                M,self.eval_basis(k,a,b,1),self.eval_basis(k,a,b,0,1),N)


def scalar(poly):
    lo,hi=fl.envelope(poly)
    return arb(float(lo)).union(arb(float(hi)))


def quantities(D,box):
    p,v,pp,L,Lu,Lt,M,Mu,Mt,N=D
    p2=mul(p,p);p3=mul(p,p2)
    S=sub(mul(M,M),mul(p3,pp))
    A=sub(sub(mul(mul(p3,L),Lt),mul(mul(p,L),Mu)),mul(v,S))
    C=add(sub(mul(mul(p2,mul(L,L)),Mt),mul([B(2.)],mul(mul(M,Mu),L))),mul(S,Lu))
    defect=sub(sub(mul(p2,Lt),Mu),mul(mul(p,v),N))
    ndef=sub(mul(mul(p2,L),N),S)
    P,V,PP=map(scalar,(p,v,pp))
    q=(PP/P).sqrt();mix=P**2*q
    low,hi=box.whole(L);ma=box.absolute(M)
    if (not np.all(low>0) or not P>0 or not q>0):
        raise ArithmeticError('Reference lost positive L or quartic type')
    inv=fl.scalar_low(mix)
    mpart=over(ma,inv)
    if not np.all(mpart<1):
        raise ArithmeticError('Reference left the positive r,s sector')
    rr=over(plus(1.,mpart),low)
    gradient=over(plus(over(box.absolute(Mu),inv),times(rr,box.absolute(Lu))),low)
    ra=over(box.absolute(A,2),fl.down(fl.scalar_low(P**3)*low))
    rc=over(box.absolute(C,3),fl.down(fl.scalar_low(P**2)*fl.down(low*low)))
    force=bounded(over(plus(times(rr,ra),over(rc,inv)),low))
    growth=(3*abs(V*PP)*bounded(rr).max(arb('12.01'))**2+q*bounded(gradient)).upper()
    fields=dict(RL=bounded(ra),RM=bounded(rc),force=force,growth=growth,
                primitive_defect=bounded(box.absolute(defect))/P**2,
                n_gap=bounded(over(box.absolute(ndef,2),fl.down(fl.scalar_low(P**3)*low))),
                largest_L=bounded(hi),smallest_L=arb(float(np.min(low))),
                largest_r_s=bounded(rr),g=bounded(gradient))
    return fields,P,V,PP,q


def ratio_fields(error,q,pp,p,Lmax):
    # The lower bound .72 on the true sum and the reciprocal of L on the
    # reference give a lower bound along the entire line segment in (r,s).
    ss=arb('0.72').min(2/Lmax).lower()
    return 4*error/(p*ss**2),2*q*error/ss,2*pp*error


def meta(path):
    b=path.read_bytes()
    return dict(name=path.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())


def summary(folder,entry):
    p=folder/'summary.json'
    if meta(p)!=dict(name=p.name,bytes=entry['summary_bytes'],sha256=entry['summary_sha256']):
        raise ValueError('Changed parent receipt')
    doc=json.loads(p.read_bytes())
    for f in entry['files']:
        if meta(folder/f['name'])!=f:raise ValueError('Changed parent field '+f['name'])
    return doc

def intervals(numerator,power):
    lo,hi=fl.envelope(numerator)
    m=fl.scalar_low(power);M=fl.scalar_up(power)
    if not m>0:raise ArithmeticError('Frame normalization failed')
    return fl.down(np.minimum(lo/m,lo/M)),fl.up(np.maximum(hi/m,hi/M))


def skew(n,m):
    shape=(len(n),3,3)
    K=np.zeros(shape)
    K[:,2,0]=m;K[:,0,2]=-m
    K[:,2,1]=n;K[:,1,2]=-n
    return K


def mm(x,y):
    # At most three products/sums in each entry, and one radius per entry.
    val=np.matmul(x.v,y.v)
    err=3*(x.m*y.e+y.m*x.e+x.e*y.e+32*fl.U*x.m*y.m)
    return B(val,fl.major(err))


class Positions:
    """Same 256 marked material meridians, with all local losses paid once."""
    def __init__(self,lo,hi):
        if lo.shape!=(256,8,3) or hi.shape!=lo.shape or not np.all(lo<=hi):
            raise ValueError('Different certified original meridians')
        R=lambda z:np.stack((z[:,6],z[:,1],z[:,7]),axis=-1)
        self.R=.5*(R(lo)+R(hi));self.X=.5*(lo[:,0]+hi[:,0])
        def radius(mid,l,h):
            return fl.major(max(fl.mag(mid-l),fl.mag(h-mid))+16*fl.U)
        self.er=arb(3)*arb(radius(self.R,R(lo),R(hi)))
        self.ex=arb(2)*arb(radius(self.X,lo[:,0],hi[:,0]))
        self.records=[]

    def push(self,D,dt,errors):
        p,_,_,_,_,_,M,_,_,N=D
        p=scalar(p);mlo,mhi=intervals(M,p**2);nlo,nhi=intervals(N,p)
        stride=len(mlo)//256
        if stride*256!=len(mlo):raise ValueError('Marked Fourier grid mismatch')
        mlo,mhi,nlo,nhi=(a[::stride] for a in (mlo,mhi,nlo,nhi))
        m0=.5*(mlo+mhi);n0=.5*(nlo+nhi)
        def err(x,lo,hi):
            return arb(fl.major(max(fl.mag(x-lo),fl.mag(hi-x))+fl.U))
        e=err(m0,mlo,mhi)+err(n0,nlo,nhi)+errors[1]+errors[2]
        step=ap(dt);K=B(skew(n0,m0))*scale(dt)
        kn=step*(arb(fl.mag(n0))+arb(fl.mag(m0)))
        if not kn<1:raise ArithmeticError('Constant-frame exponential majorant too large')
        eye=B(np.tile(np.eye(3),(256,1,1)))
        power=eye;Y=eye;I=eye
        for j in range(1,7):
            power=mm(power,K)*scale(Q(1,j));Y=Y+power;I=I+power*scale(Q(1,j+1))
        tail=(kn.exp()*kn**7/5040).upper()
        off=mm(B(self.R),I)*scale(dt)
        move=B(self.X)+B(off.v[:,:,1],off.e)
        turn=mm(B(self.R),Y)
        # Matrix operator norm <=3 times maximal entry. Euclidean vector
        # norm <=2 times maximal entry. At the step start R_true is orthogonal.
        if not fl.mag(self.R)<2 or not fl.mag(self.X)<4:
            raise ArithmeticError('Unexpected reference drift')
        rounding=3*arb(turn.e)+6*tail
        self.ex=(self.ex+step*(self.er+step*e/2+6*tail)+2*arb(move.e)).upper()
        self.er=(self.er+step*e+rounding).upper()
        self.R=turn.v;self.X=move.v

    def store(self,d,errors,T,angle_p,angle_v,at):
        p,v=angle_p,angle_v
        P,V,PP,L,_,_,M,_,_,N=d
        def val(poly,den):
            lo,hi=intervals(poly,den)
            stride=len(lo)//256
            lo=lo[::stride];hi=hi[::stride]
            mid=(lo+hi)*.5
            er=fl.major(max(fl.mag(hi-mid),fl.mag(mid-lo))+fl.U)
            return mid,arb(er)
        nom=[val(f,z) for f,z in ((L,p),(M,p**2),(N,p))]
        frame=[B(self.R[:,:,i]) for i in range(3)]
        E,Tr,Nr=frame
        sv,sr=fl.aball(v),fl.aball(p)
        fields=[B(self.X),Tr,sr*E,
                B(nom[2][0][:,None])*Nr,
                sv*E+sr*B(nom[1][0][:,None])*Nr,
                sr*((-sv)*Tr+sr*B(nom[0][0][:,None])*Nr)]
        lost=[(z[1]+err).upper() for z,err in zip(nom,errors,strict=True)]
        # The nominal values are independent physical scalars on each label.
        # Radius of the exact reference frame is measured in operator norm.
        magl,magm,magn=(arb(fl.mag(z[0])) for z in nom)
        rad=[self.ex,self.er,p*self.er,
             magn*self.er+lost[2],(abs(v)+p*magm)*self.er+p*lost[1],
             p*((abs(v)+p*magl)*self.er+p*lost[0])]
        total=[(r+2*arb(z.e)).upper() for z,r in zip(fields,rad,strict=True)]
        self.records.append((float(at),np.stack([z.v for z in fields],axis=1),
                              [ratio_upper(v) for v in total],np.stack([z[0] for z in nom],axis=1),
                              [ratio_upper(v) for v in lost]))


def run(cfg,root,out,doc,save):
    parents=cfg['parents']
    W=summary(root/'0',parents[0])
    S=summary(root/'1',parents[1])
    J=summary(root/'2',parents[2])
    def read(folder,name):
        with np.load(root/str(folder)/name,allow_pickle=False) as f:
            return {k:f[k].copy() for k in f.files}
    def file(i,j):return parents[i]['files'][j]['name']
    finite=read(0,file(0,0))
    ct=read(1,file(1,0));final=read(1,file(1,1))
    initial=read(2,file(2,0))
    T=Q(W['source_terminal_time'])
    if (str(T)!=str(initial['exact_time']) or T!=Q(5882007452315891,18014398509481984)
        or str(finite['physical_input_sha256'])!=cfg['physical_inlet_sha256']
        or S['source_sha256']!=cfg['bridge_source_sha256']
        or S['config_sha256']!=cfg['bridge_config_sha256']
        or any(dict(name=S[name]['file'],bytes=S[name]['bytes'],sha256=S[name]['sha256'])!=entry
               for name,entry in zip(('cauchy_state','final_state'),parents[1]['files'],strict=True))
        or J['exact_marked_rim_file']!=parents[2]['files'][0] or not J['complete_marked_rim']):
        raise ValueError('Archive/physical input registration changed')
    left=final['left']
    if not (np.array_equal(left[:,:129],finite['hard_inshape']) and np.all(left[:,129:]==0)):
        raise ValueError('Returned 193-coefficient inlet differs from the certified 129')
    direct=root/'2'/J['directed_residual_file']['name']
    if meta(direct)!=J['directed_residual_file']:raise ValueError('Different previous true comparison')
    last=None
    with direct.open() as f:
        for line in f:last=json.loads(line)
    if last is None or Q(last['right'])!=T:raise ValueError('Wrong terminal comparison')
    prev={k:up_record(v) for k,v in last['physical_upper'].items()}
    inherited=(prev['V']+prev['G']*prev['dx']).upper()
    epsilon=[]
    for key in ('l','m','n'):
        rec=W['fields'][key]
        epsilon.append(up_record(rec['finite_nominal_minus_bridge'])+up_record(rec['alias']))
    fft=fl.FFT(cfg['angles']);box=AngularBoxes(fft.n,192)
    ref=Reference(ct,final,fft,T)
    marks=Positions(initial['lower'],initial['upper'])
    end=ref.t[-1]
    knots=sorted(set(ref.t+[v for v in ref.k if v<=end]))
    interval_edges=[knots[0]]
    for a,b in zip(knots,knots[1:]):
        interval_edges.extend(a+(b-a)*Q(j,cfg['radial_parts']) for j in range(1,cfg['radial_parts']+1))
    saved=set(ref.t);save_at={ref.t[i] for i in (0,1,12,49,98)}
    prev_k=None;E=None;lcorr=arb(0);maxerr=[arb(0)]*3
    stepno=0
    def ix(seq,x):
        import bisect
        return min(len(seq)-2,bisect.bisect_right(seq,x)-1)
    def knot(a,i,k):
        nonlocal E,lcorr,prev_k
        p,v,pp=map(scalar,metric(T,a,a));q=(pp/p).sqrt();mix=p*p*q
        cur=ref.eval_basis(k,a,a,0)
        if prev_k is None:
            orig=spectrum(fft,left[1],0)*scale(ref.p0**2)
            dm=bounded(box.absolute(sub(add(cur,[ref.mzero]),[orig])))
            l=ref.ell(i,a,a,0)
            dl=bounded(box.absolute(sub(l,[spectrum(fft,left[0],0)*scale(ref.p0)])))
            lo=arb(float(np.min(box.whole(l)[0])))
            if not lo>0:raise ArithmeticError('No positive initial reference')
            E=(inherited+((epsilon[1]+dm/p**2)/q+
                           (arb('12.01')+inherited)*(p*epsilon[0]+dl))/lo).upper()
            lcorr=(dl+abs(v/p)*arb.pi()*dm).upper()
            doc['inlet']={'old_same_material_r_s':enc(inherited),'nominal_to_original_inlet':
                           [enc(z) for z in epsilon],'L_change':enc(dl),'M_change':enc(dm),'E':enc(E)}
        elif k!=prev_k:
            jump=bounded(box.absolute(sub(cur,ref.eval_basis(prev_k,a,a,0))))
            ll=arb(float(np.min(box.whole(ref.ell(i,a,a,0))[0])))
            if not ll>0:raise ArithmeticError('No positive L at piece boundary')
            E=(E+jump/(mix*ll)).upper()
            # Period-pi zero-mean primitive of a zero-mean trigonometric
            # polynomial has sup at most pi times the source sup.
            lcorr=(lcorr+abs(v/p)*arb.pi()*jump).upper()
        prev_k=k

    trace=out/'directed-original-material-collar.jsonl'
    with trace.open('w') as stream:
        for a,b in zip(interval_edges,interval_edges[1:]):
            i=ix(ref.t,a);k=ix(ref.k,a);knot(a,i,k)
            D=ref.data(i,k,a,b)
            stats,p,v,pp,q=quantities(D,box)
            dt=ap(b-a);growth=stats['growth']
            E=(E+dt*stats['force'])*(dt*growth).exp();E=E.upper()
            lcorr=(lcorr+dt*stats['primitive_defect']).upper()
            err=list(ratio_fields(E,q,pp,p,stats['largest_L']))
            err[0]+=lcorr/p;err[2]+=stats['n_gap']
            err=[z.upper() for z in err]
            maxerr=[u.max(w).upper() for u,w in zip(maxerr,err,strict=True)]
            marks.push(D,b-a,err)
            record=dict(left=str(a),right=str(b),physical_left=str(T+a),physical_right=str(T+b),
                        Riemann_error=enc(E),Codazzi_L_integral_error=enc(lcorr),
                        true_to_frozen_exact_Codazzi_shape=[enc(z) for z in err],
                        bounds={key:enc(z) for key,z in stats.items() if key!='smallest_L'},
                        L_lower=fl.scalar_low(stats['smallest_L']))
            stream.write(json.dumps(record,allow_nan=False)+'\n');stream.flush()
            stepno+=1;doc.update(cells=stepno,through=str(b),max_shape=[enc(a) for a in maxerr])
            if b in saved:
                # The right piece is the stored scipy knot convention; tiny
                # coefficient jumps are charged even at the terminal free seam.
                j=ix(ref.t,b);kk=ix(ref.k,b);knot(b,j,kk)
                at=ref.data(j,kk,b,b)
                ss,p1,v1,pp1,q1=quantities(at,box)
                er=list(ratio_fields(E,q1,pp1,p1,ss['largest_L']))
                er[0]+=lcorr/p1;er[2]+=ss['n_gap']
                maxerr=[u.max(z).upper() for u,z in zip(maxerr,er,strict=True)]
                # The finite Lref already differs from the true L by its
                # Riemann estimate; adding lcorr also encloses the exact L_B.
                marks.store(at,er,T,p1,v1,b)
                doc.update(rings=len(marks.records),terminal_shape=[enc(z) for z in er],
                           terminal_marked_sixjet_radii=marks.records[-1][2],max_shape=[enc(z) for z in maxerr])
                if b in save_at:
                    np.savez_compressed(out/'latest-physical-ring.npz',relative_t=str(b),
                        centers=marks.records[-1][1],radii=marks.records[-1][2],shape=marks.records[-1][3],
                        shape_radii=marks.records[-1][4],u_over_pi=np.arange(256)/256)
                    print('NEW_J12_COLLAR_RING',str(b),doc['terminal_shape'],flush=True)
                save()
    if stepno!=len(interval_edges)-1 or len(marks.records)!=98:raise ValueError('Incomplete collar')
    path=out/'genuine-quartic-collar-same-256-material-mark-enclosures.npz'
    np.savez_compressed(path,relative_t=[v[0] for v in marks.records],
        exact_initial_time=str(T),sixjet_centers=np.array([v[1] for v in marks.records]),
        sixjet_euclidean_radius=np.array([v[2] for v in marks.records]),
        second_form_centers=np.array([v[3] for v in marks.records]),
        second_form_radius=np.array([v[4] for v in marks.records]),
        u_over_pi=np.arange(256)/256,quantity_order=['X','Xt','Xu','Xtt','Xtu','Xuu'],
        scope='Exact smooth J12 shoulder. Each ball is at fixed original material u and marked time; whole-interval trace comparison stored in directed JSONL.')
    doc.update(marked_fields=meta(path),directed_cells=meta(trace),
               status='completed true physical comparison on the returned quartic interval')


def main():
    apg=argparse.ArgumentParser()
    for name in ('config','parents','out'):apg.add_argument('--'+name,type=Path,required=True)
    a=apg.parse_args();cfg=json.loads(a.config.read_bytes());ctx.prec=cfg['bits']
    out=a.out;out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',old_PDE=0,old_Cauchy_reruns=0,old_fits=0,cells=0,rings=0,
             new_bridge_post_collar_verified=False,embedded_cap_verified=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:run(cfg,a.parents,out,doc,save);save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
