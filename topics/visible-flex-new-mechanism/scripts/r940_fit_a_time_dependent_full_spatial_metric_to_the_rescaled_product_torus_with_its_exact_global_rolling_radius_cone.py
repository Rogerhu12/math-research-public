"""Change the actual time-dependent spatial ellipsoids of the rescaled closed torus with a proved rolling radius."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from flint import arb,ctx
from harm_world import Periods
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window

OUT='global_spatial_ellipsoids_of_the_rescaled_product_torus_with_proved_diameter_tube_and_signed_witnesses.json'
PAR='integer_spatial_matrix_and_inverse_square_scale_on_every_quarter_of_the_closed_product_torus.npz'
U=1<<21
def coeff(v):
    x,y,z=np.moveaxis(v,-1,0)
    return np.stack([x*x,y*y,z*z,2*x*y,2*x*z,2*y*z],axis=-1)
def entries(P):
    return P[..., [0,1,2,0,0,1],[0,1,2,1,2,2]]
def matrix(v):
    a,b,c,d,e,f=np.moveaxis(v,-1,0)
    return np.stack([a,d,e,d,b,f,e,f,c],axis=-1).reshape(*a.shape,3,3)
def lohi_int(M):
    A=M.astype(object);I=np.eye(3,dtype=object);ev=np.linalg.eigvalsh(M.astype(float))
    def psd(B):
        a,b,c=B[0];_,d,e=B[1];f=B[2,2]
        return min(a,d,f,a*d-b*b,a*f-c*c,d*f-e*e,a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b)>=0
    l=int(np.floor(ev[0]))-1;h=int(np.ceil(ev[-1]))+1
    while not psd(A-l*I):l-=1
    while not psd(h*I-A):h+=1
    return l,h
def material(t,kn):
    i=min(len(kn)-2,max(0,int(np.searchsorted(kn,t,side='right')-1)))
    return i,(t-kn[i])/(kn[i+1]-kn[i])
def realized(kn,sol,beta,hd,free_end=False):
    beta_i=int(round(beta*U));D=int(hd[0]);net=[];proof=[]
    for h in range(len(hd)):
        i,z=material(h,kn);v=(1-z)*sol[i]+z*sol[i+1]
        P=np.rint(U*matrix(v)).astype(np.int64)
        delta=int(max(hd[max(0,h-1):min(len(hd),h+2)]))
        if h==0 or (h==len(hd)-1 and not free_end):P=np.eye(3,dtype=np.int64)*beta_i;l=u=beta_i
        else:
            l,u=lohi_int(P)
            extra=max(0,(delta*u-2*D*l+D*beta_i+2*D-delta-1)//(2*D-delta),1-l)
            if extra:P+=extra*np.eye(3,dtype=np.int64);l+=extra;u+=extra
        if l<=0 or delta*u>2*D*l-D*beta_i:raise ArithmeticError('continuous-segment affine rolling cone failed')
        net.append(entries(P));proof.append([int(l),int(u),delta])
    return np.array(net),beta_i,proof
def frames(K,tt,B):
    k=min(len(K)-2,int(tt//4));u=tt/4-k
    return B.jets(((1-u)*K[k]+u*K[k+1])/law.DEN)[:,1:3]
def logp(T,ref_inv):
    h=Periods(T);H=h.H;d=np.sqrt(np.linalg.det(H));m=ref_inv@H@ref_inv.T/d
    e,v=np.linalg.eigh(m);a=ref_inv.T@v[:,-1]
    S=np.outer(a,a)/(d*e[-1])-.5*np.linalg.inv(H)
    form=h.D@S@h.D.swapaxes(-1,-2)
    pressure=.5*np.einsum('...ij,...ij->...',form,h.C)[...,None,None]*h.inverse-h.density[...,None,None]*(h.inverse@form@h.inverse)
    J=T.swapaxes(-1,-2)@pressure@T;J=J.mean(axis=(0,1));g=entries(J);g[3:]*=2
    return float(np.log(e[-1])),g
class Rows:
    def __init__(self,N):self.N=N;self.index=[];self.col=[];self.val=[];self.rhs=[]
    def add(self,col,val,rhs):
        self.index.extend([len(self.rhs)]*len(col));self.col.extend(col);self.val.extend(val);self.rhs.append(float(rhs))
    def sparse(self):return coo_matrix((self.val,(self.index,self.col)),shape=(len(self.rhs),self.N)).tocsr()
def fit(kn,hd,unit,samples,hrows,trust,hweight,terminal=None):
    n=len(kn);beta=7*n;eps=beta+1;eta=beta+2;N=eta+1
    rows=Rows(N);eye=entries(np.eye(3));mats=np.tile(eye,(n,1));bounds=[]
    for i in range(n):
        bounds.extend([(float(v-trust),float(v+trust)) for v in eye]+[(.58,1.5)])
    bounds.extend([(.82,1.14),(0.,2.),(0.,2.)])
    for i in ((0,n-1) if terminal is None else (0,)):
        for k in range(6):
            for sg in (1,-1):rows.add([7*i+k,beta],[sg,-sg*eye[k]],0)
    if terminal is not None:
        for val,grad,target in terminal:
            rows.add([*range(7*(n-1),7*(n-1)+6),beta],[*(-grad),float(grad@eye)],float(val-target))
    cut=[]
    for i in range(n):
        d=max(hd[int(kn[max(0,i-1)]):int(kn[min(n-1,i+1)])+1])/hd[0]
        cut.append(float(d))
    def add_interp(i,u,c,slot,last,rhs):
        col=[*range(7*i,7*i+6),*range(7*i+7,7*i+13),slot]
        rows.add(col,[*((1-u)*c),*(u*c),last],rhs)
    for t,base,grad in hrows:
        i,u=material(t,kn);add_interp(i,u,grad,eta,-1.,grad@eye-base)
    history=[];best=None
    for niter in range(13):
        for i,P in enumerate(matrix(mats)):
            e,v=np.linalg.eigh(P);r=list(range(7*i,7*i+6))
            rows.add(r+[7*i+6],[*(-coeff(v[:,0])),1],0.)
            rows.add(r+[7*i+6,beta],[*(cut[i]*coeff(v[:,-1])),-2.,1.],0.)
        worst=0.
        for t,d,z in samples:
            j,u=material(t,kn);P=matrix((1-u)*mats[j]+u*mats[j+1]);ev,E=np.linalg.eigh((z@P)@z.swapaxes(1,2)/d)
            for k,sign in ((0,-1),(1,1)):
                loss=sign*(ev[:,k]-1);worst=max(worst,float(loss.max()));indices=np.argsort(loss)[-4:]
                V=np.einsum('pi,pij->pj',E[indices,:,k],z[indices]);dr=sign*coeff(V)
                for c in dr:add_interp(j,u,c,eps,-d,sign*d)
        cost=np.zeros(N);cost[eps]=1.;cost[eta]=hweight
        lp=linprog(cost,A_ub=rows.sparse(),b_ub=rows.rhs,bounds=bounds,method='highs')
        if not lp.success:break
        best=lp.x;new=best[:7*n].reshape(n,7)[:,:6];diff=np.max(np.abs(new-mats));mats=new
        history.append([worst,float(best[eps]),float(best[eta]),float(diff)])
        if diff<2.e-7 and niter>=3:break
    if best is None:return None
    return mats,float(best[beta]),history
def independent(K,hd,unit,all_nets,q,refH,w,c,reference=None):
    ref=K[[0,-1]] if reference is None else reference
    B=law.Basis(q,*law.SH,1);g,_=law.metric(B.jets(ref[0]/law.DEN),B.jets(ref[1]/law.DEN),w);white=np.linalg.inv(np.linalg.cholesky(c*g))
    hshape=(43,47);bh=law.Basis(law.grid(hshape,.423),*law.SH,1);probe=set(range(0,len(K),13))|{len(K)-1}
    rows=[dict(lower=2.,upper=0.,marked_period=0.,worst=[None,None]) for _ in all_nets]
    def price(t,Z,T0,idx):
        t0=min(len(hd)-2,int(np.floor(t)));u=t-t0;d=((1-u)*hd[t0]+u*hd[t0+1])/unit
        for j,net in enumerate(all_nets):
            P=matrix(((1-u)*net[t0]+u*net[t0+1])/U);G=Z@P@Z.swapaxes(1,2)/d
            a=G[:,0,0];b=G[:,0,1];c0=G[:,1,1];z=.5*(a+c0);r=np.hypot(.5*(a-c0),b)
            lo=z-r;hi=z+r;i=lo.argmin();k=hi.argmax();rec=rows[j]
            if lo[i]<rec['lower']:rec['lower']=float(lo[i]);rec['worst'][0]=[float(t),*q[i].tolist()]
            if hi[k]>rec['upper']:rec['upper']=float(hi[k]);rec['worst'][1]=[float(t),*q[k].tolist()]
            if idx:
                Q=T0@np.linalg.cholesky(P)
                rec['marked_period']=max(rec['marked_period'],logp(Q,refH)[0])
    previous=white@B.jets(K[0]/law.DEN)[:,1:3]
    for i in range(len(K)):
        current=white@B.jets(K[i]/law.DEN)[:,1:3]
        if i:
            for f in (.137,.25,.5,.75,.871):price(4*(i-1+f),(1-f)*previous+f*current,None,False)
        T=bh.jets(K[i]/law.DEN)[:,1:3].reshape(*hshape,2,3) if i in probe else None
        price(4*i,current,T,i in probe);previous=current
    for rec in rows:rec['peak']=max(1-rec['lower'],rec['upper']-1)
    return rows
def main():
    from actual_continuous_physical_scales import RUN,HASH,REPORT,PARAMETERS
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    prev=json.loads((p/REPORT).read_text());world=json.loads((p/law.parent.OUT).read_text());old=json.loads((p/law.OUT).read_text())
    if not prev['finished'] or prev['source']!=48956031723 or prev['zip']!='2ee72bb855324e511714bb9d9aa17bfcaf747291c870e10482cef14b6ba49d34' or not world['entire_tube'] or set(world['certified_slabs'])!=set(range(435)):raise ValueError('different physical scale family')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:K=z['controls'];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        hd=z['reciprocal_squared_scales'].astype(np.int64);unit=int(z['denominator'])
        if not np.array_equal(clock,z['clock']) or int(z['source'])!=law.RUN or str(z['source_sha256'])!=law.HASH or not np.array_equal(z['frozen_product'],prev['product']):raise ValueError('scale law changed')
    if len(hd)!=4*(len(K)-1)+1 or hd[0]!=hd[-1] or hd.min()<=0 or hd[0]!=hd.max():raise ValueError('macro endpoints or scale positivity lost')
    w=old['weight_eighths']/8;c=old['scalar_numerator']/old['scalar_denominator']
    dense=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);hot=[]
    for k,u,i in old['independent_parent']['arg']:hot.append(dense[i]);hot.append((dense[i]+.002)%1)
    q=np.vstack([law.grid((39,43),.337),law.grid((31,37),.691),hot]);B=law.Basis(q,*law.SH,1)
    g,_=law.metric(B.jets(K[0]/law.DEN),B.jets(K[-1]/law.DEN),w);W=np.linalg.inv(np.linalg.cholesky(c*g))
    kn=np.unique(np.r_[np.arange(0,len(hd)-1,80),len(hd)-1,*[4*int(a[0]) for a in old['independent_parent']['arg']]]).astype(int)
    samples=[]
    for t in np.unique(np.r_[kn,np.arange(0,len(hd)-1,19),[(kn[i]+kn[i+1])/2 for i in range(len(kn)-1)]]):
        samples.append([float(t),float(np.interp(t,np.arange(len(hd)),hd/unit)),W@frames(K,t,B)])
    def href(shape,offset):
        b=law.Basis(law.grid(shape,offset),*law.SH,1);g,_=law.metric(b.jets(K[0]/law.DEN),b.jets(K[-1]/law.DEN),w)
        E=np.zeros((len(g),2,3));E[:,:,:2]=np.linalg.cholesky(c*g);P=Periods(E.reshape(*shape,2,3));H=P.H/np.sqrt(np.linalg.det(P.H));return b,np.linalg.inv(np.linalg.cholesky(H))
    sh=(37,41);bh,h0=href(sh,.339);hrows=[]
    for t in kn:
        H,gr=logp(frames(K,t,bh).reshape(*sh,2,3),h0);hrows.append((t,H,gr))
    tcheck=max(hrows,key=lambda row:row[1]);Tcheck=frames(K,tcheck[0],bh).reshape(*sh,2,3)
    if tcheck[1]<1.e-5:raise ArithmeticError('period derivative check is at a multiple eigenvalue')
    hstep=2.e-5;fd=[]
    for vec in np.eye(6):
        E=matrix(vec)
        plus=logp(Tcheck@np.linalg.cholesky(np.eye(3)+hstep*E),h0)[0]
        minus=logp(Tcheck@np.linalg.cholesky(np.eye(3)-hstep*E),h0)[0]
        fd.append(abs((plus-minus)/(2*hstep)-tcheck[2]@vec))
    if max(fd)>5.e-5:raise ArithmeticError('marked-period finite difference failed '+str(fd))
    laws=[np.tile(entries(np.eye(3,dtype=np.int64))*U,(len(hd),1))];proofs=[None];models=[]
    for trust,weight in ((.055,0.),(.095,.4),(.14,1.05)):
        out=fit(kn,hd,unit,samples,hrows,trust,weight)
        if out is None:continue
        mats,beta,history=out
        for amount in (1.,.375):
            v,bi,pf=realized(kn,(1-amount)*entries(np.eye(3))+amount*mats,1-amount+amount*beta,hd)
            if any(np.array_equal(v,prior) for prior in laws):continue
            laws.append(v);proofs.append((bi,pf));models.append(dict(trust=trust,weight=weight,fraction=amount,history=history))
    _,hf=href((43,47),.423);rows=independent(K,hd,unit,laws,dense,hf,w,c)
    active=[i for i in range(1,len(laws)) if rows[i]['peak']<rows[0]['peak']-1.e-8]
    pick=min(active,key=lambda i:rows[i]['peak'],default=None)
    ret=dict(finished=pick is None,source=RUN,zip=HASH,selected=pick,rows=rows,models=models,parent_proposed_tensor_window=prev['bound'],six_period_derivative_errors=fd,new_signed_witnesses=world['endpoint']['signed'])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('spatial ellipsoid full tensor and true marked periods',pick,[(v['peak'],v['marked_period']) for v in rows],flush=True)
    if pick is None:return
    Q=laws[pick];bi,pf=proofs[pick];r=F(int(bi)*unit,U*int(hd[0]));sc=(arb(r.numerator)/r.denominator).sqrt()
    cap=F(*world['endpoint']['D_rational']);D=sc*arb(cap.numerator)/cap.denominator
    v=rows[pick]['peak'];oldlat=max(F(int(prev['old_exact_lower'][0]),int(prev['old_exact_lower'][1])),F(0))
    goal=min(float(oldlat),float(F(*prev['bound']))) if prev['complete'] else float(oldlat)
    eps=F(int(np.ceil((v+.67*(goal-v) if goal>v+.003 else v+.011)*512)),512)
    if eps<=0 or eps>=1:raise ValueError('unusable scale-affine metric tolerance')
    np.savez_compressed(o/PAR,matrices=Q,matrix_denominator=U,reciprocal_squared_scales=hd,scale_denominator=unit,clock=clock,endpoint_matrix_numerator=bi,rational_rolling_bounds=np.array(pf),source=RUN,choice=pick)
    ret.update(diameter_upper=str(D.upper()),rolling_radius_lower=str((D/10).lower()),unmarked_lower=str((sc*arb(world['endpoint']['image'])).lower()),frozen_tolerance=[eps.numerator,eps.denominator]);save()
    v,l,left=complete_window(K,K[[0,-1]],F(old['weight_eighths'],8),F(old['scalar_numerator'],old['scalar_denominator']),eps,reciprocal=hd/unit,affine=Q/U)
    ret.update(finished=True,complete=left==0,visits=v,leaves=l,remaining=left,below_original=left==0 and eps<oldlat);save()
    print('full affine rolling movie and continuous frozen tensor',pick,eps,v,l,left,flush=True)
if __name__=='__main__':main()
