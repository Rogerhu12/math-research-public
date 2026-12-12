"""Fit the full symmetric static material tensor and additional non-isotropic spatial changes of the rolling terminal-release movie."""
from fractions import Fraction as F
from pathlib import Path
import json,time
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import physical_product_coframe_update as law
import rolling_spatial_ellipsoid as affine
import actual_free_terminal_driver as terminal
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from completed_free_terminal_matrix import PARENT,ARCHIVE,PRICE,MATRIX
from harm_world import Periods
OUT='three_component_static_material_metric_and_more_physical_world_ellipsoids_on_the_rolling_terminal_release.json'
PAR='complete_static_tensor_and_physical_matrices_after_joint_optimization_of_the_rolling_torus.npz'
SH=(7,9);C=SH[0]*SH[1];UNIT=2**22;U=affine.U
rays=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0],[0,1,1],[0,1,-1],[1,0,1],[1,0,-1]],dtype=np.int64)
dirs=np.array([np.eye(3,dtype=np.int64)*int(v@v)+np.outer(v,v) for v in rays])
def coframe(q,ref,w,c,order):
    B=law.Basis(q,*law.SH,order);b=law.Basis(q,*SH,order)
    z=np.concatenate((np.sqrt((1-w)*c)*B.jets(ref[0]/law.DEN),np.sqrt(w*c)*B.jets(ref[1]/law.DEN)),axis=2)
    G=z[:,1:3]@z[:,1:3].swapaxes(1,2)
    return B,b,z,G
def low3(z):return z[:,0,0],z[:,0,1],z[:,1,1]
def material_rows(g,v,b,units):
    rows=[np.einsum('ni,nij,nj->n',v,g,v)[:,None]];x,y=v[:,0]*units[0],v[:,1]*units[1]
    basis=b.toarray() if hasattr(b,'toarray') else b
    for factor in (x*x,2*x*y,y*y):rows.append(factor[:,None]*basis)
    return np.concatenate(rows,axis=1)
def hfields(b,controls,units):
    R=controls[1:].reshape(3,C).T;weights=np.array([units[0]**2,units[0]*units[1],units[1]**2]);return np.array([(v@R)*weights for v in b.b])
def metric(g,b,controls,units):
    H=hfields(b,controls,units)[0];a=(1+controls[0])*g.copy()
    a[:,0,0]+=H[:,0];a[:,0,1]+=H[:,1];a[:,1,0]+=H[:,1];a[:,1,1]+=H[:,2]
    return a
def intrinsic(z,g,b,controls,units):
    H=hfields(b,controls,units);G=metric(g,b,controls,units);den=np.linalg.det(G)
    if np.min(np.linalg.eigvalsh(G))<=0:raise ArithmeticError('nonpositive proposed static metric')
    inv=np.linalg.inv(G);hv=z[:,3:6];T=z[:,1:3];gamma=(1+controls[0])*(hv@T.swapaxes(1,2));dx,dy=H[1:3]
    gamma[:,0,0]+=.5*dx[:,0];gamma[:,0,1]+=dx[:,1]-.5*dy[:,0]
    gamma[:,1,0]+=.5*dy[:,0];gamma[:,1,1]+=.5*dx[:,2]
    gamma[:,2,0]+=dy[:,1]-.5*dx[:,2];gamma[:,2,1]+=.5*dy[:,2]
    N=(1+controls[0])*(law.dot(hv[:,0],hv[:,2])-law.dot(hv[:,1],hv[:,1]))
    n=N+H[4,:,1]-.5*(H[5,:,0]+H[3,:,2]);raised=gamma@inv
    R=n-law.dot(raised[:,0],gamma[:,2])+law.dot(raised[:,1],gamma[:,1])
    return R/den,np.sqrt(den),raised
