"""Audit the paid R1797 candidate coefficients without performing any fit."""
import hashlib, importlib.util, json, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1])
assert hashlib.sha256((root/'four.cpp').read_bytes()).hexdigest()=='e7910b1100c7f8f0dcf1ec8d7df6eb8d1bb72a7a54034eb4d86af2ac9bb940ab'
spec=importlib.util.spec_from_file_location('cap',root/'oblique_cap.py')
cap=importlib.util.module_from_spec(spec);spec.loader.exec_module(cap)
old_evaluate,old_inverse=cap.evaluate,cap.inverse
def spectrum(a,q,order=0):
    n=len(a);k=np.fft.fftfreq(n,1/n);v=np.fft.fft(a.reshape(n,-1),axis=0)/n
    return ((np.exp(1j*np.outer(q,k))*(1j*k)**order)@v).real.reshape((len(q),)+a.shape[1:])
def inverse(sig,targets):
    n=len(sig);base=np.arange(n)*cap.TAU/n;corr=sig-base
    q=old_inverse(sig,targets)
    for _ in range(4):
        q-=(q+spectrum(corr,q)-targets)/(1+spectrum(corr,q,1))
    return q
data=np.load(root/'oblique_cap.npz',allow_pickle=False)
rows=[];probes=np.array([.05,1.,3.,5.,5.7,5.85])
for mode in ['original','fourier_newton']:
    cap.evaluate=old_evaluate if mode=='original' else spectrum
    cap.inverse=old_inverse if mode=='original' else inverse
    for n in [96,192,384]:
        eps=1e-5;ys=np.array([[y-eps,y,y+eps] for y in probes]).ravel()
        refs=cap.normalized(ys,n,0.,4*n)
        for t in [0.,.5,1.]:
            rec=cap.normalized(ys,n,t,4*n)
            C=np.zeros((12,43)) if t==0 else data['C_'+str(t)+'_2']
            basis=cap.angular(n,6);vals=[]
            for y,d,r in zip(ys,rec,refs):
                d['v']=r['v'];d['vy']=r['vy']
                ii,B,D=cap.radial(y,9,36);cc=C[ii:ii+4]
                vals.append(cap.shape(d,basis,(B*cc).sum(0)[:36],(D*cc).sum(0)[:36],False))
            for j,y in enumerate(probes):
                lo,mid,hi=3*j,3*j+1,3*j+2
                P,U,T,_=vals[mid];d=rec[mid]
                dp=(vals[hi][0]-vals[lo][0])/(2*eps)
                dc=(rec[hi]['center']-rec[lo]['center'])/(2*eps)
                dh=(refs[hi]['v']-refs[lo]['v'])/(2*eps)
                V=U+d['cy'];perp=V-cap.dot(V,T)[:,None]*T
                row=dict(mode=mode,n=n,t=t,y=y,
                         shape_y_abs=float(cap.norm(dp-U).max()),
                         center_y_abs=float(cap.norm(dc-d['cy'])),
                         mean_length_y_abs=float(abs(dh-d['vy'])),
                         angular_row_abs=float(cap.norm(cap.derivative(P)-d['v']*T).max()/d['v']),
                         unposed_perp_min=float(cap.norm(perp).min()),
                         unposed_tangent_angle_min=float(np.min(cap.norm(perp)/np.maximum(cap.norm(V),1e-30))))
                rows.append(row)
                print('AUDIT_RETURN',json.dumps(row,allow_nan=False),flush=True)
Path('oblique_audit.json').write_text(json.dumps(rows,allow_nan=False)+'\n')
