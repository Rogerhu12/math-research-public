"""Continue the actual paid waist in physical arclength; retain its independent spatial frame, two-jets and comparison grid."""
import argparse,json
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import PchipInterpolator
from bbc97128_crossed_cap_body import current,CurvedRaw,REF,sha
from bbc97128_smooth_waist_metric import Smooth
from bbc97128_hopf_development import angular

PAID='f8e27340c26a7b3bccb4cd8bdd229efcd7e405a25775f8b77118ea3ecdf8f8f9'
CUT=.15
def run(raw,profile,N,dsmax,cut):
    c=np.array([float(Q(v)) for v in raw.recipe['radius_coefficients']]);c[0]=raw.waist.r
    th=np.linspace(0.,2*np.pi,16385);k=np.arange(1,len(c))
    vv=th+(c[1:]/(2*k*c[0]))@np.sin(2*k[:,None]*th)
    v=2*np.pi*np.arange(N)/N;th=PchipInterpolator(vv,th)(v)
    curve,_,curv=raw.waist.world(th);X=np.vstack((v*0,curve[0]));E=np.vstack((1+0*v,0*v,0*v))
    T=np.vstack((0*v,curve[1]/np.linalg.norm(curve[1],axis=0)));normal=np.cross(E.T,T.T).T
    state=np.vstack((X,E,T,normal,0*v,curv));freq=np.arange(N//2+1);fft=1j*freq;fft[freq>N//3]=0.
    def der(z):return np.fft.irfft(np.fft.rfft(z,axis=-1)*fft,n=N,axis=-1)
    val=np.polynomial.polynomial.polyval
    def geom(s):
        q=s/profile.S;r=val(q,profile.coeff);return r,val(q,profile.dc),-val(q,profile.dd)/r
    def rhs(s,x):
        r,p,K=geom(s);E,T,n=x[3:6],x[6:9],x[9:12];b,c=x[12:]
        if np.min(c)<.09:raise ArithmeticError('actual CK encountered a nearly characteristic latitude')
        a=(K+b*b)/c
        return np.vstack((E,a*n,b*n,-a*E-b*T,(der(a)-2*p*b)/r,(der(b)+p*(a-c))/r))
    def read(s,x):
        r,p,K=geom(s);X,E,T,n=[x[j:j+3].T for j in [0,3,6,9]]
        b,c=x[12:];a=(K+b*b)/c;F=np.stack((E,T,n),axis=2);U=angular(X);U2=angular(X,2);EU=angular(E)
        jets=np.stack((X,E,U,a[:,None]*n,EU,U2))
        targets=[r*T,p*T+r*b[:,None]*n,-r*p*E+r*r*c[:,None]*n]
        defect=[float(np.max(np.linalg.norm(A-B,axis=1))) for A,B in zip([U,EU,U2],targets)]
        G=(U*U).sum(1)/r**2-1;B=(E*U).sum(1)/r;A=(E*E).sum(1)-1
        spec=abs((A+G)/2)+np.hypot((A-G)/2,B)
        h=(a+c)/2;peak=np.max(abs(h)+np.sqrt(np.maximum(0.,h*h-K)))
        d=dict(tangent_twojet=defect,Gram=float(spec.max()),II_curvature_peak=float(peak),latitude_curvature_min=float(c.min()),
               frame_orthogonality=float(np.max(abs(F.transpose(0,2,1)@F-np.eye(3)))))
        return dict(X=X,F=F,II=np.stack((a,b,c)),jets=jets),d
    times=np.linspace(0.,cut,33);S=np.array([profile.arc.at(t) for t in times]);s=0.;checks=[];last=None
    for t,stop in zip(times,S):
        steps=max(1,int(np.ceil((stop-s)/dsmax)));dt=(stop-s)/steps
        for j in range(steps):
            k1=rhs(s,state);k2=rhs(s+dt/2,state+dt*k1/2);k3=rhs(s+dt/2,state+dt*k2/2);k4=rhs(s+dt,state+dt*k3)
            state+=dt*(k1+2*k2+2*k3+k4)/6;s+=dt
        s=stop;last,d=read(s,state);checks.append(dict(t=float(t),**d))
    return last,dict(material_angles=N,max_arclength_step=dsmax,maximum_core_Gram=max(d['Gram'] for d in checks),
                     maximum_core_principal_curvature=max(d['II_curvature_peak'] for d in checks),
                     maximum_core_twojet=np.max(np.array([d['tangent_twojet'] for d in checks]),axis=0).tolist(),
                     terminal=checks[-1],physical_length=S[-1])
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ref');p.add_argument('world');p.add_argument('out');a=p.parse_args()
    if sha(a.ref)!=REF or sha(a.world)!=PAID:raise ValueError('incorrect true paid surface')
    ref=CurvedRaw(a.ref);raw=current(a.world,ref);metric=Smooth(ref,512)
    attempts=[]
    for cut in [CUT,.125,.1,0.]:
        try:
            lo,l=run(raw,metric,512,.00014,cut);hi,h=run(raw,metric,1024,.00007,cut)
            attempts.append(dict(cut=cut,maximum_core_Gram=h['maximum_core_Gram'],peak=h['maximum_core_principal_curvature']))
            if h['maximum_core_Gram']<.003 and h['maximum_core_principal_curvature']<4.5:break
        except ArithmeticError as e:
            attempts.append(dict(cut=cut,error=str(e)))
    else:raise ArithmeticError('no usable physical waist checkpoint')
    diff=dict(world_jets=np.max(abs(lo['jets']-hi['jets'][:,::2]),axis=(1,2)).tolist(),II=np.max(abs(lo['II']-hi['II'][:,::2]),axis=1).tolist(),
              frame=float(np.max(abs(lo['F']-hi['F'][::2]))))
    np.savez_compressed(a.out,**hi,cut=cut,s=h['physical_length'],core_gram=h['maximum_core_Gram'],core_peak=h['maximum_core_principal_curvature'],
                        source=PAID,reference=REF)
    print(json.dumps(dict(actual_cut=cut,attempts=attempts,physical_paid_core_low=l,physical_paid_core_high=h,independent_endpoint_difference=diff,anchor_sha=sha(a.out))),flush=True)
if __name__=='__main__':main()