def curvature_rows(z,g,b,units,r):
    n=1+3*C;zero=np.zeros(n);K,area,G=intrinsic(z,g,b,zero,units);inv=np.linalg.inv(g)
    mk=K>0;dK=np.empty((len(K),n));mass=np.empty(n);dK[:,0]=-K;mass[0]=0
    for j in range(1,n):
        e=zero.copy();e[j]=1;H=hfields(b,e,units);dx,dy=H[1:3];ds=H[0]
        M=np.empty_like(g);M[:,0,0]=ds[:,0];M[:,0,1]=M[:,1,0]=ds[:,1];M[:,1,1]=ds[:,2]
        dc=np.zeros_like(G)
        dc[:,0,0]=.5*dx[:,0];dc[:,0,1]=dx[:,1]-.5*dy[:,0]
        dc[:,1,0]=.5*dy[:,0];dc[:,1,1]=.5*dx[:,2]
        dc[:,2,0]=dy[:,1]-.5*dx[:,2];dc[:,2,1]=.5*dy[:,2]
        dR=H[4,:,1]-.5*(H[5,:,0]+H[3,:,2])-law.dot(dc[:,0],G[:,2])-law.dot(dc[:,2],G[:,0])+2*law.dot(dc[:,1],G[:,1])
        dR+=np.einsum('ni,nij,nj->n',G[:,0],M,G[:,2])-np.einsum('ni,nij,nj->n',G[:,1],M,G[:,1])
        tr=np.einsum('nij,nji->n',inv,M)
        dK[:,j]=dR/(area*area)-K*tr
        mass[j]=np.mean(area*mk*(dK[:,j]+.5*K*tr))
    probe=np.sin(.37*np.arange(n));probe/=np.max(abs(probe));h=2.e-6
    kp,_,_=intrinsic(z,g,b,h*probe,units);km,_,_=intrinsic(z,g,b,-h*probe,units)
    err=np.max(abs(r*r*((kp-km)/(2*h)-dK@probe)))
    if err>1.e-4:raise ArithmeticError('true intrinsic curvature variation failed centered check: '+str(err))
    return r*r*K,r*r*dK,np.mean(area*np.maximum(K,0)),mass,err
def clock(times,t):
    i=min(len(times)-2,max(0,int(np.searchsorted(times,t,side='right')-1)))
    return i,(t-times[i])/(times[i+1]-times[i])
def at(Q,t):
    i=min(len(Q)-2,int(t));u=t-i;return affine.matrix(((1-u)*Q[i]+u*Q[i+1])/U)
def data(K,ref,w,c,Q,sites,times,frames,units):
    B,b,_,g=coframe(sites,ref,w,c,1);W=np.linalg.inv(np.linalg.cholesky(g))
    ret=[]
    for t in frames:
        T=affine.frames(K,t,B);Z=W@T;P=at(Q,t);G=T@P@T.swapaxes(1,2);vv=Z@P@Z.swapaxes(1,2)
        e,vec=np.linalg.eigh(vv);i,u=clock(times,t)
        for side in (0,1):
            ids=np.argsort(e[:,side] if side==0 else -e[:,side])[:42]
            v=(vec.swapaxes(1,2)@W)[ids,side];z=(v[:,None,:]@T[ids])[:,0]
            hg=material_rows(g[ids],v,b.b[0][ids],units)
            qv=np.einsum('ni,aij,nj->na',z,dirs,z);act=np.einsum('ni,nij,nj->n',v,G[ids],v)
            rate=np.zeros((len(v),len(times),len(dirs)));rate[:,i]=(1-u)*qv;rate[:,i+1]=u*qv
            ret.append((side,hg,rate.reshape(len(v),-1),act))
    return ret
