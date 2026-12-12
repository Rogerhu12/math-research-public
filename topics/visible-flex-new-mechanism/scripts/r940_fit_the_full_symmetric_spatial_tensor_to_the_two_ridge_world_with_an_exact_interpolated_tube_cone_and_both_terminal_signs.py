"""Fit a full positive spatial matrix on the two-ridge torus against its unchanged static reference."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import actual_second_ridge as two
import rigorous_terminal_ridge_jets as directed

parent=two.parent
UNIT=1<<24
RUN=48943303938
HASH='03b88eba0a5943d0e87d9b537e0493655a66f7f73676ff85576fde02fe693d4a'
CHOICE=4
OUT='positive_spatial_tensors_and_terminal_harmonic_audit_on_the_certified_two_ridge_torus.json'
PAR='physical_post_ridge_affine_tensors_and_exact_full_tube_certificates_on_the_frozen_metric.npz'
I=np.eye(3)
EYE=np.eye(3,dtype=np.int64)


def coeff(v):
    z=np.asarray(v);x,y,h=np.moveaxis(z,-1,0)
    return np.stack([x*x,y*y,h*h,2*x*y,2*x*h,2*y*h],axis=-1)


def fit(T,trust):
    eye=np.array([1.,1.,1.,0.,0.,0.]);x=np.r_[eye,1.,1.]
    rows=[];rhs=[];history=[]
    bounds=[(v-trust,v+trust) for v in eye]+[(1.,1+trust),(.0,2.)]
    for it in range(25):
        M=parent.matrix(x[:6]);a=x[6];l,U=np.linalg.eigh(M)
        rows.extend([np.r_[-coeff(U[:,0]),1.,0.],np.r_[coeff(U[:,-1]),-2.,0.] ]);rhs.extend([0.,-1.])
        g=T@M@T.swapaxes(1,2);v,V=np.linalg.eigh(g)
        e=max(1-v[:,0].min(),v[:,1].max()-1);history.append([it,float(e),float(a),float(l[0]),float(l[-1])])
        for j,sign in [(0,-1),(1,1)]:
            h=sign*(v[:,j]-1);ii=np.argpartition(h,-24)[-24:]
            z=np.einsum('ni,nij->nj',V[ii,:,j],T[ii])
            for w in coeff(z):
                rows.append(np.r_[sign*w,0.,-1.]);rhs.append(float(sign))
        if it and e<x[7]+5e-8 and l[0]>a-2e-8 and l[-1]<2*a-1+2e-8:break
        r=linprog([0.,0.,0.,0.,0.,0.,0.,1.],A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
        if not r.success:raise ArithmeticError(r.message)
        x=r.x
    return parent.matrix(x[:6]),history


def realize(P):
    if np.max(abs(P-I))<1.e-10:return UNIT*EYE,[UNIT**2,UNIT**2]
    M=P.copy();unit=UNIT**2;ei=EYE.astype(object)
    for _ in range(5):
        l=np.linalg.eigvalsh(M);M+=max(0.,1.+3.e-6-2*l[0]+l[-1])*I
        A=np.rint(UNIT*np.linalg.cholesky(M)).astype(np.int64)
        Q=A.astype(object)@A.astype(object).T
        v=np.linalg.eigvalsh(np.asarray(Q,float))
        lower=int(np.floor(v[0]))-4;upper=int(np.ceil(v[-1]))+4
        if lower>=unit and 2*lower-upper>=unit and parent.psd(Q-lower*ei) and parent.psd(upper*ei-Q):
            return A,[lower,upper]
        M+=8e-6*I
    raise ArithmeticError('positive rolling cone failed after quantization')


def load(p):
    data=json.loads((p/two.OUT).read_text())
    if not data['finished'] or data['selected']!=CHOICE or data['reference']!=two.prior.REF or data['source']!=two.RUN or data['source_zip']!=two.HASH:
        raise ValueError('wrong selected second ridge')
    with np.load(p/two.PAR,allow_pickle=False) as z:
        if int(z['source'])!=two.RUN or int(z['first_layer_choice'])!=two.CHOICE or int(z['unit'])!=two.UNIT:
            raise ValueError('different retained second-ridge interpolation')
        knots=z['knots'].copy();second=z['rational_parameters'][CHOICE].copy()
    return (*two.recover(p)[:-1],knots,second,data)


def wave_at(z,T,row):
    e,k,phi,a,s=row[:3],row[3],row[4],row[5:8],row[8]
    x=s*(z+np.sin(k*(z@e)-phi)[:,None]*a/k)
    tang=s*(T+((T@e)*np.cos(k*(z@e)-phi)[:,None])[:,:,None]*a)
    return x,tang


def real(x):
    x=F(int(x) if isinstance(x,np.integer) else x);return arb(int(x.numerator))/int(x.denominator)


def terminal(K,den,cap,chart,guards,L,first,second,A,old):
    oldworld=parent.clock.old;oldworld.cert.DEN=den
    asmat=lambda a,d: np.array([[F(int(x),d) for x in row] for row in a],dtype=object)
    Q=asmat(L,parent.DEN);M=asmat(A,UNIT)
    def norm1(Q):
        return max(max(sum(abs(x) for x in row) for row in Q),max(sum(abs(x) for x in row) for row in Q.T))
    def field(row):return [F(int(x),two.UNIT) for x in row]
    f,b=field(first),field(second)
    lipschitz=oldworld.world_lip(K[-1],den)*f[8]*b[8]*norm1(M)
    lipschitz*=norm1(Q)+sum(abs(x) for x in f[:3])*sum(abs(x) for x in f[5:8])
    lipschitz*=1+sum(abs(x) for x in b[:3])*sum(abs(x) for x in b[5:8])
    def mat(x,Q):return [sum((v*real(w) for v,w in zip(x,col)),arb(0)) for col in Q.T]
    def transform(x,u,Q):
        z=sum((v*real(w) for v,w in zip(x,u[:3])),arb(0))
        trig=(real(u[3])*z-real(u[4])).sin()/real(u[3])
        return [real(u[8])*(v+real(c)*trig) for v,c in zip(mat(x,Q),u[5:8])]
    sign=[];errors=[];unit=1<<41
    for g in guards:
        pq,err=parent.clock.endpoint(g['q'],chart,parent.chart.DEN)
        x=[oldworld.cert.exact_point(K[0],p) for p in g['q']];y=[];rounding=F(0)
        for q in pq:
            z=[real(a) for a in oldworld.cert.exact_point(K[-1],q)]
            z=mat(transform(transform(z,f,Q),b,EYE),M)
            approx=[F(round(float((v*unit).mid())),unit) for v in z];y.append(approx)
            rem=sum((abs(v-real(w)) for v,w in zip(z,approx)),arb(0))
            rounding=max(rounding,F(float(np.nextafter(float(rem.upper()),np.inf))))
        error=rounding+lipschitz*max(err,default=F(0));errors.append([error.numerator,error.denominator])
        d=(oldworld.macros.rigorous(x,y,np.asarray(g['weights'],dtype=np.int64),g['sign'])-error)/cap
        sign.append([int(g['sign']),d.numerator,d.denominator])
    return dict(valid=all(10*n>3*d for _,n,d in sign),signed=sign,position_errors=errors,image=old['image'])


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=190
    K,tk,den,ep,c,cn,guards,ak,A,B,ft,F1,st,F2,data=load(p)
    cap=F(*ep['D_rational']);r=float(cap/10)
    def world(q,t):
        z=parent.clock.physical(K,tk,den,q,t,c,cn);g=two.first_at(t,ak,A,ft,F1,r)
        x,T=two.apply_first(z[:,0],z[:,1:3],g)
        k,h=parent.at(t,st);v=((1-h)*F2[k]+h*F2[k+1])/two.UNIT
        v[8]=max(v[8],two.gauge(g,v[:3],v[3],v[5:8],r))
        if t==1:v[8]=F2[-1,8]/two.UNIT
        return wave_at(x,T,v)
    def white(q):
        T=parent.physics(K,tk,den,c,cn,q,0.)@(B.astype(float)/two.prior.prev.UNIT)
        return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    site=parent.core.parent.points
    q=np.unique(np.vstack([site((53,59),.417),site((47,53),.671),*(np.asarray(g['q']) for g in guards)]),axis=0)
    qe=np.unique(np.vstack([q,site((67,71),.53),site((59,67),.845)]),axis=0)
    white0=white(q);white1=white(qe)
    nodes=np.unique(np.r_[0.,.66,.75,np.linspace(.78,1.,31),tk[345::4],.96651786,1.])
    laws=[];proof=[];events=[];trust=(.015,.045,.12)
    for i in range(2+len(trust)):laws.append([]);proof.append([]);events.append([])
    for t in nodes:
        Q,W=(qe,white1) if t>=.965 else (q,white0)
        _,T=world(Q,t);T=W@T
        low,high=two.prior.endspectrum(T);s=max(1.,np.sqrt(2/(low.min()+high.max())))
        models=[I,s*s*I];notes=[[],[]]
        for tr in trust:
            if t>.66:
                P,history=fit(T,tr)
            else:P,history=I,[]
            models.append(P);notes.append(history)
        for j,P in enumerate(models):
            Z,cert=realize(P if t>.66 else I);laws[j].append(Z);proof[j].append(cert);events[j].append(notes[j])
    laws=np.array(laws);certs=np.array(proof,dtype=np.int64)
    for j in (2,3,4):
        matrices=(laws[j]/UNIT)@(laws[j]/UNIT).swapaxes(1,2)
        half=[realize((M+I)*.5) for M in matrices]
        laws=np.concatenate((laws,np.array([[x[0] for x in half]])))
        certs=np.concatenate((certs,np.array([[x[1] for x in half]],dtype=np.int64)))
    D=dict(finished=False,source=RUN,source_sha=HASH,actual_parent_trial=CHOICE,static_reference=two.prior.REF,
           old_harmonic_prices=data['marked_periods_and_area'],reference_area_periods=data['reference_area_periods'],training=events,
           radius=[(cap/10).numerator,(cap/10).denominator])
    np.savez_compressed(out/PAR,source=RUN,sha256=HASH,choice=CHOICE,denominator=UNIT,nodes=nodes,
                        positive_triangular_controls=laws,rolling_eigenvalue_bounds=certs)
    ends=[terminal(K,den,cap,c,guards,A[-1],F1[-1],F2[-1],law[-1],data['ends'][CHOICE]) for law in laws]
    D['endpoints']=ends
    mats=(laws/UNIT)@(laws/UNIT).swapaxes(-1,-2)
    qf=np.unique(np.vstack([qe,site((71,79),.193),site((43,51),.629)]),axis=0);W=white(qf)
    ts=np.unique(np.r_[tk,ft,st,nodes,(tk[1:]+tk[:-1])/2,(np.arange(179)+.61)/179,(np.arange(149)+.381)/149])
    low=np.full(len(laws),np.inf);high=np.full(len(laws),-np.inf);loc=np.zeros((len(laws),2,3))
    def save():(out/OUT).write_text(json.dumps(D))
    for i,t in enumerate(ts):
        _,Y=world(qf,t);T=W@Y;k,h=parent.at(t,nodes)
        for j,M in enumerate(mats):
            P=(1-h)*M[k]+h*M[k+1]
            G=(T@P)@T.swapaxes(1,2);tr=G[:,0,0]+G[:,1,1];d=np.hypot(G[:,0,0]-G[:,1,1],2*G[:,0,1])
            m=(tr-d)*.5;v=(tr+d)*.5;a=np.argmin(m);b=np.argmax(v)
            if m[a]<low[j]:low[j]=m[a];loc[j,0]=[t,*qf[a]]
            if v[b]>high[j]:high[j]=v[b];loc[j,1]=[t,*qf[b]]
        if (i+1)%140==0:D.update(priced=i+1,lower=low.tolist(),upper=high.tolist());save()
    peak=np.maximum(1-low,high-1);centered=(high-low)/(high+low)
    valid=[j for j in range(2,len(laws)) if ends[j]['valid'] and peak[j]<min(peak[0],peak[1])-1.e-7]
    win=min(valid,key=lambda j:peak[j],default=None)
    sh=(37,41);q0=site(sh,.417);ref=D['reference_area_periods'];H0=np.array(ref[1:]).reshape(2,2)
    hc=np.linalg.inv(np.linalg.cholesky(H0));harm={};summ={}
    for j in sorted({0,1,*([win] if win is not None else [])}):
        hist=[]
        for t in np.unique(np.r_[nodes,tk[::16],1.]):
            _,T=world(q0,t);k,h=parent.at(t,nodes);P=(1-h)*mats[j,k]+h*mats[j,k+1]
            S=parent.PeriodicForms((T@np.linalg.cholesky(P)).reshape(*sh,2,3))
            ev=np.linalg.eigvalsh((hc@S.H)@hc.T)
            hist.append([float(t),float(S.area),float(ev[0]),float(ev[1]),*S.H.ravel().tolist()])
        harm[j]=hist;summ[j]=[max(abs(np.log(z[1]/ref[0])) for z in hist),max(max(abs(np.log(v)) for v in z[2:4]) for z in hist)]
    Z0=parent.physics(K,tk,den,c,cn,qf,0.);_,ZT=world(qf,1.)
    strict={}
    for j in sorted({0,*([win] if win is not None else [])}):
        E=ZT@(laws[j,-1]/UNIT)
        strict[j]=directed.certify(parent,two.prior,K,den,qf,Z0,E,A[-1],B,F1[-1],F2[-1],c,laws[j,-1],UNIT)
        print('directed incompatibility of pure terminal scaling and fixed material conformal changes',j,strict[j],flush=True)
    D['terminal_directional_certificates']=strict
    D.update(finished=True,selected=win,grid=[len(ts),len(qf)],lower=low.tolist(),upper=high.tolist(),
             best_global_scale_peaks=centered.tolist(),worst=loc.tolist(),harmonic_sections=harm,max_log_area_and_period_errors=summ);save()
    for j in sorted({0,1,*([win] if win is not None else [])}):
        print('full spatial tensor after both physical ridges',j,D['grid'],low[j],high[j],loc[j],centered[j],summ[j],[(s,n/d) for s,n,d in ends[j]['signed']],flush=True)


if __name__=='__main__':main()
