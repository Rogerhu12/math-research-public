"""Numerical continuation from the explicitly swept circular waist. Preserve every reached front, including K=0, and compare true single-position jets between independent resolutions."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.special import betainc
from numpy.polynomial.legendre import leggauss
from r940_build_a_stronger_finite_saddle_and_two_whole_common_length_convex_elliptic_meridians import develop
from r940_advance_the_broader_closed_analytic_waists_with_one_resolved_frame_band_and_the_actual_characteristic_speed import jets
def profile(t):
    v=betainc(55,5,np.sin(t)**2);x=np.arcsin(np.clip(abs(np.cos(t)),0,1));q=np.clip((x-.205)/.04,0,1)
    return 1+(v-1)*q**4*(35-84*q+70*q*q-20*q**3)
def parameters():
    g,w=leggauss(48);a=b=P=0.
    for l,u in [(0,np.pi/2-.245),(np.pi/2-.245,np.pi/2-.205),(np.pi/2-.205,np.pi/2)]:
        t=l+(u-l)*(1+g)/2;v=profile(t)*w*(u-l)/2;a+=v@np.sin(t);b+=v@np.cos(t);P+=v.sum()
    d=.8845/(a-b);return d,.315+d*a,.315+d*b,.315*np.pi/2+d*P
def initial(n):
    d,A,B,P=parameters();t=np.arange(n)*2*np.pi/n;cs=np.cos(t);ss=np.sin(t);rho=.315+d*profile(t);O=np.zeros(n)
    T=np.stack((-ss,cs,O),1);N=np.stack((cs,ss,O),1);V=np.zeros_like(T);V[:,2]=1
    def prim(v):
        f=np.fft.rfft(v,axis=0);f[0]=0;f[-1]=0;f[1:]/=(1j*np.arange(1,len(f)))[:,None];return np.fft.irfft(f,n=n,axis=0)
    X=prim(rho[:,None]*T);z=prim(rho[:,None])[:,0];ar=rho.mean()*t+z-z[0]
    return X,T,V,N,1/rho,rho,ar,2*np.pi*rho.mean()
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);e=.32;mu=.52;p=6;d,A,B,quarter=parameters();obj=[];prior={};members=[]
    for n in c['angles']:
        def save(z,Y,J,stats):
            K=mu*((z/e)**p-1);F=jets(Y,K);key=round(z,10);w=initial(n);ds=w[5];measured_rho=.315+d;rot_c=np.array([0.,B-measured_rho,0.]);tt=np.arange(n)*2*np.pi/n
            mark=(abs(tt-np.pi/2)<.205-.018);dR=np.linalg.norm(F[0][:,:2]-rot_c[None,:2],axis=1)-measured_rho*J[0]
            rec=dict(n=n,z=z,K=K,statistics=stats,initial_D_axes=[A,B],quarter=quarter,weak_meridian_ring_radius_drift=float(abs(dR[mark]).max()) if z<=.0021 else None)
            if key in prior:rec['six_position_jet_difference']=np.max(np.linalg.norm(F[:,::n//prior[key].shape[1]]-prior[key],axis=2),axis=1).tolist()
            prior[key]=F.copy()
            name=f'actual-swept-beta-front-{n}-{z:.10f}.npz';fn=out/name;np.savez_compressed(fn,world=Y,J=J,depth=z,K=K,profile=[55,5,.315,.205,.04,d,.32,.52,6],six=F,waist=X0);rec['member']=hashlib.sha256(fn.read_bytes()).hexdigest();members.append([name,rec['member']]);obj.append(rec)
            print(json.dumps(rec),flush=True);(out/'swept-beta-position-and-true-front-comparisons.json').write_text(json.dumps(dict(rows=obj,members=members),allow_nan=False))
        X0=initial(n)[0];L=(1+c['positive_endpoint']/mu)**(1/p)
        cuts=[.002,.12,.24,e,e*L]
        opt=dict(cfl=c['cfl'],fraction=c['fraction'],checkpoints=cuts,capture=save)
        rep,Y,J=develop(n,e,mu,L,p,initial=initial,controlled=opt);print(json.dumps(dict(n=n,complete=rep['complete'],last_z=rep['last'].get('z'),steps=rep['steps'],reason=rep['reason'])),flush=True)
if __name__=='__main__':main()