def perform(rows,curv,times,trust):
    k,dk,total,dm,_=curv;nh=1+3*C;ns=len(times)*len(dirs);d=nh+ns
    ci=np.zeros((2*len(k)+1,d));ci[:len(k),:nh]=dk;ci[len(k):-1,:nh]=-dk;ci[-1,:nh]=-dm
    bi=np.r_[.9989-k,.9989+k,total-4*np.pi-.25]
    bounds=[(-.10,.15)]+[(-trust,trust)]*(3*C)
    for i in range(len(times)):bounds+=([(0.,0.)] if i==0 else [(0.,.034)])*len(dirs)
    a=0.;b=.50;best=None
    for _ in range(14):
        e=(a+b)/2;arr=[ci];rhs=[bi]
        for side,h,z,p in rows:
            sign=1 if side==0 else -1;kappa=1-e if side==0 else 1+e
            arr.append(sign*np.c_[kappa*h,-z]);rhs.append(sign*(p-kappa*h[:,0]))
        res=linprog(np.r_[np.zeros(nh),np.full(ns,1.e-3)],A_ub=csr_matrix(np.vstack(arr)),b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
        if res.success:b=e;best=res.x
        else:a=e
    if best is None:return None
    return b,best[:nh],best[nh:].reshape(len(times),len(dirs))
def realized(Q,times,world,gain):
    inc=np.empty((len(Q),len(dirs)),dtype=np.int64)
    for j in range(len(dirs)):inc[:,j]=np.rint(gain*U*np.interp(np.arange(len(Q)),times,world[:,j])).astype(np.int64)
    if np.min(inc)<0 or np.any(inc[0]):raise ValueError('nonexpansive-radius spatial cone lost')
    return Q+affine.entries(np.einsum('ta,aij->tij',inc,dirs))
def prices(K,ref,w,c,Q0,Q1,controls,units,sites,hq):
    B,b,_,g=coframe(sites,ref,w,c,1);metric0=metric(g,b,controls,units);W=np.linalg.inv(np.linalg.cholesky(metric0))
    sh=(39,43);hb,hbasis,_,hg=coframe(hq,ref,w,c,1);ht=np.zeros((len(hg),2,3));ht[:,:,:2]=np.linalg.cholesky(metric(hg,hbasis,controls,units));HH=Periods(ht.reshape(*sh,2,3)).H;hw=np.linalg.inv(np.linalg.cholesky(HH/np.sqrt(np.linalg.det(HH))))
    ans=[dict(lower=2.,upper=0.,period=0.,worst=[None,None]) for _ in range(2)]
    def one(k,u,T):
        t=4*(k+u);Z=W@T
        for j,P in enumerate((Q0,Q1)):
            pp=at(P,t);m=Z@pp@Z.swapaxes(1,2);a,b,c0=m[:,0,0],m[:,0,1],m[:,1,1];mid=(a+c0)/2;rad=np.hypot((a-c0)/2,b);lower,upper=mid-rad,mid+rad;rec=ans[j]
            imin=int(np.argmin(lower));imax=int(np.argmax(upper))
            if lower[imin]<rec['lower']:rec['lower']=float(lower[imin]);rec['worst'][0]=[k,u,sites[imin].tolist()]
            if upper[imax]>rec['upper']:rec['upper']=float(upper[imax]);rec['worst'][1]=[k,u,sites[imax].tolist()]
    old=None
    for k in range(len(K)):
        curr=B.jets(K[k]/law.DEN)[:,1:3];one(k,0.,curr)
        if old is not None:
            for u in (.137,.25,.5,.75,.871):one(k-1,u,(1-u)*old+u*curr)
        if k%13==0 or k==len(K)-1:
            t0=hb.jets(K[k]/law.DEN)[:,1:3].reshape(*sh,2,3)
            for j,Q in enumerate((Q0,Q1)):ans[j]['period']=max(ans[j]['period'],affine.logp(t0@np.linalg.cholesky(at(Q,4*k)),hw)[0])
        old=curr
    for rec in ans:rec['peak']=max(1-rec['lower'],rec['upper']-1)
    return ans
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    paid=json.loads((p/PRICE).read_text());j=paid['selected'];candidate=paid['candidates'][j];oldgeom=candidate['endpoint']
    parent=json.loads((p/REPORT).read_text());pr=parent['trials'][parent['selected']]
    if not paid['finished'] or paid['source']!=RUN or paid['source_sha256']!=HASH or not oldgeom['valid'] or pr['tube']['remaining_box_counts']!=[0,0] or set(pr['tube']['certified_slabs'])!=set(range(435)):raise ValueError('original free-terminal physical field is incomplete')
    world=json.loads((p/law.parent.OUT).read_text())
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];prod=tuple(int(z[s]) for s in ('weight_eighths','scalar_numerator','scalar_denominator'))
        if not np.array_equal(clock,z['clock']) or not np.array_equal(ref,z['reference_controls']) or int(z['choice'])!=parent['selected']:raise ValueError('different underlying material law')
    with np.load(p/MATRIX,allow_pickle=False) as z:
        Q=z['matrices'];beta=int(z['initial_scalar_numerator']);rolling=z['rational_rolling_bounds']
        if int(z['choice'])!=j or int(z['source'])!=RUN or int(z['matrix_denominator'])!=U or not np.array_equal(clock,z['clock']) or Q.shape!=(1741,6) or rolling.shape!=(1741,3):raise ValueError('different ellipsoid parameters')
    if any(hi>2*lo-beta or lo<=0 or delta!=1 for lo,hi,delta in rolling):raise ValueError('old physical rolling cone certificate changed')
    w=prod[0]/8;c=prod[1]/prod[2];r=float(arb(oldgeom['D']))/10
    sh=(71,79);cg=law.grid(sh,.399);_,cb,z,g=coframe(cg,ref,w,c,2)
    # Two exactly represented positive coordinate scales set the units of the three unknown tensor components.
    size=np.sqrt(np.median(np.diagonal(g,axis1=1,axis2=2),axis=0));units=2.**np.rint(np.log2(size))
    curv=curvature_rows(z,g,cb,units,r)
    worst=paid['rows'][j]['worst'];ts=np.unique(np.r_[np.arange(0,1741,90),1740,*[x[0] for x in worst]])
    frames=np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2,np.arange(0,1741,29)])
    qhot=[]
    for row in paid['rows']:
        for t,x,y in row['worst']:
            for a in (-.003,0,.003):
                for b in (-.003,0,.003):qhot.append(np.mod([x+a,y+b],1))
    sites=np.unique(np.vstack([law.grid((41,43),.377),law.grid((27,31),.77),qhot]),axis=0)
    rows=data(K,ref,w,c,Q,sites,ts,frames,units);models=[];finer=law.grid((97,101),.527);_,db,dz,dg=coframe(finer,ref,w,c,2)
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);hq=law.grid((39,43),.421)
    ports=terminal.data(K,world,pr['endpoint']);attempt=[];out=dict(finished=False,original_terminal_run=PARENT,original_terminal_zip=ARCHIVE,original_independent=paid['rows'][j],initial_scalar=beta,units=units.tolist(),curvature_derivative_difference=float(curv[-1]),models=models,trials=attempt,selected=None)
    def save():(o/OUT).write_text(json.dumps(out))
    print('full static curvature linearization',curv[-1],units,flush=True);save()
    for trust in (.035,.085,.18):
        solution=perform(rows,curv,ts,trust)
        if solution is None:continue
        objective,h,delta=solution;i=len(models);models.append(dict(trust=trust,objective=objective,physical_range=[float(delta.min()),float(delta.max())]));save()
        for gain in (1.,.5):
            Qn=realized(Q,ts,delta,gain);distinct=not np.array_equal(Qn,Q);hc=np.rint(UNIT*gain*h).astype(np.int64);df=hc/UNIT;ep=terminal.endpoints(Qn[-1],beta,ports)
            rec=dict(model=i,gain=gain,physical_change=distinct,endpoint=ep);idx=len(attempt);attempt.append(rec);save()
            if not ep['valid']:continue
            try:
                Kt,area,_=intrinsic(dz,dg,db,df,units)
            except ArithmeticError:continue
            # A further common multiplicative metric correction changes K inversely and leaves K dA unchanged.
            # Round the whole final tensor once. All stored coefficients refer to g and the original coordinate scales.
            ratio=max(1.,np.max(abs(Kt))*r*r/.9983)
            if ratio>1:
                df*=ratio;df[0]+=ratio-1;hc=np.rint(UNIT*df).astype(np.int64);df=hc/UNIT
                Kt,area,_=intrinsic(dz,dg,db,df,units)
            mass=float(np.mean(np.maximum(Kt,0)*area));kr=np.array([Kt.min(),Kt.max()])*r*r
            rec.update(radius_normalized_curvature=kr.tolist(),positive_curvature_quadrature=mass,tensor_integer=hc.tolist())
            a,b=prices(K,ref,w,c,Q,Qn,df,units,fine,hq)
            rec.update(parent_on_new_metric=a,changed_on_new_metric=b);save()
            print('same fixed full static tensor on old and changed physical matrix fields',idx,distinct,a,b,kr,mass,ep,flush=True)
            if distinct and max(abs(kr))<1 and mass>4*np.pi and b['peak']<paid['rows'][j]['peak']-1.e-8:
                old=out['selected'];priority=(b['peak']>=a['peak']-1.e-8,b['peak'])
                if old is None or priority<(attempt[old]['changed_on_new_metric']['peak']>=attempt[old]['parent_on_new_metric']['peak']-1.e-8,attempt[old]['changed_on_new_metric']['peak']):
                    out['selected']=idx
                    np.savez_compressed(o/PAR,metric_integer=hc,metric_denominator=UNIT,coordinate_units=units,static_grid=SH,initial_product=prod,matrices=Qn,matrix_denominator=U,original_matrices=Q,clock=clock,choice=idx,initial_scalar=beta,source=PARENT)
                    save()
    out['finished']=True;save()
if __name__=='__main__':main()
