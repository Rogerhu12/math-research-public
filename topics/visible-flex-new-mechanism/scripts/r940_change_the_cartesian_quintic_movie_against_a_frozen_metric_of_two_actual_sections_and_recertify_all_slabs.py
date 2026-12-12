"""Change the Cartesian controls of a verified dyadic torus while holding one explicit metric on its material torus."""
from pathlib import Path
from fractions import Fraction
import json
import os
import time
import numpy as np
from flint import ctx
import certified_reconstructed_quintic_movie as parent

RUN=48951797259
HASH='c75d3f28135f43fcd478dcdb51ff431db07835d9b5ceff8f788ccf3a0818ec13'
OUT='physical_coframe_and_stress_updates_on_a_fixed_two_section_metric_of_the_verified_quintic_torus.json'
PAR='accepted_cartesian_nets_and_frozen_two_section_metric_of_the_quintic_torus.npz'
SH=parent.SH
DEN=parent.DEN
Basis=parent.certified.Basis

def grid(shape,offset):
    return np.stack(np.meshgrid(*[(np.arange(n)+offset)/n for n in shape],indexing='ij'),axis=-1).reshape(-1,2)

def dot(x,y):
    return np.einsum('...i,...i->...',x,y)

def gram(T):
    return T@T.swapaxes(-2,-1)

def eig(T,W):
    Z=W@T
    a=dot(Z[:,0],Z[:,0]);b=dot(Z[:,0],Z[:,1]);c=dot(Z[:,1],Z[:,1])
    tr=(a+c)*.5;q=np.hypot((a-c)*.5,b)
    return tr-q,tr+q

def metric(j0,j1,w):
    E=np.concatenate((np.sqrt(1-w)*j0[:,1:],np.sqrt(w)*j1[:,1:]),axis=2)
    T=E[:,:2];g=gram(T)
    if E.shape[1]<5:return g,None
    b=E[:,2:]-(E[:,2:]@T.swapaxes(1,2))@np.linalg.solve(g,T)
    return g,(dot(b[:,0],b[:,2])-dot(b[:,1],b[:,1]))/np.linalg.det(g)

def exact_K(K0,K1,q,w,c):
    # Tangent and covariant normal scalar products in the fixed product immersion.
    fun=parent.certified.exact_point
    multi=[(1,0),(0,1),(2,0),(1,1),(0,2)]
    a,b=([fun(k,q,i,j) for i,j in multi] for k in (K0,K1))
    def s(i,j):return sum((1-w)*x*y+w*z*t for x,y,z,t in zip(a[i],a[j],b[i],b[j]))
    g00,g01,g11=s(0,0),s(0,1),s(1,1);det=g00*g11-g01*g01
    def proj(i,j):
        x,y=s(i,0),s(i,1);z,t=s(j,0),s(j,1)
        return (g11*x*z-g01*(x*t+y*z)+g00*y*t)/det
    return (s(2,4)-s(3,3)-proj(2,4)+proj(3,3))/(c*det)

def endpoints(K,report,cap):
    q=[];w=[]
    for section in report['weighted_marks']:
        start=len(q);q.extend(section['points']);w.append(dict(labels=list(range(start,len(q))),weights=section['weights']))
    return parent.certified.endpoints(K[0],K[-1],np.asarray(q),w,cap)

def prices(K,B,W,mid=True):
    l=np.inf;u=-np.inf;arg=[None,None];previous=None
    for i,k in enumerate(K):
        t=B.jets(k.astype(float)/DEN)[:,1:3]
        sequence=[(i,0.,t)]
        if previous is not None and mid:sequence.append((i-1,.5,.5*(previous+t)))
        for cell,h,T in sequence:
            lo,hi=eig(T,W);a=lo.argmin();b=hi.argmax()
            if lo[a]<l:l=float(lo[a]);arg[0]=[cell,h,int(a)]
            if hi[b]>u:u=float(hi[b]);arg[1]=[cell,h,int(b)]
        previous=t
    return dict(lower=l,upper=u,peak=max(1-l,u-1),arg=arg)

