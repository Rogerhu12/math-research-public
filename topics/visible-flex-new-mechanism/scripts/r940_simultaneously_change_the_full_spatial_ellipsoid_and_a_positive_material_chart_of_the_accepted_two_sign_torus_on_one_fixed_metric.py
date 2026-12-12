"""Change the actual image by an anisotropic affine map and the full material chart on the same physical clock."""
from pathlib import Path
from fractions import Fraction
import hashlib,json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from spatial_patch_blend import law,target
from actual_two_new_physical_tori import REPORT,PARAMETERS,RUN,ZIP

OUT='physical_ellipsoid_and_common_endpoint_material_chart_on_the_complete_spatial_blend_torus.json'
PAR='positive_physical_ellipsoids_and_registered_material_charts_over_the_full_accepted_torus.npz'
NODES=np.array([0,3,12,35,67,102,149,198,238,270,283,297,326,348,376,393,411,430,435])
SHAPE=(7,8)
UNIT=2**28
NCONTROL=np.prod(SHAPE)
NX=2*NCONTROL
AXES=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],int)
FORMS=np.eye(3)+AXES[:,:,None]*AXES[:,None,:]/np.sum(AXES**2,axis=1)[:,None,None]
WIDTH=NX+len(AXES)

def clock(t):
    lo=int(np.clip(np.searchsorted(NODES,t,side='right')-1,0,len(NODES)-2))
    u=(t-NODES[lo])/(NODES[lo+1]-NODES[lo])
    return [(j,w) for j,w in ((lo,1-u),(lo+1,u)) if w]

def proof(x):
    U=x[:,:NX].reshape(len(NODES),*SHAPE,2)
    if not np.array_equal(U[0],U[-1]) or x[0,NX:].any() or x[-1,NX:].any() or np.min(x[:,NX:])<0:raise ValueError('incompatible endpoints or physical cone')
    bounds=SHAPE[0]*np.max(abs(U-np.roll(U,1,axis=1)),axis=(1,2))+SHAPE[1]*np.max(abs(U-np.roll(U,1,axis=2)),axis=(1,2))
    return int(bounds.max())

def frame(K,d,t,q,B,W,x,order):
    row=sum(w*x[j] for j,w in clock(t))/UNIT
    coeff=row[:NX].reshape(*SHAPE,2)
    P=np.eye(3)+np.einsum('s,sab->ab',row[NX:],FORMS)
    u=B.jets(coeff)
    material=np.eye(2)+u[:,1:3]
    k=min(int(t),len(K)-2);z=t-k
    X=law.Basis((q+u[:,0])%1,*law.SH,order).jets(((1-z)*K[k]+z*K[k+1])/d)
    T=X[:,1:3];white=W@material@T
    lam,v=np.linalg.eigh(white@P@white.swapaxes(-1,-2))
    return lam,v,X,T,material,P

def prices(K,d,x,q,W,times):
    B=law.Basis(q,*SHAPE,1)
    lo=np.inf;hi=-np.inf;arg=[None,None]
    for t in times:
        lam,*_=frame(K,d,t,q,B,W,x,1)
        i=int(np.argmin(lam[:,0]));j=int(np.argmax(lam[:,1]))
        if lam[i,0]<lo:lo=float(lam[i,0]);arg[0]=[float(t),i,q[i].tolist()]
        if lam[j,1]>hi:hi=float(lam[j,1]);arg[1]=[float(t),j,q[j].tolist()]
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=arg)

