"""Test a longer genuine core; its actual one-sided mean-curvature derivative is included in any exterior continuation."""
import argparse,json
import numpy as np
from scipy.optimize import least_squares
from bbc97128_anchor_cauchy import run,PAID
from bbc97128_anchor_transfer import WithTransfer,exterior
from bbc97128_anchor_solve import report
from bbc97128_crossed_cap_body import current,CurvedRaw,REF,sha
from bbc97128_hopf_world_input import source
from bbc97128_hopf_development import angular
from bbc97128_hopf_solve import fixed
from bbc97128_smooth_waist_metric import Smooth

def slope(g,s,II):
    a,b,c=II;v=np.polynomial.polynomial.polyval;q=s/g.S
    r=v(q,g.coeff);p=v(q,g.dc);pp=v(q,g.dd);ppp=v(q,np.arange(1,len(g.dd))*g.dd[1:]/g.S)
    Ks=-ppp/r+pp*p/r**2;cs=(angular(b)+p*(a-c))/r;bs=(angular(a)-2*p*b)/r
    return .5*r*(cs+(Ks+2*b*bs-a*cs)/c)
def source_with_slope(raw,ref,anchor,Nr,N):
    d=exterior(source(raw,ref,Nr,N),anchor,N);n=len(anchor['X']);hy=anchor['Hy'][::n//N]
    y=d['y'];x=y/y[-1];h=d['H'];rad=.09
    # Replace the reference derivative in a short taper, leaving the end data and outer shape intact.
    w=np.linalg.solve(np.stack([y[:3]**j for j in range(3)]),[0.,1.,0.])
    bump=y*np.exp(-(y/rad)**2)*(1-x)**2
    h+=bump[:,None]*((hy-w@h[:3])/(w@bump[:3]))[None,:];d['expected_one_sided_Hy']=hy
    return d,w
class WithSlope(WithTransfer):
    def slope_rows(self,x,jac=False):
        i=self.active;u=self.data['u_slope'];scale=.075
        if not jac:return scale*(u@self.fields(x)[0][:3,i]-self.data['expected_one_sided_Hy'][i])
        out=np.zeros((len(i),self.n))
        for k,cs,sn,A,B,C in self.terms:out[:,k]=scale*cs[i,None]*(u@A[:3])[None,:]
        return out
    def residual(self,x,jac=False):
        v=super().residual(x,jac);j=self.slope_rows(x,jac)
        return np.vstack((v,j)) if jac else np.r_[v,j]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ref');p.add_argument('world');p.add_argument('prefix');z=p.parse_args()
    if sha(z.ref)!=REF or sha(z.world)!=PAID:raise ValueError('incorrect original world')
    ref=CurvedRaw(z.ref);raw=current(z.world,ref);g=Smooth(ref,512);cut=.2
    try:
        lo,L=run(raw,g,512,.00014,cut);hi,H=run(raw,g,1024,.00007,cut)
    except ArithmeticError as e:
        print(json.dumps(dict(cut=cut,stop=str(e))),flush=True);return
    s=H['physical_length'];hy=slope(g,s,hi['II']);hlo=slope(g,s,lo['II'])
    anchor=dict(**hi,Hy=hy,cut=cut,core_gram=H['maximum_core_Gram'],core_peak=H['maximum_core_principal_curvature'])
    np.savez_compressed(z.prefix+'-core.npz',**anchor,s=s,source=PAID)
    cert=dict(cut=cut,low=L,high=H,max_six_differences=np.max(abs(lo['jets']-hi['jets'][:,::2]),axis=(1,2)).tolist(),
              maximum_one_sided_Hy_abs=float(max(abs(hy))),maximum_Hy_grid_difference=float(max(abs(hlo-hy[::2]))))
    print(json.dumps(dict(actual_core=cert)),flush=True)
    if H['maximum_core_Gram']>.003 or H['maximum_core_principal_curvature']>4.5 or cert['maximum_Hy_grid_difference']>1.:return
    d,w=source_with_slope(raw,ref,anchor,120,256);d['u_slope']=w;m=WithSlope(d,18,14);x=np.zeros(m.n)
    je=report(d,*m.fields(x),anchor);fit=least_squares(m.residual,x,jac=lambda x:m.residual(x,True),x_scale='jac',max_nfev=18)
    f=m.fields(fit.x);C=np.fft.rfft(f[0],axis=1).real/256;C[:,1::2]=0;C[:,-1]=0
    state=dict(t=d['t'],Hcos=C);np.savez_compressed(z.prefix+'-field.npz',**state,source=PAID,cut=cut)
    print(json.dumps(dict(initial=je,fit=report(d,*f,anchor),slope_residual=float(max(abs(m.slope_rows(fit.x)))/.075),evaluations=fit.nfev)),flush=True)
    d2,w2=source_with_slope(raw,ref,anchor,240,512);F=fixed(d2,state,True)
    print(json.dumps(dict(fixed_full_tail=report(d2,*F[:3],anchor),fine_Hy_difference=float(max(abs(w2@F[0][:3]-d2['expected_one_sided_Hy']))),
                          fine_moments=F[3])),flush=True)
if __name__=='__main__':main()