def inverse_gradient(load,frequency,length):
    f=np.fft.fft2(load.reshape(*SH,2,3),axes=(0,1))
    k=frequency;d2=np.sum(k*k,axis=2);keep=d2>0
    mult=np.zeros_like(d2);mult[keep]=1/(d2[keep]*(1+length**2*d2[keep])**2)
    z=np.fft.ifft2(-1j*(k[...,None]*f).sum(axis=2)*mult[...,None],axes=(0,1)).real
    return z

def build(K,ts,w,c):
    q=grid(SH,0.);B=Basis(q,*SH,1)
    g,_=metric(B.jets(K[0]/DEN),B.jets(K[-1]/DEN),w);g*=c
    chol=np.linalg.cholesky(g);white=np.linalg.inv(chol)
    k=np.stack(np.meshgrid(*(2*np.pi*n*np.fft.fftfreq(n) for n in SH),indexing='ij'),axis=-1)
    n=len(K);V=np.zeros((2,n,*SH,3),dtype=np.int32);values=[]
    # Include every true endpoint of the literal smoothstep movie in both physical load banks.
    for i,P in enumerate(K):
        T=B.jets(P.astype(float)/DEN)[:,1:3];Z=white@T
        lam,v=np.linalg.eigh(gram(Z));a=v.swapaxes(1,2)@white;world=a@T
        dst=(chol@v)@((v.swapaxes(1,2)@Z)/np.sqrt(lam)[:,:,None])
        err=lam-1;peak=np.max(abs(err))
        # Smooth both active signs. The adjoint of the gradient contributes -div on the torus.
        f=np.sign(err)*np.exp(np.maximum(-48.,(abs(err)-peak)/.033))
        stress=-np.einsum('ns,nsj,nsk->njk',f,a,world)
        for h,(A,length) in enumerate(((dst-T,.043),(stress,.022))):
            x=inverse_gradient(A,k,length);mx=np.max(np.linalg.norm(x,axis=2))
            if mx>0:x*=min(1.e4,.015/mx)
            V[h,i]=parent.collocate(x.reshape(-1,3))
        values.append(float(peak))
    return V,values