def equations(K,d,q,W,x,times):
    B=law.Basis(q,*SHAPE,1);blocks=[];rhs=[]
    for t in times:
        ev,V,X,T,J,P=frame(K,d,t,q,B,W,x,2)
        for side,sign in ((0,-1),(1,1)):
            error=sign*(ev[:,side]-1);ix=np.argsort(-error)[:20]
            v=np.einsum('bi,bij->bj',V[ix,:,side],W[ix]);s=np.einsum('bi,bij->bj',v,J[ix])
            y=np.einsum('bi,bij->bj',s,T[ix]);Py=y@P
            b,b1,b2=[z[ix].toarray() for z in B.b]
            db=v[:,0,None]*b1+v[:,1,None]*b2
            fixed=np.einsum('qij,qj->qi',T[ix],Py)
            H=np.stack([X[ix,3:5],X[ix,4:6]],axis=1)
            shifts=np.einsum('qi,qijc,qc->qj',s,H,Py)
            chart=2*(db[:,:,None]*fixed[:,None,:]+b[:,:,None]*shifts[:,None,:])
            image=np.einsum('qi,sij,qj->qs',y,FORMS,y)
            block=sign*np.column_stack([chart.reshape(len(ix),NX),image])
            A=np.zeros((len(ix),len(NODES)*WIDTH+1))
            for j,weight in clock(t):
                A[:,j*WIDTH:(j+1)*WIDTH]+=weight*block
            A[:,-1]=-1;blocks.append(sparse.csr_matrix(A));rhs.extend(-error[ix])
    return sparse.vstack(blocks,format='csr'),np.asarray(rhs)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    hist=json.loads((p/REPORT).read_text());sel=hist['selected'];row=hist['trials'][sel]
    if sel!=0 or not hist['finished'] or not row['endpoint']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:raise ValueError('the chosen full rolling surface is required')
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);prod=z['initial_product'];tau=z['clock'];sh=str(z['world_sha256'].item())
        if len(K)!=436 or sel!=int(z['choice']) or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=sh:raise ValueError('the physical packet does not match')
    w=prod[0]/8;c=prod[1]/prod[2]
    def W(q):return target(q,ref,rd,w,c,f,fd)
    prefix=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    marks=np.asarray([prefix[4962],(prefix[4006]+[-.002,.002])%1,law.grid((47,43),.529)[11093-(len(prefix)+36+54)],[(3+.6800537109375)/97,(70+.2445068359375)/101]])
    tail=np.vstack([[(z+[a,b])%1 for a in [-.002,0,.002] for b in [-.002,0,.002]] for z in marks])
    train=np.vstack([law.grid((39,43),.337),law.grid((33,35),.723),tail])
    check=np.vstack([law.grid((53,57),.639),law.grid((41,47),.123),tail])
    times=np.unique(np.r_[NODES,np.arange(0,436,8),np.arange(.5,435,17),[.999755859375]])
    checktime=np.unique(np.r_[times,np.arange(0,436,4),np.arange(.5,435,9)])
    T=W(train);C=W(check);x=np.zeros((len(NODES),WIDTH),np.int64)
    base=prices(K,d,x,check,C,checktime);cur=base['peak']
    rr=dict(finished=False,parent=RUN,archive=ZIP,physical_control_sha=sh,baseline=base,candidates=[],accepted=[],selected=None,transfer=dict(donor_rolling_intervals=435,D_rational=row['endpoint']['D_rational'],signed=row['endpoint']['signed'],image=row['endpoint']['image']))
    def save():(o/OUT).write_text(json.dumps(rr))
    save();accepted=[]
    # Test both contributions on a literal moving frame. The perturbations are exact dyadic controls.
    sites=train[::max(1,len(train)//82)];test_w=W(sites);test_b=law.Basis(sites,*SHAPE,1)
    tcheck=149.5
    Acheck,_=equations(K,d,sites,test_w,x,[tcheck])
    di=np.rint(450*np.sin(.391*np.arange(x.size))).astype(np.int64).reshape(x.shape)
    before=frame(K,d,tcheck,sites,test_b,test_w,x,1)[0]
    plus=frame(K,d,tcheck,sites,test_b,test_w,di,1)[0];minus=frame(K,d,tcheck,sites,test_b,test_w,-di,1)[0]
    finite=[];simple=[]
    for side,sign in ((0,-1),(1,1)):
        ix=np.argsort(-(sign*(before[:,side]-1)))[:20]
        finite.extend(sign*(plus[ix,side]-minus[ix,side])*.5)
        simple.extend(before[ix,1]-before[ix,0]>.0001)
    linear=Acheck@np.r_[di.ravel()/UNIT,0.]
    err=float(max(abs((np.asarray(finite)-linear)[simple])))
    if err>1.e-9:raise ArithmeticError(('incorrect joint physical and material derivative',err))
    rr['centered_derivative_absolute_error']=err;save()
    EQ=sparse.lil_matrix((NX,len(NODES)*WIDTH+1))
    for i in range(NX):EQ[i,i]=1;EQ[i,(len(NODES)-1)*WIDTH+i]=-1
    for iteration,(dm,da) in enumerate(((.004,.004),(.009,.009),(.007,.008),(.005,.006),(.003,.004))):
        A,b=equations(K,d,train,T,x,times);bounds=[]
        for j,node in enumerate(NODES):
            bounds.extend([(-dm,dm)]*NX)
            if j in (0,len(NODES)-1):bounds.extend([(0.,0.)]*len(AXES))
            else:bounds.extend([(max(-da,-float(a)/UNIT),da) for a in x[j,NX:]])
        sol=linprog(np.r_[np.zeros(x.size),1.],A_ub=A,b_ub=b,A_eq=EQ.tocsr(),b_eq=np.zeros(NX),bounds=bounds+[(0.,2.)],method='highs')
        if not sol.success:
            rr['candidates'].append(dict(iteration=iteration,solver=sol.message));save();continue
        delta=sol.x[:-1].reshape(x.shape)
        chosen=None
        for gain in (1.,.5,.25):
            z=x+np.rint(gain*delta*UNIT).astype(np.int64)
            if np.array_equal(z,x):continue
            # A genuine anisotropic interior image can use the same exact geometric transfer.
            if not z[:,NX:].any():z[1:-1,NX]+=max(1,round(gain*.0001*UNIT))
            lip=proof(z)
            if lip>=UNIT:continue
            test=prices(K,d,z,check,C,checktime)
            record=dict(iteration=iteration,gain=gain,chart_lipschitz_numerator=lip,spectral=test,max_image_coefficient=int(z[:,NX:].max()))
            rr['candidates'].append(record);save()
            print('actual anisotropic world, common endpoint chart and independent metric',iteration,gain,lip/UNIT,test,flush=True)
            if test['peak']<cur-2.e-9 and (chosen is None or test['peak']<chosen[0]):chosen=(test['peak'],z.copy(),test)
        if chosen:
            cur,x,test=chosen;accepted.append(x.copy());rr['accepted'].append(dict(iteration=iteration,peak=cur))
            new=np.asarray([a[2] for a in test['arg']]);train=np.vstack([train,new]);T=W(train);times=np.unique(np.r_[times,[a[0] for a in test['arg']]])
    if accepted:
        fine=np.vstack([prefix,tail,law.grid((47,43),.529),law.grid((49,51),.563)])
        grid=np.unique(np.r_[np.arange(0,435.01,.5),.999755859375]);white=W(fine)
        reference=prices(K,d,np.zeros_like(x),fine,white,grid);rr['fine_donor']=reference;save()
        for j in range(len(accepted)-1,-1,-1):
            z=accepted[j];price=prices(K,d,z,fine,white,grid)
            rr['accepted'][j]['fine']=price;save()
            if price['peak']>=reference['peak']-2.e-10:continue
            rr['selected']=j;rr['positive_chart_exact']=[proof(z),UNIT]
            world=np.einsum('js,sab->jab',z[:,NX:]/UNIT,FORMS);ev=np.linalg.eigvalsh(world)
            rr['image_anisotropy_on_knots']=float((ev[:,-1]-ev[:,0]).max())
            np.savez_compressed(o/PAR,coefficients=z,unit=UNIT,nodes=NODES,material_shape=SHAPE,physical_axes=AXES,base_control_sha=sh,base_run=RUN,base_zip=ZIP,clock=tau,choice=j)
            save();break
    rr['finished']=True;save();print('selected new rolling ellipsoid and material chart',rr['selected'],rr.get('positive_chart_exact'),flush=True)
if __name__=='__main__':main()
