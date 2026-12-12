"""Move the spatial quintic controls at a given time toward nearby physical sections with independent smooth periodic material weights."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import diags
from flint import ctx
from harm_world import Periods
import physical_bottleneck as movie
law=movie.law
OUT='genuinely_material_dependent_physical_time_displacements_of_the_fixed_metric_rolling_torus.json'
PAR='full_cartesian_quintic_net_after_material_dependent_secants_of_the_certified_physical_movie.npz'
FS=(7,9)
NC=FS[0]*FS[1]
def target(q,ref,w,c):
    B=law.Basis(q,*law.SH,1)
    G,_=law.metric(B.jets(ref[0]/law.DEN),B.jets(ref[1]/law.DEN),w)
    return B,np.linalg.inv(np.linalg.cholesky(c*G)),c*G
def secants(K,k,stride):
    return [K[min(k+stride,len(K)-1)].astype(np.int64)-K[k],K[max(0,k-stride)].astype(np.int64)-K[k]]
def differentials(V,H,B):
    n=B.b[0].shape[0]
    cols=np.zeros((n,2,3,2*NC))
    for j,D in enumerate(V):
        for d in range(3):
            v=np.asarray(D[:,:,d],dtype=float).ravel()/law.DEN
            g=diags(v)@H
            for a in range(2):cols[:,a,d,j*NC:(j+1)*NC]=(B.b[a+1]@g).toarray()
    return cols
def period_row(T,delta,inv):
    sh=T.shape[:2];P=Periods(T);H=P.H;d=np.sqrt(np.linalg.det(H));e,v=np.linalg.eigh(inv@H@inv.T/d)
    a=inv.T@v[:,-1];S=np.outer(a,a)/(d*e[-1])-.5*np.linalg.inv(H)
    form=P.D@S@P.D.swapaxes(-1,-2)
    stress=.5*np.einsum('...ij,...ij->...',form,P.C)[...,None,None]*P.inverse-P.density[...,None,None]*(P.inverse@form@P.inverse)
    g=2*stress@T
    return float(np.log(e[-1])),np.einsum('naC,naCz->z',g.reshape(-1,2,3),delta)/np.prod(sh)
def neighbours():
    rows=[]
    for a in range(2):
        for i in range(FS[0]):
            for j in range(FS[1]):
                z=a*NC+i*FS[1]+j
                for ii,jj in (((i+1)%FS[0],j),(i,(j+1)%FS[1])):
                    q=np.zeros(2*NC);q[z]=1;q[a*NC+ii*FS[1]+jj]=-1;rows.extend((q,-q))
    return np.array(rows)
def design(K,ref,sites,hot,H,w,c,stride,trust,hweight):
    B,W,_=target(sites,ref,w,c);hs=(23,27);bh,_,hg=target(law.grid(hs,.419),ref,w,c)
    ht=np.zeros((len(hg),2,3));ht[:,:,:2]=np.linalg.cholesky(hg);hp=Periods(ht.reshape(*hs,2,3)).H
    inv=np.linalg.inv(np.linalg.cholesky(hp/np.sqrt(np.linalg.det(hp))))
    kn=sorted(set([0,len(K)-1,*range(0,len(K),24),*hot,*[max(0,k-4) for k in hot],*[min(len(K)-1,k+4) for k in hot]]))
    smooth=neighbours();sol=[];fit=[]
    for k in kn:
        V=secants(K,k,stride);D=differentials(V,H,B);T=B.jets(K[k]/law.DEN)[:,1:3];Z=W@T
        e,u=np.linalg.eigh(law.gram(Z));v=u.swapaxes(1,2)@W;z=v@T
        dE=np.einsum('nsi,nsj,nijc->nsc',2*v,z,D,optimize=True)
        tail=[np.argsort(e[:,0])[:110],np.argsort(-e[:,1])[:110]]
        # Each rank-one row is taken in the actual old generalized eigendirection. The step is priced again in all directions.
        row=np.vstack([-dE[tail[0],0],dE[tail[1],1]]);offset=np.r_[e[tail[0],0]-1,1-e[tail[1],1]]
        TD=bh.jets(K[k]/law.DEN)[:,1:3].reshape(*hs,2,3);JD=differentials(V,H,bh)
        hh,jac=period_row(TD,JD,inv)
        if k==kn[len(kn)//2] and hh>1.e-5:
            probe=np.cos(.357*np.arange(2*NC));vprobe=(JD@probe).reshape(*hs,2,3)
            h=2.e-5;num=(period_row(TD+h*vprobe,JD,inv)[0]-period_row(TD-h*vprobe,JD,inv)[0])/(2*h)
            if abs(num-jac@probe)>5.e-5:raise ArithmeticError('material-time marked energy derivative does not match the physical central difference')
        A=np.vstack([np.c_[row,-np.ones(len(row)),np.zeros(len(row))],np.c_[smooth,np.zeros((len(smooth),2))],np.r_[jac,0.,-1.]])
        rhs=np.r_[offset,np.full(len(smooth),.52*trust),0.]
        ret=linprog(np.r_[np.zeros(2*NC),1.,hweight],A_ub=A,b_ub=rhs,bounds=[(-.45*trust,trust)]*(2*NC)+[(0.,2.),(-.009,.009)],method='highs')
        x=ret.x[:2*NC] if ret.success else np.zeros(2*NC)
        sol.append(x);fit.append([k,bool(ret.success),float(max(1-e[:,0].min(),e[:,1].max()-1)),None if not ret.success else float(ret.x[-2]),hh,float(jac@x)])
    return kn,np.array(sol),fit
def field(K,H,kn,sol,stride):
    out=np.empty_like(K,dtype=np.int32)
    for k in range(len(K)):
        i=min(len(kn)-2,max(0,int(np.searchsorted(kn,k,side='right')-1)));t=(k-kn[i])/(kn[i+1]-kn[i])
        w=((1-t)*sol[i]+t*sol[i+1]).reshape(2,NC);d=secants(K,k,stride)
        v=sum((H@a).reshape(*law.SH,1)*E for a,E in zip(w,d));mx=np.max(abs(v))
        if mx>=2**30:raise ArithmeticError('physical control outside signed correction range')
        out[k]=np.rint(v).astype(np.int32)
    return out
def inside(K,V,gain):
    Y=K.astype(np.int64)+np.rint(gain*V.astype(float)).astype(np.int64)
    if np.max(abs(Y))>=2**31:raise ValueError('unpriced dyadic numerator range')
    return Y.astype(np.int32)
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    D=json.loads((p/law.OUT).read_text());base=json.loads((p/law.parent.OUT).read_text());prod=tuple(D[x] for x in ('weight_eighths','scalar_numerator','scalar_denominator'));w=prod[0]/8;c=prod[1]/prod[2]
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]].copy();clock=z['clock'].copy()
    worlds,records=movie.recover(p,ref,clock,prod);K=worlds[0];A=records[0];del worlds
    if A['actual']['peak']>=.371 or len(K)!=436:raise ValueError('third stress half-step on its true complete path required')
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    hot=sorted(set(z[0] for z in A['actual']['arg']));off=[]
    for rec in records:
        for _,__,j in rec['actual']['arg']:
            for x in (-.004,-.002,0,.002,.004):
                for y in (-.004,-.002,0,.002,.004):off.append((fine[j]+np.array([x,y]))%1)
    sites=np.unique(np.vstack([law.grid((37,41),.317),law.grid((23,31),.771),off]),axis=0)
    control=law.Basis(law.grid(law.SH,0.),*FS,0).b[0];bf,wf,_=target(fine,ref,w,c);cert=law.parent.certified;cover=law.parent.cover
    cap=F(*A['endpoint']['D_rational']);baseline=A['actual']['peak'];rows=[];models=[];out=dict(finished=False,parents=[r[0] for r in movie.PARENTS],hashes=[r[1] for r in movie.PARENTS],baseline=A['actual'],trials=rows,models=models,selected=None)
    def save():(o/OUT).write_text(json.dumps(out))
    cert.prepare();stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    for stride,trust,hweight in ((32,.70,0.),(78,.60,.16),(140,.43,.34)):
        if time.time()>stop-30*60 or out['selected'] is not None:break
        kn,coef,loss=design(K,ref,sites,hot,control,w,c,stride,trust,hweight);mid=len(models);models.append(dict(stride=stride,trust=trust,period_weight=hweight,knots=kn,coefficients=coef.tolist(),rows=loss));save()
        V=field(K,control,kn,coef,stride);scores=[]
        for gain in (1.,.5,.25,.125):
            Y=inside(K,V,gain);idx=len(rows);actual=law.prices(Y,bf,wf);item=dict(model=mid,gain=gain,actual=actual);rows.append(item);save()
            print('full independent peak of material time controls',stride,gain,actual,flush=True)
            if actual['peak']<baseline-1.e-8:scores.append((actual['peak'],idx))
        for _,idx in sorted(scores):
            if time.time()>stop-22*60:break
            r=rows[idx];Y=inside(K,V,r['gain']);newcap=cap if np.array_equal(Y[0],K[0]) else cert.diameter(Y[0]);ep=law.endpoints(Y,base,newcap);r['endpoint']=ep;save()
            if not ep['valid']:continue
            inh={k:0 for k in range(len(K)-1) if newcap<=cap and np.array_equal(Y[k:k+2],K[k:k+2])}
            geo=dict(inherited_from_identical_physical_slabs=inh);r['tube']=geo;save()
            first=list(dict.fromkeys([*hot,*[max(0,min(len(K)-2,h)) for h in kn]]))
            if not movie.geometry(cover,Y,ep,inh,first,stop,geo,save,'material-time-'+str(idx)):continue
            r['marked_period_samples']=movie.periods(Y,ref,w,c,law.DEN);digest=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
            np.savez_compressed(o/PAR,controls=Y,spatial_denominator=law.DEN,clock=clock,reference_controls=ref,reference_spatial_denominator=law.DEN,initial_product=np.array(prod),world_sha256=digest,choice=idx)
            out['selected']=idx;print('selected complete material-dependent time displacement',idx,ep,r['actual'],len(inh),flush=True);break
    out['finished']=True;save()
if __name__=='__main__':main()
