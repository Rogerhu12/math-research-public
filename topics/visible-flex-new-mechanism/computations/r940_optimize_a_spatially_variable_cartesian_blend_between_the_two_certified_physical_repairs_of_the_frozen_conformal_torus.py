"""Change the actual spatial and temporal blend of two certified three-dimensional torus immersions."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import physical_product_coframe_update as law
import physical_bottleneck as movie
from returned_marked_physical_shears import target
from returned_conformal_control_patches import focus
from accepted_cartesian_patch_world import NEWRUN,NEWZIP,NEWREPORT,NEWPAR
from accepted_three_coordinate_periodic_world import RUN,ZIP,REPORT,PARAMETERS
from both_signed_world_forces import signed_pairs

OUT='spatially_independent_physical_blends_of_the_accepted_patch_and_fourier_tori_on_their_frozen_tensor.json'
PAR='retained_rolling_torus_after_spatial_blending_of_patch_and_fourier_displacements.npz'
KNOTS=np.array([0,12,44,92,160,232,283,335,393,430,435])
MODES=[(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)]

def basis_values():
    q=law.grid(law.SH,0.)
    columns=[np.ones(len(q))]
    for i,j in MODES:
        z=2*np.pi*(i*q[:,0]+j*q[:,1]);columns.extend([np.cos(z),np.sin(z)])
    return np.stack(columns,axis=1).reshape(*law.SH,-1)

def clock(k):
    j=int(np.clip(np.searchsorted(KNOTS,k,side='right')-1,0,len(KNOTS)-2))
    u=(k-KNOTS[j])/(KNOTS[j+1]-KNOTS[j])
    return [(i,h) for i,h in ((j,1-u),(j+1,u)) if h]

def integer_world(K,D,U,x):
    out=K.copy()
    for k in range(len(K)):
        w=U@sum(h*x[j] for j,h in clock(k))
        out[k]+=np.rint(D[k]*w[:,:,None]).astype(np.int64)
    return out

def active(X,W,r):
    T=X[:,1:3];N,G,cur,vec=focus(X);Z=W@T;ev,e=np.linalg.eigh(Z@Z.swapaxes(1,2))
    rows=[]
    for sign,side in ((-1,0),(1,1)):
        a=sign*(ev[:,side]-1)
        for i in np.argsort(-a)[:14]:
            v=e[i,:,side]@W[i];h=np.zeros((6,3));h[1:3]=2*sign*v[:,None]*(v@T[i])
            rows.append(('gram',a[i],i,i,h,np.zeros_like(h)))
        a=sign*r*cur[:,side]
        for i in np.argsort(-a)[:10]:
            if a[i]<.72:continue
            v=vec[i,side];uv=v@T[i];nv=uv@uv;b=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);d=b@X[i,3:6]
            h=np.zeros((6,3));h[3:6]=sign*r*b[:,None]*N[i]/nv
            h[1:3]=(-sign*r*np.linalg.solve(G[i],T[i]@d)[:,None]*N[i]-2*a[i]*v[:,None]*uv)/nv
            rows.append(('focal',a[i],i,i,h,np.zeros_like(h)))
        a,other=signed_pairs(X,N,sign,r)
        for i in np.argsort(-a)[:10]:
            if a[i]<.70:continue
            j=other[i];d=X[j,0]-X[i,0];d2=d@d
            hj=np.zeros((6,3));hj[0]=(2*sign*r*N[i]-2*a[i]*d)/d2
            h=-hj.copy();h[1:3]=-2*sign*r*np.linalg.solve(G[i],T[i]@d)[:,None]*N[i]/d2
            rows.append(('ball',a[i],i,j,h,hj))
    return rows

def constraints(K,D,den,q,U,W,times,r,x):
    nr=x.size;nv=x.shape[1];root=law.Basis(q,*law.SH,2);ci=[];cv=[];ix=[0];rhs=[]
    for t in times:
        k=min(len(K)-2,int(t));u=t-k
        X=root.jets(((1-u)*K[k]+u*K[k+1])/den)
        rows=active(X,W,r);idx=np.unique([i for _,_,a,b,*_ in rows for i in (a,b)]);at={p:j for j,p in enumerate(idx)}
        S=law.Basis(q[idx],*law.SH,2);blocks={}
        for z,tt in ((k,1-u),(k+1,u)):
            if not tt:continue
            cols=np.stack([S.jets(D[z]*(U[:,:,j]/den)[:,:,None]) for j in range(nv)],axis=-1)
            for c,h in clock(z):
                if c not in blocks:blocks[c]=np.zeros_like(cols)
                blocks[c]+=tt*h*cols
        for kind,old,i,j,hi,hj in rows:
            base=0.
            for c,V in blocks.items():
                d=np.einsum('ij,ijv->v',hi,V[at[i]])+np.einsum('ij,ijv->v',hj,V[at[j]])
                ci.extend(range(c*nv,(c+1)*nv));cv.extend(d);base+=d@x[c]
            if kind=='gram':ci.append(nr);cv.append(-1.)
            ix.append(len(ci));rhs.append((0. if kind=='gram' else 1.)-old+base)
    return sparse.csr_matrix((cv,ci,ix),shape=(len(rhs),nr+1)),np.array(rhs)

def main():
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rr0=json.loads((p/REPORT).read_text());rr1=json.loads((p/NEWREPORT).read_text())
    raw=json.loads((p/law.parent.OUT).read_text())
    donors=[rr0['trials'][rr0['selected']],rr1['trials'][rr1['selected']]]
    if (rr0['selected'],rr1['selected'])!=(0,2) or not all(r['finished'] for r in (rr0,rr1)):raise ValueError('the two actual accepted worlds are required')
    if any(not v['endpoint']['valid'] or set(v['tube']['certified_slabs'])!=set(range(435)) or v['tube']['remaining_box_counts']!=[0,0] for v in donors):raise ValueError('missing actual rolling interval')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as b:
        for key in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(a[key],b[key]):raise ValueError(('incompatible frozen input',key))
        K=a['controls'];P=b['controls'];D=P-K;d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);ref=a['reference_controls'];ff=a['log_metric'];fd=int(a['log_metric_denominator']);prod=tuple(map(int,a['initial_product']));tau=a['clock']
        for z,Y,j in ((a,K,0),(b,P,2)):
            if int(z['choice'])!=j or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('different retained physical control array')
    cap=[F(*row['endpoint']['D_rational']) for row in donors]
    law.DEN=d;cert=law.parent.certified;cert.DEN=d;cert.prepare();cover=law.parent.cover;cover.DEN=d
    q0=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    hot=[np.array([.07113659381866455,.0384242981672287]),np.array([.5542705804109573,.3491900861263275])]
    # Each donor's original independent grid has q0 as a prefix. Fourier's extra points use its own recorded construction.
    old=json.loads((p/'new_physical_crossover_and_one_smooth_curvature_controlled_conformal_metric_on_the_closed_torus.json').read_text());base=old['trials'][old['selected']]
    oldhot=hot+[q0[i] for _,_,i in base['independent']['arg']]
    qfourier=np.vstack([q0,np.vstack([[(z+[a,b])%1 for a in (-.003,0,.003) for b in (-.003,0,.003)] for z in oldhot])])
    for r,fine in zip(donors,(qfourier,q0)):hot.extend(fine[i] for _,_,i in r['independent']['arg'])
    ext=np.vstack([[(z+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for z in hot])
    train=np.unique(np.vstack([law.grid((45,49),.30),law.grid((37,39),.75),ext]),axis=0)
    fine=np.vstack([qfourier,ext,law.grid((47,43),.529)]);w=prod[0]/8;c=prod[1]/prod[2]
    W=target(train,ref,rd,w,c,ff,fd);Wf=target(fine,ref,rd,w,c,ff,fd);bf=law.Basis(fine,*law.SH,1);U=basis_values()
    baseline=[law.prices(z,bf,Wf) for z in (K,P)]
    rr=dict(finished=False,source=RUN,archive=ZIP,patch=NEWRUN,patch_archive=NEWZIP,baseline=baseline,trials=[],selected=None)
    save=lambda:(o/OUT).write_text(json.dumps(rr));save();print('two retained actual physical donors on shared extended grid',baseline,flush=True)
    peaks=[k+t for r in baseline for k,t,_ in r['arg']]
    times=np.unique(np.r_[KNOTS,np.arange(0,436,7),np.arange(.5,435,11),peaks])
    x0=np.zeros((len(KNOTS),U.shape[-1]));A,b=constraints(K,D,d,train,U,W,times,float(cap[0])/10,x0)
    items=[];seen=set()
    for trust in (.20,.55,1.1):
        bound=np.tile(np.r_[1.,np.repeat([.55,.55,.42,.42,.28,.28],2)],len(KNOTS))*trust
        sol=linprog(np.r_[np.zeros(x0.size),1.],A_ub=A,b_ub=b,bounds=list(zip(-bound,bound))+[(0,2)],method='highs')
        if not sol.success:continue
        for gain in (1.,.5,.25):
            x=np.rint(sol.x[:-1].reshape(x0.shape)*gain*2**25)/2**25
            if x.tobytes() in seen or not np.any(x):continue
            seen.add(x.tobytes());Y=integer_world(K,D,U,x)
            hi=cap[0] if np.array_equal(Y[0],K[0]) else cap[1] if np.array_equal(Y[0],P[0]) else cert.diameter(Y[0])
            ep=law.endpoints(Y,raw,hi);price=law.prices(Y,bf,Wf);j=len(rr['trials'])
            row=dict(trust=trust,gain=gain,coefficients=x.tolist(),model=float(sol.fun),independent=price,endpoint=ep);rr['trials'].append(row);save()
            print('spatially blended world, fixed metric and both signs',j,price,hi,ep['signed'],flush=True)
            if ep['valid'] and price['peak']<min(r['peak'] for r in baseline)-1.e-10:items.append((price['peak'],j,x,hi))
    stop=int(os.environ['BOUR_SCIENCE_START'])+308*60;B=law.Basis(train,*law.SH,2)
    for _,j,x,hi in sorted(items,key=lambda z:z[0]):
        Y=integer_world(K,D,U,x);row=rr['trials'][j];reuse={}
        for k in range(435):
            for g,Z in enumerate((K,P)):
                if hi<=cap[g] and np.array_equal(Y[k:k+2],Z[k:k+2]):reuse[k]=g;break
        first=[int(e[0]) for e in row['independent']['arg']];bad=None
        for k in dict.fromkeys(first+list(range(435))):
            if k in reuse:continue
            for u in (0.,.5,1.):
                X=B.jets(((1-u)*Y[k]+u*Y[k+1])/d);_,_,ev,v=focus(X);i,a=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(hi/10)*abs(ev[i,a])>1 and cert.certify_overload(Y[k],Y[k+1],F(u),train[i],v[i,a],hi/10):bad=[k,u,train[i].tolist(),v[i,a].tolist()];break
            if bad is not None:break
        if bad is not None:row['focal_witness']=bad;save();continue
        tube=dict(inherited=reuse);row['tube']=tube;save()
        if not movie.geometry(cover,Y,row['endpoint'],reuse,first,stop,tube,save,'spacetime-physical-blend-'+str(j)):continue
        rr['selected']=j;np.savez_compressed(o/PAR,controls=Y,clock=tau,reference_controls=ref,spatial_denominator=d,reference_spatial_denominator=rd,log_metric=ff,log_metric_denominator=fd,initial_product=prod,coefficients=x,choice=j,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest());save();break
    rr['finished']=True;save();print('retained spatially blended complete physical movie',rr['selected'],flush=True)
if __name__=='__main__':main()
