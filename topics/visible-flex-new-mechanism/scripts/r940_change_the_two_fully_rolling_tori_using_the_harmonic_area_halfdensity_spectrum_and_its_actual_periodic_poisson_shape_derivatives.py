"""Fit actual normal loads for marked harmonic energy and area together with both signs of the fixed metric and the rolling spheres."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog
from scipy import sparse
from flint import ctx
from spatial_patch_blend import law,movie,active,focus,target
from harm_world import Periods,mod
from actual_two_new_physical_tori import REPORT,PARAMETERS,RUN,ZIP,NEWREPORT,NEWPAR,NEWRUN,NEWZIP

OUT='harmonic_area_halfdensity_and_its_physical_responses_on_the_two_full_rolling_tori.json'
PAR='physical_torus_after_coupling_halfdensity_waves_to_the_full_frozen_metric_and_contact_rows.npz'
KNOT=np.array([0,3,12,35,67,102,149,198,238,270,283,297,326,348,376,393,411,430,435])

def clock(t):
    j=int(np.clip(np.searchsorted(KNOT,t,side='right')-1,0,len(KNOT)-2))
    a=(t-KNOT[j])/(KNOT[j+1]-KNOT[j])
    return [(i,w) for i,w in ((j,1-a),(j+1,a)) if w]

def intrinsic(T,shape,B=None):
    P=Periods(T.reshape(*shape,2,3))
    H=P.H;det=np.sqrt(np.linalg.det(H));rho=P.density;A=rho.mean()
    val=np.array([np.log(H[0,0]/det),H[0,1]/det,np.log(A)])
    out=dict(coordinates=val.tolist(),H=H.tolist(),area=float(A),poisson_residual=float(max(P.stats)))
    periods=list(val)
    # Unit-flat-torus Fourier coefficients of the square root of normalized physical area.
    # Each scalar below is invariant under an arbitrary translation of the harmonic chart.
    waves=np.array([[0,0],[1,0],[0,1],[1,1],[1,-1],[2,0],[0,2],[2,1],[1,2],[2,-1],[1,-2]],int)
    freq=2*np.pi*waves
    D=P.D;J=np.linalg.det(D)
    if J.min()<=0:raise ArithmeticError('the finite harmonic chart lost its positive Jacobian')
    amp=np.sqrt(rho*J/A)
    E=np.exp(-1j*(P.U@freq.T))
    coeff=np.mean(amp[...,None]*E,axis=(0,1))
    functions=[];weights=[]
    def feature(value,terms):
        row=np.zeros(len(waves),complex)
        for i,x in terms:row[i]+=x
        functions.append(float(value));weights.append(row)
    feature(coeff[0].real,[(0,1.)])
    for band in ([1,2],[3,4,5,6],[7,8,9,10]):
        feature(np.sum(abs(coeff[band])**2),[(i,2*coeff[i].conjugate()) for i in band])
    for a,b,c in ((1,2,3),(1,3,7)):
        value=coeff[a]*coeff[b]*coeff[c].conjugate()
        for factor in (1.,-1j):
            feature((factor*value).real,[(a,factor*coeff[b]*coeff[c].conjugate()),(b,factor*coeff[a]*coeff[c].conjugate()),(c,(factor*coeff[a]*coeff[b]).conjugate())])
    out.update(coordinates=periods+functions,halfdensity_values=functions,
               halfdensity_coefficients=np.column_stack([coeff.real,coeff.imag]).tolist(),
               modes=waves.tolist(),harmonic_jacobian_min=float(J.min()))
    if B is None:return out
    s0=np.diag([1/H[0,0],0.])-.5*np.linalg.inv(H)
    s1=np.array([[0.,.5],[.5,0.]])/det-.5*val[1]*np.linalg.inv(H)
    def pull(stress):
        v=(2*stress@P.T/np.prod(shape)).reshape(-1,2,3)
        return (B.b[1].T@v[:,0]+B.b[2].T@v[:,1]).reshape(*law.SH,3)
    def response(matrix):
        return .5*np.einsum('...ij,...ij->...',matrix,P.C)[...,None,None]*P.inverse-rho[...,None,None]*(P.inverse@matrix@P.inverse)
    rows=[pull(response(P.D@z@P.D.swapaxes(-1,-2))) for z in (s0,s1)]
    rows.append(pull(.5*(rho/A)[...,None,None]*P.inverse))
    inverse_transpose=np.linalg.inv(D).swapaxes(-1,-2)
    for row in weights:
        phi=(E@row).real
        derivative=(E@(row[:,None]*(-1j*freq))).real
        g=amp*phi;matrix=np.zeros_like(P.C)
        for j in range(2):
            load=amp*derivative[...,j]+mod.minusdiv(.5*g[...,None]*inverse_transpose[...,j],P.k,P.l)
            adjoint=mod.gradient(P.solve(load),P.k,P.l)
            matrix-=adjoint[...,None]*D[...,j][...,None,:]
        matrix=.5*(matrix+matrix.swapaxes(-1,-2))
        rows.append(pull(response(matrix)+.25*(g-g.mean()*rho/A)[...,None,None]*P.inverse))
    out['poisson_residual']=max(P.stats)
    return out,np.asarray(rows)

def static_intrinsic(W,shape):
    C=np.linalg.inv(W)
    return intrinsic(np.concatenate((C,np.zeros((len(C),2,1))),axis=2),shape)

def loads(X,B,W,N,shape):
    T=B.jets(X)[:,1:3]
    h,J=intrinsic(T,shape,B)
    modes=[]
    def normalize(z):
        return z/max(1.e-14,np.max(np.linalg.norm(z,axis=-1)))
    for j,row in enumerate(J):
        fn=(row*N).sum(axis=-1)
        for width in ((2.5,6.) if j in (0,1,3) else (3.5,)):
            z=gaussian_filter(fn,width,mode='wrap')[...,None]*N
            modes.append(normalize(z-z.mean((0,1))))
    Z=W@T;ev,vv=np.linalg.eigh(Z@Z.swapaxes(-1,-2))
    for side,sign in [(0,-1),(1,1)]:
        v=np.einsum('bi,bij->bj',vv[:,:,side],W);tv=np.einsum('bi,bij->bj',v,T)
        e=sign*(ev[:,side]-1)
        for temp in (.012,.050):
            weight=np.exp((e-e.max())/temp);weight/=weight.sum()
            z=2*sign*weight[:,None,None]*v[:,:,None]*tv[:,None,:]
            row=(B.b[1].T@z[:,0]+B.b[2].T@z[:,1]).reshape(*law.SH,3)
            row=gaussian_filter(row,(3.3,3.3,0),mode='wrap')
            modes.append(normalize(row-row.mean((0,1))))
    return h,J,np.array(modes)

def idxjet(K,k,B,d):
    i=min(int(k),len(K)-2);u=k-i
    return B.jets(((1-u)*K[i]+u*K[i+1])/d)

def rotate_clock_loads(K,V,x,d):
    Y=K.copy()
    for k in range(len(K)):
        dw=sum(w*np.einsum('f,fijc->ijc',x[j],V[j]) for j,w in clock(k))
        Y[k]+=np.rint(d*dw).astype(np.int64)
    return Y

def linear(K,d,V,q,W,times,r):
    b=law.Basis(q,*law.SH,2);width=V.shape[1];nv=len(KNOT)*width
    rows=[];rhs=[]
    for t in times:
        X=idxjet(K,t,b,d);clips=active(X,W,r);seen=np.unique([p for _,_,a,c,*_ in clips for p in (a,c)])
        at={i:j for j,i in enumerate(seen)};bb=law.Basis(q[seen],*law.SH,2)
        # Knot breakpoints are integer time indices, so the true interpolation uses this same pair.
        support={j:(u,np.stack([bb.jets(z) for z in V[j]],axis=-1)) for j,u in clock(t)}
        for kind,err,i,k,hi,hk in clips:
            row=np.zeros(nv+2)
            for j,(u,Z) in support.items():
                row[j*width:(j+1)*width]=u*(np.einsum('ab,abq->q',hi,Z[at[i]])+np.einsum('ab,abq->q',hk,Z[at[k]]))
            if kind=='gram':row[-2]=-1.
            rows.append(row);rhs.append((0. if kind=='gram' else 1.)-err)
    return rows,rhs

def audit(Y,d,shape,shift,ref,rd,w,c,f,fd,frames):
    q=law.grid(shape,shift);B=law.Basis(q,*law.SH,1);W=target(q,ref,rd,w,c,f,fd)
    static=static_intrinsic(W,shape);audit=[]
    for k in frames:
        m=intrinsic(idxjet(Y,k,B,d)[:,1:3],shape);h=np.linalg.eigvalsh(np.linalg.solve(np.linalg.cholesky(static['H']),np.eye(2))@np.array(m['H'])@np.linalg.inv(np.linalg.cholesky(static['H']).T))
        ratio=max(h[-1],1/h[0]);m['finite_period_epsilon']=(ratio*ratio-1)/(ratio*ratio+1)
        m['time_index']=float(k);m['area_ratio']=m['area']/static['area'];audit.append(m)
    return dict(target=static,frames=audit,max_period=max(q['finite_period_epsilon'] for q in audit),max_area=max(abs(q['area_ratio']-1) for q in audit),max_flat_halfdensity_coordinate=max(max(abs(np.asarray(q['halfdensity_values'])-np.asarray(static['halfdensity_values']))) for q in audit))

def main():
    ctx.prec=196;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    hist=[json.loads((p/z).read_text()) for z in (REPORT,NEWREPORT)]
    rr0=[h['trials'][h['selected']] for h in hist]
    if [h['selected'] for h in hist]!=[0,0] or not all(h['finished'] for h in hist):raise ValueError('two retained full-tube donors required')
    for row in rr0:
        if not row['endpoint']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:raise ValueError('incomplete source tube')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as b:
        for n in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(a[n],b[n]):raise ValueError('different frozen tensor or time')
        K=a['controls'];P=b['controls'];d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);ref=a['reference_controls'];f=a['log_metric'];fd=int(a['log_metric_denominator']);prod=tuple(map(int,a['initial_product']));tau=a['clock']
        for z,Y,j in ((a,K,0),(b,P,0)):
            if int(z['choice'])!=j or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('wrong physical control grid')
    raw=json.loads((p/law.parent.OUT).read_text());cap=[F(*h['endpoint']['D_rational']) for h in rr0]
    law.DEN=d;cert=law.parent.certified;cert.DEN=d;cert.prepare();cover=law.parent.cover;cover.DEN=d
    w=prod[0]/8;c=prod[1]/prod[2]
    sample=law.grid((71,73),.219);dense=np.vstack([sample,law.grid((53,59),.719),law.grid((37,41),.433)])
    marks=[np.array([.07113659381866455,.0384242981672287]),np.array([.5542705804109573,.3491900861263275])]
    if rr0[0]['independent']['arg']!=[[0,0.0,11093],[12,0.0,4962]] or rr0[1]['independent']['arg']!=[[284,0.0,9847],[12,0.0,4962]]:raise ValueError('expected both genuine accepted world endpoint reports')
    marks.extend([law.grid((47,43),.529)[11093-(len(dense)+36+54)],(dense[4006]+np.array([-.002,.002]))%1,np.array([(3+.6800537109375)/97,(70+.2445068359375)/101])])
    for row in rr0:
        marks.extend(dense[i] for _,_,i in row['independent']['arg'] if i<len(dense))
    ext=np.vstack([[(z+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for z in marks])
    fine=np.vstack([dense,ext,law.grid((49,51),.561)]);bf=law.Basis(fine,*law.SH,1);wf=target(fine,ref,rd,w,c,f,fd)
    train=np.unique(np.vstack([law.grid((43,47),.291),law.grid((39,41),.793),ext]),axis=0);wt=target(train,ref,rd,w,c,f,fd)
    base=[law.prices(z,bf,wf) for z in (K,P)];ts=np.unique(np.r_[KNOT,np.arange(0,436,7),np.arange(.5,435,11),[k+t for b in base for k,t,_ in b['arg']]])
    shape=(47,53);g=law.grid(shape,.293);b=law.Basis(g,*law.SH,1);wf0=target(g,ref,rd,w,c,f,fd)
    bc=law.Basis(law.grid(law.SH,0.),*law.SH,1);static=static_intrinsic(wf0,shape);f0=np.array(static['coordinates'])
    data=[];M=[];jac=[]
    for k in KNOT:
        X=K[k]/d;tt=bc.jets(X)[:,1:3];N=np.cross(tt[:,0],tt[:,1]);N=(N/np.linalg.norm(N,axis=1)[:,None]).reshape(*law.SH,3)
        h,G,V=loads(X,b,wf0,N,shape);data.append(h);M.append(V);jac.append(np.einsum('aijc,bijc->ab',G,V))
        if k==KNOT[len(KNOT)//2]:
            eps=1.e-6;col=4
            fdif=(np.array(intrinsic(b.jets(X+eps*V[col])[:,1:3],shape)['coordinates'])-np.array(intrinsic(b.jets(X-eps*V[col])[:,1:3],shape)['coordinates']))/(2*eps)
            err=float(np.max(abs(fdif-jac[-1][:,col])));print('actual Fourier halfdensity, two-period and area derivatives against independent true worlds',err,flush=True)
            if err>2.e-5*max(1.,np.max(abs(fdif))):raise ValueError('actual variational gradient failed')
    M=np.array(M);width=M.shape[1];nv=len(KNOT)*width;A,rhs=linear(K,d,M,train,wt,ts,float(cap[0]/10))
    for i,h in enumerate(data):
        diff=np.array(h['coordinates'])-f0
        for j in range(len(diff)):
            for sign in (-1,1):
                row=np.zeros(nv+2);row[i*width:(i+1)*width]=sign*jac[i][j];row[-1]=-1
                A.append(row);rhs.append(-sign*diff[j])
    A=sparse.csr_matrix(A);rhs=np.array(rhs);rows=[];pool=[];seen=set()
    rr=dict(finished=False,patch=NEWRUN,patch_archive=NEWZIP,fourier=RUN,fourier_archive=ZIP,baseline=base,target_intrinsic=static,parent_intrinsic=data,trials=rows,selected=None)
    save=lambda:(out/OUT).write_text(json.dumps(rr));save()
    independent=np.unique(np.r_[KNOT,np.arange(18,435,48)])
    rr['independent_parent']=[audit(Z,d,(53,59),.721,ref,rd,w,c,f,fd,independent) for Z in (K,P)];save()
    for trust,penalty in ((.0006,0.),(.0018,.35),(.004,.075),(.007,.25)):
        sol=linprog(np.r_[np.zeros(nv),1,penalty],A_ub=A,b_ub=rhs,bounds=[(-trust,trust)]*nv+[(0,2),(0,2)],method='highs')
        if not sol.success:continue
        for gain in (1.,.5,.25):
            x=np.rint(gain*sol.x[:nv].reshape(len(KNOT),width)*2**26)/2**26
            if x.tobytes() in seen or not np.any(x):continue
            seen.add(x.tobytes());Y=rotate_clock_loads(K,M,x,d);hi=cert.diameter(Y[0]);scale=1.
            ep=law.endpoints(Y,raw,hi);val=law.prices(Y,bf,wf);j=len(rows)
            row=dict(trust=trust,period_weight=penalty,gain=gain,coefficients=x.tolist(),scale=scale,model=sol.fun,independent=val,endpoint=ep);rows.append(row);save()
            print('true intrinsic normal field, spectral peak and exact endpoint bounds',j,val,ep['signed'],flush=True)
            if ep['valid'] and val['peak']<base[0]['peak']-1.e-10:pool.append((val['peak'],j,x,scale))
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60;bb=law.Basis(train,*law.SH,2)
    for _,j,x,scale in sorted(pool,key=lambda a:a[0]):
        Y=rotate_clock_loads(K,M,x,d);Y=np.rint(scale*Y).astype(np.int64);row=rows[j];hi=F(*row['endpoint']['D_rational'])
        row['independent_intrinsic']=audit(Y,d,(53,59),.721,ref,rd,w,c,f,fd,independent);save()
        inherit={k:0 for k in range(435) if hi<=cap[0] and np.array_equal(Y[k:k+2],K[k:k+2])};first=[min(len(Y)-2,int(e[0])) for e in row['independent']['arg']];bad=None
        for k in dict.fromkeys(first+list(range(435))):
            if k in inherit:continue
            for v in (0.,.5,1.):
                jet=idxjet(Y,k+v,bb,d);_,_,ev,dr=focus(jet);i,a=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(hi/10)*abs(ev[i,a])>1 and cert.certify_overload(Y[k],Y[k+1],F(v),train[i],dr[i,a],hi/10):bad=[k,v,train[i].tolist(),dr[i,a].tolist()];break
            if bad is not None:break
        if bad is not None:row['focal_witness']=bad;save();continue
        tube=dict(inherited=inherit);row['tube']=tube;save()
        if not movie.geometry(cover,Y,row['endpoint'],inherit,first,stop,tube,save,'harmonic-shape-load-'+str(j)):continue
        rr['selected']=j;np.savez_compressed(out/PAR,controls=Y,clock=tau,reference_controls=ref,reference_spatial_denominator=rd,spatial_denominator=d,log_metric=f,log_metric_denominator=fd,initial_product=prod,coefficients=x,physical_scale=scale,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),choice=j);save();break
    rr['finished']=True;save();print('selected actual full-geometry halfdensity-driven world',rr['selected'],flush=True)
if __name__=='__main__':main()
