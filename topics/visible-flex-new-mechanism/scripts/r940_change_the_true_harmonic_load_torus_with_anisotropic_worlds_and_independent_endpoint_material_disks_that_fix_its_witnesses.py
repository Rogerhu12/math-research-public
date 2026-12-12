"""Change the positive physical ellipsoid and independent endpoint material differentials on the fully covered harmonic-load torus."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import actual_harmonic_shape_loads as parent
from halfdensity_shape_loads import law,target
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP
from physical_ellipsoid_material_chart import UNIT,AXES,FORMS
OUT='independently_pinned_material_disks_and_physical_ellipsoids_on_the_harmonic_torus.json'
PAR='actual_harmonic_torus_independent_marked_chart_disk_controls_and_ellipsoids.npz'
NODES=np.array([0,1,3,18,55,98,146,196,237,270,283,302,335,370,397,420,430,434,435])
BAD=np.array([[(3+x)/97,(70+y)/101] for x,y in [(0.843231201171875,.48040771484375),(.74993896484375,.45989990234375),(.651397705078125,.24993896484375)]])
def clock(t):
    j=int(np.clip(np.searchsorted(NODES,t,side='right')-1,0,len(NODES)-2));u=(t-NODES[j])/(NODES[j+1]-NODES[j])
    return [(a,w) for a,w in ((j,1-u),(j+1,u)) if w]
def periodic(v):return v-np.floor(v+.5)
def separation(x,y):
    dif=[F(float(a))-F(float(b)) for a,b in zip(x,y)]
    return sum((v-(v+F(1,2)).__floor__())**2 for v in dif)
def small_witnesses(K,cap,original):
    pieces=original['weighted_marks']
    c=law.parent.certified
    for limit in [6,10,16,24,48,96,192,max(len(v['weights']) for v in pieces)]:
        q=[];w=[]
        for piece in pieces:
            weight=np.array(piece['weights'],dtype=np.int64);idx=np.argsort(-weight,kind='stable')[:limit];start=len(q)
            q.extend(np.array(piece['points'])[idx].tolist());w.append(dict(labels=list(range(start,len(q))),weights=weight[idx].tolist()))
        got=c.endpoints(K[0],K[-1],np.array(q),w,cap)
        if got['valid']:return np.unique(np.array(q),axis=0),dict(points=q,weighted=w,proof=got)
    raise ValueError('the unchanged physical donor did not reproduce a valid signed witness')
def disk_centers(K,d,white,marks):
    points=np.vstack([BAD,law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    W=white(points);B=law.Basis(points,*law.SH,1)
    scores=np.zeros(len(points))
    for t in np.unique(np.r_[NODES,[.9998779296875],np.arange(0,436,4)]):
        k=min(int(t),434);z=t-k
        a,b=law.eig(B.jets(((1-z)*K[k]+z*K[k+1])/d)[:,1:3],W)
        scores=np.maximum(scores,np.maximum(1-a,b-1))
    take=list(range(len(BAD)))+np.argsort(-scores,kind='stable').tolist()
    selected=[];radius=[]
    for i in take:
        point=points[i];dist=np.linalg.norm(periodic(marks-point),axis=1);m=int(dist.argmin())
        if dist[m]<.014:point=marks[m].copy()
        else:point=np.rint(point*2**26)/2**26
        if any(np.linalg.norm(periodic(point-z))<.053 for z in selected):continue
        limit=.039
        for j,other in enumerate(marks):
            if not np.array_equal(point,other):limit=min(limit,.86*np.linalg.norm(periodic(point-other)))
        for other,r in zip(selected,radius):limit=min(limit,.92*(np.linalg.norm(periodic(point-other))-r))
        R=np.floor(limit*2**20)/2**20
        if R<.005:continue
        if any(not np.array_equal(point,z) and separation(point,z)<=F(float(R))**2 for z in marks):raise ArithmeticError('a protected marker lies inside a disk')
        if any(separation(point,z)<=(F(float(R))+F(float(r)))**2 for z,r in zip(selected,radius)):raise ArithmeticError('closed supports overlap')
        selected.append(point);radius.append(R)
        if len(selected)>=42:break
    if len(selected)<3:raise ValueError('missing independent material disks')
    return np.array(selected),np.array(radius)
class DiskBasis:
    def __init__(self,q):
        d=periodic(q[:,None,:]-CENTERS[None,:,:]);s=np.sum(d*d,axis=2)/RADII**2;z=np.maximum(1-s,0);g=z**4
        value=g[:,:,None]*d
        self.b=[sparse.csr_matrix(value.reshape(len(q),-1))]
        for i in (0,1):
            deriv=-8*z[:,:,None]**3*d[:,:,i,None]*d/RADII[None,:,None]**2
            deriv[:,:,i]+=g
            self.b.append(sparse.csr_matrix(deriv.reshape(len(q),-1)))
    def jets(self,coeff):
        c=coeff.reshape(-1,2)
        return np.stack([z@c for z in self.b],axis=1)

def frame(K,d,t,q,B,W,x,order,scale2=1.):
    row=sum(w*x[j] for j,w in clock(t))/UNIT
    coeff=row[:NX].reshape(*SHAPE,2)
    P=scale2*np.eye(3)+np.einsum('s,sab->ab',row[NX:],FORMS)
    u=B.jets(coeff)
    material=np.eye(2)+u[:,1:3]
    k=min(int(t),len(K)-2);z=t-k
    X=law.Basis((q+u[:,0])%1,*law.SH,order).jets(((1-z)*K[k]+z*K[k+1])/d)
    T=X[:,1:3];white=W@material@T
    lam,v=np.linalg.eigh(white@P@white.swapaxes(-1,-2))
    return lam,v,X,T,material,P

def prices(K,d,x,q,W,times,scale2=1.):
    B=DiskBasis(q)
    lo=np.inf;hi=-np.inf;arg=[None,None]
    for t in times:
        lam,*_=frame(K,d,t,q,B,W,x,1,scale2)
        i=int(np.argmin(lam[:,0]));j=int(np.argmax(lam[:,1]))
        if lam[i,0]<lo:lo=float(lam[i,0]);arg[0]=[float(t),i,q[i].tolist()]
        if lam[j,1]>hi:hi=float(lam[j,1]);arg[1]=[float(t),j,q[j].tolist()]
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=arg)

def equations(K,d,q,W,x,times,scale2=1.,release_scale=False):
    B=DiskBasis(q);blocks=[];rhs=[]
    for t in times:
        ev,V,X,T,J,P=frame(K,d,t,q,B,W,x,2,scale2)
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
            A=np.zeros((len(ix),len(NODES)*WIDTH+1+int(release_scale)))
            if release_scale:A[:,-2]=sign*np.sum(y*y,axis=1)
            for j,weight in clock(t):
                A[:,j*WIDTH:(j+1)*WIDTH]+=weight*block
            A[:,-1]=-1;blocks.append(sparse.csr_matrix(A));rhs.extend(-error[ix])
    return sparse.vstack(blocks,format='csr'),np.asarray(rhs)


def main():
    global CENTERS,RADII,SHAPE,NX,WIDTH
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    hist=json.loads((p/parent.OUT).read_text())
    if not hist['finished'] or hist['selected']!=1:raise ValueError('wrong harmonic solution')
    row=hist['trials'][1];tube=row['tube']
    if not row['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('missing full physical tube')
    with np.load(p/parent.PAR,allow_pickle=False) as z:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product'];tau=z['clock'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if K.shape!=(436,97,101,3) or int(z['choice'])!=1 or sha!=str(z['world_sha256'].item()):raise ValueError('physical donor mismatch')
    law.DEN=d;law.parent.certified.DEN=d
    cap=F(*row['endpoint']['D_rational']);orig=json.loads((p/law.parent.OUT).read_text())
    marks,wit=small_witnesses(K,cap,orig)
    def W(q):return target(q,ref,rd,pr[0]/8,pr[1]/pr[2],f,fd)
    CENTERS,RADII=disk_centers(K,d,W,marks);SHAPE=(len(CENTERS),2);NX=4*len(CENTERS);WIDTH=NX+len(AXES)
    around=lambda radii,angles:np.vstack([(CENTERS+np.array([np.cos(a),np.sin(a)])*RADII[:,None]*r)%1 for r in radii for a in angles])
    train=np.vstack([BAD,CENTERS,marks,around([.29,.63],np.arange(4)*np.pi/2),law.grid((41,43),.37),law.grid((37,39),.71)])
    check=np.vstack([BAD,CENTERS,marks,around([.19,.42,.71,.92],np.arange(9)*2*np.pi/9),law.grid((53,59),.81),law.grid((43,47),.641)])
    times=np.unique(np.r_[NODES,np.arange(0,436,7),np.arange(.5,435,13),.9998779296875]);checktimes=np.unique(np.r_[times,np.arange(0,436,4),np.arange(.5,435,7)])
    T=W(train);C=W(check);x=np.zeros((len(NODES),WIDTH),np.int64);best=prices(K,d,x,check,C,checktimes)
    report=dict(finished=False,parent=HARM_RUN,archive=HARM_ZIP,source_control=sha,witness=wit,centers=CENTERS.tolist(),radii=RADII.tolist(),baseline=best,candidates=[],accepted=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();print('retained physical body and individually protected signed witnesses',len(marks),len(CENTERS),wit['proof']['signed'],best,flush=True)
    # Differentiate the actual compact material correction and physical anisotropy at an off-centre point cloud.
    probe=np.vstack([around([.28,.56],np.array([.19,1.41,3.27])),BAD]);pw=W(probe);pb=DiskBasis(probe);pt=149.25
    direct=np.rint(300*np.sin(.417*np.arange(x.size))).astype(np.int64).reshape(x.shape)
    ea=frame(K,d,pt,probe,pb,pw,x,1)[0];eb=frame(K,d,pt,probe,pb,pw,direct,1)[0];ec=frame(K,d,pt,probe,pb,pw,-direct,1)[0]
    op,_=equations(K,d,probe,pw,x,[pt]);expected=(op@np.r_[direct.ravel()/UNIT,0.]).ravel()
    obs=[];simple=[]
    for side,sign in ((0,-1),(1,1)):
        ix=np.argsort(-sign*(ea[:,side]-1))[:20];obs.extend(sign*(eb[ix,side]-ec[ix,side])/2)
        simple.extend(ea[ix,1]-ea[ix,0]>.001)
    if not np.any(simple):raise ValueError('missing simple physical eigenvalues in the derivative test')
    error=float(np.max(abs(np.array(obs)[simple]-expected[simple])))
    report['checked_derivative_absolute']=error;save()
    if error>1.0e-9:raise ArithmeticError(('actual disk directional derivatives',error))
    accepted=[];current=best['peak']
    for it,(dm,da) in enumerate(((.08,.008),(.16,.012),(.10,.008),(.06,.006))):
        A,b=equations(K,d,train,T,x,times);bounds=[]
        for j,node in enumerate(NODES):
            bounds.extend([(max(-dm,-.34-y/UNIT),min(dm,.34-y/UNIT)) for y in x[j,:NX]])
            bounds.extend([(0.,0.)]*len(AXES) if j in (0,len(NODES)-1) else [(max(-da,-y/UNIT),da) for y in x[j,NX:]])
        fit=linprog(np.r_[np.zeros(x.size),1.],A_ub=A,b_ub=b,bounds=bounds+[(0.,2.)],method='highs')
        if not fit.success:
            report['candidates'].append(dict(iteration=it,reason=fit.message));save();continue
        dx=fit.x[:-1].reshape(x.shape);win=None
        for gain in (1.,.5,.25,.125):
            a=x+np.rint(gain*dx*UNIT).astype(np.int64)
            if not np.any(a[:,NX:]):a[1:-1,NX]+=max(1,round(gain*.0001*UNIT))
            if np.max(abs(a[:,:NX]))*2>=UNIT or np.min(a[:,NX:])<0 or a[[0,-1],NX:].any():raise ValueError('invalid full chart or ellipsoid')
            price=prices(K,d,a,check,C,checktimes)
            rec=dict(iteration=it,gain=gain,spectrum=price,endpoint_difference=int(np.max(abs(a[0,:NX]-a[-1,:NX]))),physical_strength=int(a[:,NX:].max()))
            report['candidates'].append(rec);save()
            print('physical ellipsoid and independent endpoint disk differential',it,gain,price['peak'],price['arg'],rec['endpoint_difference'],flush=True)
            if price['peak']<current-1.e-9 and (win is None or price['peak']<win[0]):win=(price['peak'],a,price)
        if win is None:continue
        current,x,price=win;accepted.append(x.copy());report['accepted'].append(dict(iteration=it,spectrum=price));save()
        extra=np.array([v[2] for v in price['arg']]);train=np.vstack([train,extra]);T=W(train);times=np.unique(np.r_[times,[v[0] for v in price['arg']]])
    if accepted:
        q=np.vstack([check,around([.13,.38,.58,.81],np.arange(12)*np.pi/6+.09),law.grid((71,73),.219),law.grid((49,51),.561)])
        ts=np.unique(np.r_[np.arange(0,435.01,.5),.9998779296875]);V=W(q);baseline=prices(K,d,np.zeros_like(x),q,V,ts)
        report['fine_parent']=baseline;save()
        for j in reversed(range(len(accepted))):
            a=accepted[j];price=prices(K,d,a,q,V,ts);report['accepted'][j]['fine']=price;save()
            if price['peak']>=baseline['peak']-1.e-9:continue
            report['selected']=j;report['uniform_chart_lip']=[2*int(np.max(abs(a[:,:NX]))),UNIT]
            np.savez_compressed(o/PAR,coefficients=a,centers=CENTERS,radii=RADII,nodes=NODES,axes=AXES,unit=UNIT,clock=tau,base_control=sha,base_run=HARM_RUN,base_archive=HARM_ZIP,choice=j)
            save();break
    report['finished']=True;save();print('selected genuine harmonic world with independent endpoint registration',report['selected'],flush=True)
if __name__=='__main__':main()
