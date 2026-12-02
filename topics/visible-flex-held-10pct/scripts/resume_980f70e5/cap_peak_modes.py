"""Locate sampled source Gram peaks and resolve the signed angular spectrum at an actual material point of a physical cap."""
import argparse, hashlib, json, math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from affine_macro_cartan import field_data, fl
from affine_macro_model import SUPPORT
from smallcut_c2_representative import SharedJetQuintic

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','field','geometry','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--cert',type=Path);p.add_argument('--angles',type=int,default=1024)
    p.add_argument('--sub',type=int,default=8);p.add_argument('--left',type=float,default=.018)
    a=p.parse_args();meta=json.loads(a.cap.with_suffix('.json').read_bytes());assert sha(a.cap)==meta['arrays'] and sha(a.field)==meta['field'] and sha(a.geometry)==meta['geometry']
    fd,_,controls,_,_,_,_=field_data(a.field,a.geometry);assert fd['geometry'].item()==meta['fixed_metric']
    with np.load(a.cap) as z:k=z['knots'];J=z['jets'];od=z['odd'];ev=z['even']
    N=a.angles;R=k[-1];no=len(od);assert N>4*max(max(od),max(ev)) and N%4==0 and a.sub>0
    reps=SharedJetQuintic(k,J)
    rr=np.unique(np.r_[a.left,((k[:-1,None]+np.diff(k)[:,None]*np.arange(a.sub)/a.sub).ravel()),R])
    rr=rr[rr>=a.left];assert rr[0]==a.left
    groups=[(a.left,.07),(.07,.15),(.15,.22),(.22,.255),(.255,.275),(.275,.29),(.29,R)]
    groups=[(max(l,a.left),min(h,R)) for l,h in groups if max(l,a.left)<min(h,R)]
    bests=[(-1,None,None) for _ in groups]
    def slope(r):
        q=(r/R)**2;w0=float(fl.K)*r*(1-2*q/3+q*q/5);w=w0.copy()
        for (kind,a0,b0),coef in zip(SUPPORT,controls,strict=True):
            t=np.clip((r-float(a0))/float(b0-a0),0,1);val=float(coef)*(4*t*(1-t))**3
            if kind=='relative':w-=w0*val
            else:w+=val
        return w
    def coefficients(r,d):
        v=np.asarray(reps(r,d),dtype=float);out=np.zeros((N//2+1,len(r),3),complex)
        out[od,:,0]=v[:no]/2;out[od,:,1]=-.5j*v[no:2*no]
        out[0,:,2]=v[2*no];out[ev,:,2]=v[2*no+1:]/2
        return out
    def grads(r,theta=None):
        rc=coefficients(r,1);tc=coefficients(r,0)*(1j*np.arange(N//2+1)[:,None,None])
        if theta is None:
            ar=np.fft.irfft(rc,n=N,axis=0)*N;at=np.fft.irfft(tc,n=N,axis=0)*N
        else:
            e=np.exp(1j*theta*np.arange(N//2+1));e[1:-1]*=2
            ar=np.einsum('m,mrc->rc',e,rc).real[None];at=np.einsum('m,mrc->rc',e,tc).real[None]
        return ar/np.sqrt(1+slope(r)**2)[None,:,None],at/r[None,:,None]
    def components(r,theta=None):
        u,v=grads(r,theta);return np.stack(((u*u).sum(-1)-1,(u*v).sum(-1),(v*v).sum(-1)-1),axis=-1)
    def op(c):
        x,y,z=np.moveaxis(c,-1,0);return abs((x+z)/2)+np.hypot((x-z)/2,y)
    for i in range(0,len(rr),16):
        rb=rr[i:i+16];norm=op(components(rb))[:N//4+1]
        for g,(l,h) in enumerate(groups):
            choose=np.flatnonzero((rb>=l)&(rb<=h))
            if not len(choose):continue
            sub=norm[:,choose];j,x=np.unravel_index(sub.argmax(),sub.shape)
            if sub[j,x]>bests[g][0]:bests[g]=(float(sub[j,x]),float(rb[choose[x]]),float(j*2*np.pi/N))
    if not all(v[0]>=0 for v in bests):raise ValueError('No sampled radius inside a named group')
    def candidate(raw,limits):
        l,h=limits;val,r,th=raw
        j=min(len(k)-2,max(0,np.searchsorted(k,r,side='right')-1))
        radial=(max(l,k[max(0,j-1)]),min(h,k[min(len(k)-1,j+2)]))
        angular=(max(0,th-3*np.pi/N),min(np.pi/2,th+3*np.pi/N))
        def objective(z):
            x=radial[0]+z[0]*(radial[1]-radial[0]);t=angular[0]+z[1]*(angular[1]-angular[0])
            return -float(op(components(np.array([x]),t))[0,0])*1e9
        st=np.array([(r-radial[0])/(radial[1]-radial[0]),(th-angular[0])/(angular[1]-angular[0])])
        sol=minimize(objective,st,method='Nelder-Mead',bounds=[(0,1),(0,1)],options={'xatol':2e-8,'fatol':1e-9,'maxiter':120})
        if -sol.fun*1e-9>val:
            val=-sol.fun*1e-9;r=radial[0]+sol.x[0]*(radial[1]-radial[0]);th=angular[0]+sol.x[1]*(angular[1]-angular[0])
        c=components(np.array([r]),th)[0,0];e,v=np.linalg.eigh([[c[0],c[1]],[c[1],c[2]]]);j=np.argmax(abs(e));vec=v[:,j];sgn=np.sign(e[j])
        circle=components(np.array([r]))[:,0];signed=sgn*(vec[0]**2*circle[:,0]+2*vec[0]*vec[1]*circle[:,1]+vec[1]**2*circle[:,2]);cc=np.fft.rfft(signed)/N
        contrib=(cc*np.exp(1j*np.arange(len(cc))*th)).real;contrib[1:-1]*=2
        order=np.argsort(-abs(contrib))[:12];return dict(radius=float(r),theta_over_pi=float(th/np.pi),sampled_peak=float(abs(e[j])),
          projected_eigenvector=list(map(float,vec)),eigenvalue=float(e[j]),frozen_ray_modes=[(int(i),float(contrib[i])) for i in order],
          mode_sum_readback=float(sum(contrib)),max_fft_tail=float(np.max(abs(cc[2*max(max(od),max(ev))+1:]))))
    data=dict(source=sha(Path(__file__)),cap=sha(a.cap),field=sha(a.field),geometry=sha(a.geometry),metric=meta['fixed_metric'],
              interpretation='Sample and locally optimized fixed-point strains. Fourier contribution is to the signed strain along the selected eigenvector held fixed on that circle.',
              radial_subdivisions=a.sub,angles=N,bands=[dict(interval=[l,h],**candidate(raw,(l,h))) for raw,(l,h) in zip(bests,groups)])
    if a.cert:
        cert=json.loads(a.cert.read_bytes());assert cert['cap']==sha(a.cap);i,j,d=cert['worst']
        data['signed_bernstein_worst']=dict(certificate=sha(a.cert),span_index=int(i),radial_span=list(map(float,k[i:i+2])),quarter_box_index=int(j),depth=int(d),signed_global_upper=cert['whole_continuous_cap_metric'])
    a.out.write_text(json.dumps(data,indent=2)+'\n');print([(x['radius'],x['theta_over_pi'],x['sampled_peak']) for x in data['bands']])

if __name__=='__main__':main()
