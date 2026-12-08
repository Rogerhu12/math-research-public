"""Use all stored signed sidebands to bound the dual residual of two trial groups."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import math
import sys

import numpy as np
from matched_compact_condensation import cells, load_zip
from matched_mean_signed_probes import trial_mesh
from matched_probe_dual_energies import load_trials, rule


def rational_bounds(matrix):
    # Strict Sylvester comparisons on the symmetric part of the binary data.
    n=len(matrix)
    a=[[(Q(float(matrix[i,j]))+Q(float(matrix[j,i])))/2 for j in range(n)] for i in range(n)]
    def ok(t,sign):
        b=[[sign*(a[i][j]-(t if i==j else 0)) for j in range(n)] for i in range(n)]
        for k in range(n):
            piv=b[k][k]
            if piv<=0:return False
            for i in range(k+1,n):
                for j in range(i,n):
                    b[j][i]-=b[j][k]*b[i][k]/piv
        return True
    val=np.linalg.eigvalsh(matrix)
    lo=Q(math.floor(val[0]*1e9)-1,10**9)
    hi=Q(math.ceil(val[-1]*1e9)+1,10**9)
    if not ok(lo,1) or not ok(hi,-1):raise ValueError('exact seven-column inertia')
    return float(lo)-1e-13,float(hi)+1e-13


def far_energy(bank,runs,ii,x0,dx,h,modes,trial,norm):
    x,w,bs,ds=rule()
    knots=np.array([-1,-.75,-.5,0,.5,.75,1])
    total=np.zeros((7,7))
    budget=0.;path0=None
    cut=np.r_[0,np.flatnonzero(np.diff(ii))+1,len(ii)]
    if len(cut)!=len(runs)+1:raise ValueError('incomplete incident panels')
    for r,(file,offset,*_) in enumerate(runs):
        if file!=path0:
            payload={k:cs for k,a,b,eps,cs in cells(load_zip(bank/file))}
            path0=file
        cs=payload[offset]
        size=max(map(len,cs));coef=np.zeros((size,4,4))
        for k,z in enumerate(cs):coef[:len(z),k//4,k%4]=z
        center=int(modes[3]);n=np.arange(center-size-2,center+size+3)
        n=n[abs(n-center)>12]
        if len(n)==0:continue
        dsig=np.sign(n[:,None]-modes);freq=abs(n[:,None]-modes)
        alive=freq<size
        idx=np.minimum(freq,size-1)
        nscale=np.hypot(1,3.*n)[:,None]
        nf=(3*n[:,None])/nscale; k=3*modes
        mult=np.sum(abs(coef),axis=2)[idx]*alive[:,:,None]
        d,s,g,v=(mult[:,:,i] for i in range(4))
        aa=np.c_[d,s];bb=np.c_[nf*s,nf*g+v/(k*nscale)]
        absdiag=np.sum(aa*aa+bb*bb,axis=0)
        sl=slice(cut[r],cut[r+1]);hh=h[sl,None]
        if len(hh)*16>100000:raise ValueError('summation budget')
        tr=trial[:,sl,:].transpose(1,0,2)
        jump=tr[:,:,1]-tr[:,:,0]
        y=(tr@bs.T).transpose(0,2,1)/norm
        p=((jump[:,:,None]+tr[:,:,2:]@ds.T).transpose(0,2,1)/hh[:,:,None])/norm
        ya=(abs(tr)@abs(bs.T)).transpose(0,2,1)/norm
        pa=((abs(jump)[:,:,None]+abs(tr[:,:,2:])@abs(ds.T)).transpose(0,2,1)/hh[:,:,None])/norm
        shape=np.concatenate([p,y*k],axis=2).reshape(-1,14)
        env=np.concatenate([pa,ya*k],axis=2).reshape(-1,14)
        tt=(x0[sl,None]+dx[sl,None]*x).ravel()
        ww=(hh*w).ravel()
        for i,u in enumerate(knots):
            lag=np.ones(len(tt))
            for j,vv in enumerate(knots):
                if j!=i:lag*=(tt-vv)/(u-vv)
            val=((coef[:,:,3]*u+coef[:,:,2])*u+coef[:,:,1])*u+coef[:,:,0]
            vec=val[idx]*alive[:,:,None]
            D,S,G,V=(vec[:,:,j] for j in range(4))
            af=np.c_[-D,-dsig*S]
            ab=np.c_[dsig*nf*S,-nf*G-V/(k*nscale)]
            weight=af.T@af+ab.T@ab
            moment=shape.T@((ww*lag)[:,None]*shape)
            joint=weight*moment
            total+=joint[:7,:7]+joint[:7,7:]+joint[7:,:7]+joint[7:,7:]
            budget+=np.dot((ww*(1+abs(lag)))@(env*env),absdiag)
    return (total+total.T)/2,1e-8*(budget+1)+1e-140


def main():
    bank,plan,mean,trials,past,out=map(Path,sys.argv[1:7]);center=int(sys.argv[7])
    bare=past/f'functional-{center}.json'
    shas={3359:'b6da12c3c64c185cc645968307da127b443c17a3ef1790d1dc825e63adb80979',
          13441:'e92c46ba6918338364588cd19c78e3ea7290877ff6e1dcf60d066a9f02cef784'}
    if hashlib.sha256(bare.read_bytes()).hexdigest()!=shas[center]:raise ValueError('incoming signed energy')
    info=json.loads(bare.read_text())
    report=past/'signed-grams.json'
    if hashlib.sha256(report.read_bytes()).hexdigest()!='6b1c97288d0478898a4b342c87bb602709c7d9bda4d68923f6486b72cb0ec360':
        raise ValueError('initial Gram')
    norm=np.sqrt(json.loads(report.read_text())[str(center)]['norm_squared'])
    rows=np.load(mean)['runs'];runs=json.loads(plan.read_text());nodes,h,ii,_=trial_mesh(rows)
    modes,y=load_trials(trials,center,nodes)
    widths=rows[ii,1]-rows[ii,0]
    def rel(t):return np.clip(((t-rows[ii,0])-(rows[ii,1]-t))/widths,-1.,1.)
    x0=rel(nodes[:-1])
    far,e=far_energy(bank,runs,ii,x0,rel(nodes[1:])-x0,h,modes,y,norm)
    g=np.asarray(info['ground']); dg=np.linalg.norm(info['ground_error'])+1e-12
    gg=np.linalg.norm(g)+1e-12;ne=info['norm_error']
    ge=(2*gg+dg)*dg+ne*(gg+dg)**2/(1-ne)+1e-12
    low=np.asarray(info['lower'])
    high=np.asarray(info['upper'])+far
    prices={}
    for key,delta in [('whole',np.zeros((7,7))),('complement',g.T@g)]:
        ee=info['error']+ge+1e-12
        a,b=rational_bounds(low-delta)[0],rational_bounds(high-delta)[1]
        lower=math.sqrt(max(0,(a-ee)/(1+ne)))-6.647e-6
        upper=math.sqrt(max(0,(b+ee+e)/(1-ne)))+6.647e-6
        prices[key]=[lower-1e-10,upper+1e-10]
    result=dict(center=center,prices=prices,far_spectral=rational_bounds(far),far_error=e,
                gram_error=ge,norm_error=ne,far=far.tolist())
    dest=out/f'signed-complement-{center}.json'
    dest.write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('RESULT',center,prices,'far',result['far_spectral'],'errors',e,ge,flush=True)


if __name__=='__main__': main()
