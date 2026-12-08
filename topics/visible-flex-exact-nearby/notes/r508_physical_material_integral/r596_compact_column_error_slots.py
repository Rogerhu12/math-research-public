"""Separate the interval error of the retained compact control into its three physical test slots."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from material_terminal_moments import Bank


def run(root):
    notes=Path(__file__).resolve().parents[1]
    path=notes/'2026-12-07-e68bc6c3-R577-interior-shell-response.py'
    env=dict(__file__=str(path));argv=sys.argv[:];sys.argv=[str(path),str(root),'models']
    try:exec(compile(path.read_text().split('def prepare():')[0],str(path),'exec'),env)
    finally:sys.argv=argv
    shape=env['Bump']();lower,upper=env['lower'],env['upper']
    A=env['held'][:4];i=np.arange(4);T=-A*(3*i)
    rA=np.sqrt(A[0]**2+np.sum(A[1:]**2)/2)*(1+4e-14)
    rT=np.sqrt(np.sum(T**2)/2)*(1+4e-14)
    bank=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    mesh=next(root.rglob('nodes.npy'))
    if hashlib.sha256(mesh.read_bytes()).hexdigest()!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff':raise ValueError('mesh')
    nodes=np.load(mesh);first=np.searchsorted(nodes,lower,'right')-1;end=np.searchsorted(nodes,upper)
    starts=np.array(bank.starts)
    edges=np.unique(np.r_[lower,upper,nodes[(nodes>lower)&(nodes<upper)],starts[(starts>lower)&(starts<upper)],
                          np.linspace(lower,upper,1+int(np.ceil((upper-lower)*2**19)))])
    l,r=edges[:-1],edges[1:]
    fp,pp=shape.models(l,r)
    e0,e1=[np.asarray(v.e[:,0,0]) for v in (fp,pp)]
    d0,d1=[(np.sum(abs(np.stack(v.c)[:,:,0,0]),axis=0)+e)*(1+2e-13)+1e-143 for v,e in ((fp,e0),(pp,e1))]
    ix=np.searchsorted(nodes,l,'right')-1-first;bi=np.searchsorted(starts,l,'right')-1
    length=(r-l)*(1+3e-14)
    j=np.arange(355);plus=j[:,None]+i;minus=abs(j[:,None]-i);sg=np.sign(i-j[:,None])
    profile=np.zeros((end-first,3,355));whole=np.zeros((end-first,3));summed={}
    for k in np.unique(bi):
        take=bi==k;a,b,*eps=bank.rows[k][0]
        if np.max(r[take])>b or np.any(r[take]>nodes[first+ix[take]+1]):raise ValueError('overlap')
        data=bank.data(k)
        def mixed(channel,v,odd=False,difference=False):
            a=data[:,channel,plus];b=data[:,channel,minus]
            if odd:b=b*sg
            val=(a-b if difference else a+b)/2
            def act(row):return np.sum(row*v,axis=2)
            return act(val),np.sum((abs(a)+abs(b))*abs(v)/2,axis=2)
        def coeff(row,extra=None,sign=1):
            v,absScale=row
            if extra is not None:v=extra+sign*v;absScale=absScale+abs(extra)
            return np.sum(abs(v)+3e-14*absScale,axis=0)*(1+1e-12)+1e-145
        p1=coeff(mixed(0,A),data[:,4,:355],-1);p0=coeff(mixed(1,T,True))
        a1=coeff(mixed(1,A,True,True));a0=coeff(mixed(2,T,False,True))
        v1=np.sum(abs(data[:,6,:355]),axis=0)*(1+2e-13)+1e-145
        v0=coeff(mixed(3,A),data[:,5,:355],-1)
        b1=np.stack([p1,a1,v1]);b0=np.stack([p0,a0,v0])
        ee=np.asarray(eps)
        # Arbitrary-angle multiplier error, before applying any positive weights.
        ek1=np.array([ee[4]+rA*ee[0],rA*ee[1],ee[6]])* (1+3e-13)
        ek0=np.array([rT*ee[1],rT*ee[2],ee[5]+rA*ee[3]])* (1+3e-13)
        err=e1[take,None,None]*b1[None]+e0[take,None,None]*b0[None]
        floor=d1[take,None]*ek1[None]+d0[take,None]*ek0[None]
        np.add.at(profile,ix[take],length[take,None,None]*err**2)
        np.add.at(whole,ix[take],length[take,None]*floor**2)
    profile=profile*(1+3e-10)+1e-145;whole=whole*(1+3e-10)+1e-145
    m=np.where(j,.5,1.)
    for lo,hi in ((0,354),(47,354),(129,256),(257,354),(300,354),(333,354)):
        k=slice(lo,hi+1)
        summed[str(lo)+'..'+str(hi)]=(np.sqrt(np.sum(profile[:,:,k]/m[k],axis=(0,2)))*(1+1e-9)).tolist()
    out=root/'compact-error-by-slot.npz'
    np.savez(out,nodes=nodes[first:end+1],first=first,end=end,order=j,
             kind=np.array(['radial derivative','angular derivative','value']),profile2=profile,coefficient2=whole)
    print('COMPACT_SOURCE_ERROR_SLOTS',json.dumps(dict(first=int(first),end=int(end),slices=len(l),
          coefficientL2=(np.sqrt(np.sum(whole,axis=0))*(1+1e-9)).tolist(),profileL2=summed,
          sha=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)


if __name__=='__main__':run(Path(sys.argv[1]))