def changed(K,V,j,a):
    load=V[j%2];factor=np.full(len(K),a)
    if j>=2:factor[0]=0.
    d=np.rint(load.astype(float)*factor[:,None,None,None]).astype(np.int64)
    y=K.astype(np.int64)+d
    if np.max(abs(y))>=2**31:raise ArithmeticError('integer control overflow')
    return y.astype(np.int32)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    source=json.loads((p/parent.OUT).read_text())
    if not(source['finished'] and source['entire_tube'] and len(source['certified_slabs'])+1==source['phase_count']):raise ValueError('unverified reconstructed parent')
    with np.load(p/parent.PAR,allow_pickle=False) as z:
        if int(z['source'])!=parent.RUN or str(z['sha256'])!=parent.HASH or int(z['choice'])!=parent.CHOICE or int(z['spatial_denominator'])!=DEN:raise ValueError('wrong stored source')
        K=z['controls'].copy();clock=z['clock'].copy()
    ts=clock/parent.TD;cap=Fraction(*source['endpoint']['D_rational']);r=float(cap)/10
    coarse=grid((41,45),.337);bc=Basis(coarse,*SH,2)
    j0=bc.jets(K[0]/DEN);j1=bc.jets(K[-1]/DEN)
    trial=[]
    for w8 in (0,2,3,4,5,6,8):
        g,curv=metric(j0,j1,w8/8);white=np.linalg.inv(np.linalg.cholesky(g))
        m=prices(K[::11] if (len(K)-1)%11==0 else np.concatenate([K[::11],K[-1:]]),bc,white,False)
        c=int(np.ceil((1<<20)*max((m['lower']+m['upper'])*.5,1.015*r*r*np.max(abs(curv)))))
        z=c/(1<<20);pk=max(1-m['lower']/z,m['upper']/z-1)
        trial.append([float(pk),w8,c,float(min(curv)/z),float(max(curv)/z)])
    row=min(trial);w8,c20=row[1:3];w=w8/8;c=c20/(1<<20)
    def white(B):
        G,_=metric(B.jets(K[0]/DEN),B.jets(K[-1]/DEN),w)
        return np.linalg.inv(np.linalg.cholesky(c*G))
    qk=grid((127,131),.437);bk=Basis(qk,*SH,2);gk,curv=metric(bk.jets(K[0]/DEN),bk.jets(K[-1]/DEN),w);curv/=c
    witness=[]
    for i in [int(curv.argmin()),int(curv.argmax())]:
        val=exact_K(K[0],K[-1],qk[i],Fraction(w8,8),Fraction(c20,1<<20))
        witness.append(dict(q=qk[i].tolist(),numerator=str(val.numerator),denominator=str(val.denominator),value=float(val)))
    D=dict(finished=False,parent=RUN,parent_sha256=HASH,reference_sections=[0,len(K)-1],candidate_metrics=trial,weight_eighths=w8,
           scalar_numerator=c20,scalar_denominator=1<<20,curvature_grid=[127,131],target_curvature_witnesses=witness,
           true_parent_radius=r,selected=None)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    V,peaks=build(K,ts,w,c);D['per_time_parent_peaks']=peaks
    print('locked positive product metric and two signed curvature witnesses',row,[v['value'] for v in witness],flush=True)
    # Preselection keeps the physical clock, comparator and actual first diameter independent.
    sample=np.unique(np.r_[np.arange(0,len(K),5),len(K)-1]);bc=Basis(coarse,*SH,1);wc=white(bc)
    before=prices(K[sample],bc,wc,False);proposals=[];queue=[]
    for j in range(4):
        for amp in (1.,.5,.25,.125,.0625,.03125):
            # In this screening only the saved indices are used, there is no interpolation across a skipped clock.
            y=changed(K[sample],V[:,sample],j,amp);m=prices(y,bc,wc,False);idx=len(proposals)
            proposals.append(dict(bank=j,amplitude=amp,coarse=m))
            if m['peak']<before['peak']-1.e-9:queue.append((m['peak'],idx))
    D.update(coarse_parent=before,proposals=proposals);save()
    qf=np.vstack([grid((71,73),.219),grid((53,59),.719),grid((37,41),.433)])
    bf=Basis(qf,*SH,1);wf=white(bf)
    pf=prices(K,bf,wf);D.update(independent_parent=pf,independent_sites=len(qf),independent_phases=2*len(K)-1);save()
    ordered=[];bankcount={}
    for _,i in sorted(queue):
        j=proposals[i]['bank']
        if bankcount.get(j,0)<2:ordered.append(i);bankcount[j]=bankcount.get(j,0)+1
    certified=parent.certified;certified.DEN=DEN;certified.prepare()
    stop=int(os.environ['BOUR_SCIENCE_START'])+305*60;short=[]
    for i in ordered:
        rec=proposals[i];Y=changed(K,V,rec['bank'],rec['amplitude'])
        m=prices(Y,bf,wf);rec['actual']=m;save()
        if m['peak']>=pf['peak']-1.e-9:continue
        hi=cap if np.array_equal(Y[0],K[0]) else certified.diameter(Y[0]);ep=endpoints(Y,source,hi);rec['endpoint']=ep
        if ep['valid']:short.append((m['peak'],i))
        save()
    cover=parent.cover;cover.OUT=o;cover.DEN=DEN
    for _,i in sorted(short):
        if time.time()>stop-12*60:break
        rec=proposals[i];Y=changed(K,V,rec['bank'],rec['amplitude']);ep=rec['endpoint'];geom={}
        def progress():rec['cover']=geom;save()
        order=[a[0] for a in rec['actual']['arg'] if a[0]<len(Y)-1]
        cover.prove(Y,ep,list(dict.fromkeys(order)),stop,geom,progress)
        if len(geom.get('certified_slabs',[]))!=len(Y)-1 or geom.get('remaining_box_counts')!=[0,0]:continue
        np.savez_compressed(o/PAR,controls=Y,clock=clock,spatial_denominator=DEN,clock_denominator=parent.TD,
            reference_controls=K[[0,-1]],reference_weight_eighths=w8,reference_scalar_numerator=c20,reference_scalar_denominator=1<<20,
            parent=RUN,artifact_sha256=HASH,bank=rec['bank'],amplitude=rec['amplitude'])
        D['selected']=i;print('full physical coframe move with invariant target',pf['peak'],rec['actual']['peak'],ep,flush=True);break
    D['finished']=True;save()

if __name__=='__main__':main()
