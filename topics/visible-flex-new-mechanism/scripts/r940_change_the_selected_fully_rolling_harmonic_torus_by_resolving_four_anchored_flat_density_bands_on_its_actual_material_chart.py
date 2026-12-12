"""Descend on the actual harmonic-loaded torus using marked, phase-sensitive flat density bands together with all three entries of the same fixed metric."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import os
import numpy as np
from scipy import sparse
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog
from flint import ctx
import actual_harmonic_shape_loads as parent
import halfdensity_shape_loads as previous
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP

law=previous.law
OUT='four_marked_flat_density_bands_driving_the_actual_harmonic_loaded_torus.json'
PAR='accepted_torus_with_marked_flat_density_band_normal_loads.npz'
WAVES=np.array([(a,b) for a in range(9) for b in range(-8,9)
                if a*a+b*b<=64 and (a or b>=0)],int)
LEVELS=np.sum(WAVES**2,axis=1)
BANDS=(LEVELS==0,(LEVELS>0)&(LEVELS<=4),(LEVELS>4)&(LEVELS<=16),LEVELS>16)
REG=1.e-6

def anchor_weights(n,offset):
    k=np.fft.fftfreq(n,1/n)
    return np.exp(-2j*np.pi*np.outer(np.arange(n)+offset,k)/n).mean(axis=1).real

def fields(T,shape,offset):
    n,m=shape
    p=previous.Periods(T.reshape(n,m,2,3))
    J=np.linalg.det(p.D)
    if np.min(J)<=0:raise ArithmeticError('finite harmonic map has a folded cell')
    area=p.density.mean()
    base=law.grid(shape,0.).reshape(n,m,2)
    pot=p.U-(base+np.array([.125,0.]))
    weights=np.outer(anchor_weights(n,offset),anchor_weights(m,offset))
    origin=np.einsum('ij,ija->a',weights,pot)
    U=law.grid(shape,offset).reshape(n,m,2)+pot-origin
    freq=2*np.pi*WAVES
    phase=np.exp(-1j*(U@freq.T))
    amp=np.sqrt(p.density*J/area)
    coef=np.mean(amp[...,None]*phase,axis=(0,1))
    return p,weights,freq,phase,amp,coef

def target_bands(white,shape,offset):
    T=np.linalg.inv(white)
    tangent=np.concatenate((T,np.zeros((len(T),2,1))),axis=2)
    return fields(tangent,shape,offset)[-1]

def quantities(T,shape,offset,desired,B=None):
    P,weights,freq,E,amp,coef=fields(T,shape,offset)
    diff=coef-desired
    vals=[]
    modes=[]
    for band in BANDS:
        scale=np.sqrt(REG**2+np.mean(abs(diff[band])**2))
        vals.append(scale-REG)
        modes.append(np.where(band,diff.conjugate()/(np.sum(band)*scale),0))
    info=dict(band_rms=vals,coefficient_max=float(abs(diff).max()),area=float(P.density.mean()),
              periods=P.H.tolist(),coefficients=np.column_stack((coef.real,coef.imag)).tolist(),
              minimum_harmonic_jacobian=float(np.linalg.det(P.D).min()),poisson_residual=float(max(P.stats)))
    if B is None:return info
    invT=np.linalg.inv(P.D).swapaxes(-1,-2)
    full=[]
    for mode in modes:
        f=(E@mode).real
        df=(E@(mode[:,None]*(-1j*freq))).real
        g=amp*f
        value=amp[...,None]*df
        matrix=np.zeros_like(P.C)
        for j in range(2):
            rhs=value[...,j]+previous.mod.minusdiv(.5*g[...,None]*invT[...,j],P.k,P.l)
            # Transpose of trigonometric interpolation of this same potential at the fixed origin.
            rhs-=weights*np.prod(shape)*value[...,j].mean()
            adj=previous.mod.gradient(P.solve(rhs),P.k,P.l)
            matrix-=adj[...,None]*P.D[...,j][...,None,:]
        matrix=.5*(matrix+matrix.swapaxes(-1,-2))
        stress=.5*np.einsum('...ij,...ij->...',matrix,P.C)[...,None,None]*P.inverse
        stress-=P.density[...,None,None]*(P.inverse@matrix@P.inverse)
        stress+=.25*(g-g.mean()*P.density/P.density.mean())[...,None,None]*P.inverse
        v=(2*stress@P.T/np.prod(shape)).reshape(-1,2,3)
        full.append((B.b[1].T@v[:,0]+B.b[2].T@v[:,1]).reshape(*law.SH,3))
    info['poisson_residual']=float(max(P.stats))
    return info,np.array(full)

def record(Y,d,shape,offset,white,frames):
    q=law.grid(shape,offset)
    B=law.Basis(q,*law.SH,1)
    ref=target_bands(white(q),shape,offset)
    ans=[]
    for t in frames:
        h=quantities(previous.idxjet(Y,t,B,d)[:,1:3],shape,offset,ref)
        h['k']=float(t);ans.append(h)
    return ans

def main():
    ctx.prec=196
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    hist=json.loads((p/parent.OUT).read_text())
    if not hist['finished'] or hist['selected']!=1:raise ValueError('the harmonic parent selected another world')
    row=hist['trials'][1];tube=row['tube']
    if not row['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:
        raise ValueError('incomplete parent geometry')
    with np.load(p/parent.PAR,allow_pickle=False) as a:
        K=a['controls'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if K.shape[:3]!=(436,97,101) or int(a['choice'])!=1 or sha!=str(a['world_sha256'].item()):raise ValueError('harmonic world hash mismatch')
        meta={k:a[k] for k in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')}
    d=int(meta['spatial_denominator']);rd=int(meta['reference_spatial_denominator'])
    pr=meta['initial_product'];cap=Fraction(*row['endpoint']['D_rational'])
    def white(q):return previous.target(q,meta['reference_controls'],rd,pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
    raw=json.loads((p/law.parent.OUT).read_text());cert=law.parent.certified;cover=law.parent.cover
    law.DEN=d;cert.DEN=d;cover.DEN=d;cert.prepare()
    sample=law.grid((71,73),.219)
    dense=np.vstack((sample,law.grid((53,59),.719),law.grid((37,41),.433)))
    marks=np.array([[.07113659381866455,.0384242981672287],[.5542705804109573,.3491900861263275],
                    [(3+.6800537109375)/97,(70+.2445068359375)/101]])
    ext=np.vstack([[(z+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for z in marks])
    fine=np.vstack((dense,ext,law.grid((47,43),.529),law.grid((49,51),.561)))
    bf=law.Basis(fine,*law.SH,1);wf=white(fine)
    baseline=law.prices(K,bf,wf);train=np.unique(np.vstack((law.grid((43,47),.291),law.grid((39,41),.793),ext,fine[[v[2] for v in baseline['arg']]])),axis=0)
    wt=white(train);ts=np.unique(np.r_[previous.KNOT,np.arange(0,436,7),np.arange(.5,435,11),.999755859375,[k+t for k,t,_ in baseline['arg']]])
    shape=(47,53);offset=.293;q=law.grid(shape,offset)
    B=law.Basis(q,*law.SH,1);bishop=law.Basis(law.grid(law.SH,0.),*law.SH,1);wq=white(q);desired=target_bands(wq,shape,offset)
    M=[];basevalues=[];jac=[];fd=0
    for k in previous.KNOT:
        X=K[k]/d;T=B.jets(X)[:,1:3];orig=bishop.jets(X)[:,1:3]
        N=np.cross(orig[:,0],orig[:,1]);N=(N/np.linalg.norm(N,axis=1)[:,None]).reshape(*law.SH,3)
        info,J=quantities(T,shape,offset,desired,B);basevalues.append(info)
        _,_,other=parent.loads(X,B,wq,N,shape)
        modes=[]
        for rowJ in J:
            for sigma in (2.2,4.7):
                z=gaussian_filter((rowJ*N).sum(axis=-1),sigma,mode='wrap')[...,None]*N
                z-=z.mean((0,1));modes.append(z/max(1.e-14,np.linalg.norm(z,axis=-1).max()))
        V=np.concatenate((modes,other),axis=0)
        JJ=np.einsum('aijc,bijc->ab',J,V);M.append(V);jac.append(JJ)
        if k==previous.KNOT[len(previous.KNOT)//2]:
            col=2;eps=1.e-6
            delta=[]
            for sign in (-1,1):
                T1=B.jets(X+sign*eps*V[col])[:,1:3]
                delta.append(np.asarray(quantities(T1,shape,offset,desired)['band_rms']))
            fd=float(np.max(abs((delta[1]-delta[0])/(2*eps)-JJ[:,col])))
            if fd>2.e-5*max(1.,np.max(abs(JJ[:,col]))):raise ValueError(('marked density adjoint',fd))
    M=np.asarray(M);width=M.shape[1];n=len(previous.KNOT)*width
    A,rhs=previous.linear(K,d,M,train,wt,ts,float(cap/10))
    for i,h in enumerate(basevalues):
        for j,value in enumerate(h['band_rms']):
            z=np.zeros(n+2);z[i*width:(i+1)*width]=jac[i][j];z[-1]=-1
            A.append(z);rhs.append(-value)
    A=sparse.csr_matrix(A);rhs=np.array(rhs);seen=set();pool=[];trials=[]
    frames=np.unique(np.r_[previous.KNOT,np.arange(16,435,55)])
    report=dict(finished=False,parent=HARM_RUN,parent_zip=HARM_ZIP,hash=sha,parent_endpoint=row['endpoint'],
                baseline=baseline,anchor=[0,0],waves=WAVES.tolist(),band_derivative_error=fd,training=basevalues,trials=trials,selected=None)
    def save():(out/OUT).write_text(json.dumps(report))
    save()
    report['independent_parent']=record(K,d,(53,59),.721,white,frames);save()
    for trust,penalty in ((.0007,.1),(.0017,.4),(.0035,.07),(.005,0.)):
        res=linprog(np.r_[np.zeros(n),1,penalty],A_ub=A,b_ub=rhs,bounds=[(-trust,trust)]*n+[(0,2),(0,2)],method='highs')
        if not res.success:continue
        for gain in (1.,.5,.25):
            x=np.rint(gain*res.x[:n].reshape(len(previous.KNOT),width)*2**26)/2**26
            if not np.any(x) or x.tobytes() in seen:continue
            seen.add(x.tobytes());Y=previous.rotate_clock_loads(K,M,x,d)
            ep=law.endpoints(Y,raw,cert.diameter(Y[0]));val=law.prices(Y,bf,wf);j=len(trials)
            trials.append(dict(trust=trust,penalty=penalty,gain=gain,coefficients=x.tolist(),endpoint=ep,independent=val));save()
            print('marked flat density world',j,val,ep['signed'],flush=True)
            if ep['valid'] and val['peak']<baseline['peak']-1.e-10:pool.append((val['peak'],j,x))
    end=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for _,j,x in sorted(pool,key=lambda item:item[0]):
        Y=previous.rotate_clock_loads(K,M,x,d);r=trials[j];hi=Fraction(*r['endpoint']['D_rational'])
        known={k:0 for k in range(435) if hi<=cap and np.array_equal(Y[k:k+2],K[k:k+2])}
        first=[int(a[0]) for a in r['independent']['arg']];cov=dict(inherited=known);r['tube']=cov;save()
        if not previous.movie.geometry(cover,Y,r['endpoint'],known,first,end,cov,save,'marked-flat-density-'+str(j)):continue
        r['independent_bands']=record(Y,d,(53,59),.721,white,frames)
        report['selected']=j
        np.savez_compressed(out/PAR,controls=Y,**meta,coefficients=x,choice=j,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest())
        save();break
    report['finished']=True;save()
    print('retained physical world from the single anchored flat chart',report['selected'],flush=True)
if __name__=='__main__':main()
