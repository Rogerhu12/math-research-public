"""Fit a marked material diffeomorphism and true spatial ellipsoids on the certified crossover and its one held metric."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
import numpy as np
from flint import ctx
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csr_matrix
import physical_product_coframe_update as law
import rolling_spatial_ellipsoid as affine
import actual_free_terminal_driver as endpoint
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
SH=(7,9);C=SH[0]*SH[1];D=1<<25;U=affine.U
I3=np.eye(3);I6=affine.entries(I3)
axes=np.array([[1.,0,0],[0,1.,0],[0,0,1.],[1,1,0],[1,0,1],[0,1,1.],[1,-1,0],[1,0,-1],[0,1,-1.]])
axes/=np.linalg.norm(axes,axis=1)[:,None]
dirs=np.array([I3+np.outer(v,v) for v in axes]+[2*I3-np.outer(v,v) for v in axes])
NJ=len(dirs);BLOCK=2*C+NJ
OUT='full_material_and_spatial_forms_on_the_positive_conformal_metric_of_the_physical_crossover.json'
PAR='positive_periodic_material_shears_and_true_spatial_matrices_on_the_fixed_log_tensor.npz'

def weights(kn,t):
    i=min(len(kn)-2,max(0,int(np.searchsorted(kn,t,side='right')-1)));u=(t-kn[i])/(kn[i+1]-kn[i])
    return i,u

def coeffs(coef,kn,t):
    i,u=weights(kn,t);return (1-u)*coef[i]+u*coef[i+1]

def mapjets(q,cf,first=None):
    initial=law.Basis(q,*SH,1) if first is None else first
    h=initial.jets(cf[0].reshape(*SH));q1=q.copy();q1[:,0]=(q1[:,0]+h[:,0,0])%1.
    v=law.Basis(q1,*SH,1).jets(cf[1].reshape(*SH));q2=q1.copy();q2[:,1]=(q2[:,1]+v[:,0,0])%1.
    fx,fy=h[:,1,0],h[:,2,0];gx,gy=v[:,1,0],v[:,2,0];J=np.empty((len(q),2,2))
    J[:,0,0]=1+fx;J[:,0,1]=(1+fx)*gx;J[:,1,0]=fy;J[:,1,1]=1+gy+fy*gx
    return q2,J

def target(q,ref,rd,w,c,f,fd):
    B=law.Basis(q,*law.SH,1);g,_=law.metric(B.jets(ref[0]/rd),B.jets(ref[1]/rd),w)
    log=law.Basis(q,*f.shape,0).jets(f/fd)[:,0,0]
    return np.linalg.inv(np.linalg.cholesky(c*g))*np.exp(-log[:,None,None]/2)

def at(K,t,den):
    i=min(len(K)-2,int(t));u=t-i;return ((1-u)*K[i]+u*K[i+1])/den

def addrows(q,W,kn,frames,K,den,marks):
    small=law.Basis(q,*SH,1);large=law.Basis(q,*law.SH,2)
    m=len(kn)*BLOCK;n=m+2;rr=[];cc=[];vv=[];rhs=[]
    def add(t,M,globalbeta,endcol,bound):
        i,u=weights(kn,t);row,col=np.nonzero(M);offset=len(rhs);a=M[row,col]
        rr.extend([row+offset,row+offset,np.arange(len(M))+offset,np.arange(len(M))+offset])
        cc.extend([i*BLOCK+col,(i+1)*BLOCK+col,np.full(len(M),m,dtype=int),np.full(len(M),m+1,dtype=int)])
        vv.extend([(1-u)*a,u*a,globalbeta,endcol]);rhs.extend(bound)
    for t in frames:
        z=large.jets(at(K,t,den));T=z[:,1:3];Z=W@T;ev,V=np.linalg.eigh(Z@Z.swapaxes(1,2))
        for side,sg in ((0,-1.),(1,1.)):
            ids=np.argsort(sg*ev[:,side])[-21:];v=(V[ids,:,side,None].swapaxes(1,2)@W[ids])[:,0];tv=(v[:,None]@T[ids])[:,0]
            basis=[b[ids].toarray() for b in small.b];direction=v[:,0,None]*basis[1]+v[:,1,None]*basis[2];fields=[]
            for j,(xx,yy) in enumerate(((3,4),(4,5))):
                hv=v[:,0,None]*z[ids,xx]+v[:,1,None]*z[ids,yy]
                fields.append(2*(law.dot(tv,hv)[:,None]*basis[0]+law.dot(tv,T[ids,j])[:,None]*direction))
            world=np.einsum('ni,aij,nj->na',tv,dirs,tv)
            add(t,sg*np.column_stack([*fields,world]),sg*law.dot(tv,tv),-np.ones(len(ids)),sg*(1-ev[ids,side]))
    A=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(len(rhs),n)).tocsr();A.eliminate_zeros()
    # Endpoints' two scalar displacement values vanish in the proposal. Integer rounding is checked by true rational reprojection below.
    aq=law.Basis(marks,*SH,0).b[0].toarray();eq=np.zeros((4*len(marks),n))
    for e,i in enumerate((0,len(kn)-1)):
        for a in range(2):eq[(2*e+a)*len(marks):(2*e+a+1)*len(marks),i*BLOCK+a*C:i*BLOCK+(a+1)*C]=aq
    return A,np.array(rhs),csr_matrix(eq)

def true_law(kn,x,gain):
    field=x[:-2].reshape(len(kn),BLOCK);bi=U+int(np.rint(U*gain*x[-2]))
    H=np.rint(D*gain*field[:,:2*C].reshape(len(kn),2,*SH)).astype(np.int64)
    bound=[]
    for j,n in enumerate(SH):bound.append(int(D+n*np.min(H[:,j]-np.roll(H[:,j],1,axis=j+1))))
    if min(bound)<=0 or bi<=0:raise ArithmeticError('rounded material map or initial spatial scale lost positivity')
    P=[];roll=[]
    for t in range(1741):
        amp=gain*coeffs(field[:,2*C:],kn,t/4)
        M=bi*np.eye(3,dtype=np.int64)+np.rint(U*np.einsum('a,aij->ij',amp,dirs)).astype(np.int64)
        if t==0:
            if np.max(abs(amp))>1e-12:raise ArithmeticError('non-scalar proposed start')
            M=bi*np.eye(3,dtype=np.int64);lo=hi=bi
        else:lo,hi=affine.lohi_int(M)
        fix=max(0,hi+bi-2*lo,1-lo)
        M=M+fix*np.eye(3,dtype=np.int64);lo+=fix;hi+=fix
        if lo<=0 or hi>2*lo-bi:raise ArithmeticError('full spatial rolling cone failed')
        P.append(affine.entries(M));roll.append([lo,hi,1])
    return H,np.array(P),bi,bound,np.array(roll)

def rational_map(q,h):
    cert=law.parent.certified;mk=cert.marks;x=[F(float(z)) for z in q];mk.N,mk.M=SH
    for k in range(2):
        a,b=mk.cardinal(x[0],SH[0]),mk.cardinal(x[1],SH[1])
        val=sum(w*v*int(h[k,i,j]) for i,w in a for j,v in b)/D
        x[k]=(x[k]+val)%1
    return x

def endpoint_pay(K,den,H,P,bi,raw,cap,unmarked):
    cert=law.parent.certified;mk=cert.marks
    def atmark(i,q):
        xy=rational_map(q,H[i]);mk.N,mk.M=law.SH
        return [endpoint.aa(v/den) for v in mk.exact_at(K[i],xy)]
    rows=[]
    for group in raw['weighted_marks']:
        pairs=[[atmark(i,q) for i in (0,-1)] for q in group['points']]
        rows.append((pairs,group['weights']))
    # These two terminal points lie on the same image because the periodic material charts are onto.
    mk.N,mk.M=law.SH;ends=[[endpoint.aa(v/den) for v in mk.exact_at(K[-1],[F(float(z)) for z in q])] for q in unmarked]
    return endpoint.endpoints(P[-1],bi,(rows,ends,cap))

def scan(K,den,kn,H,P,q,W,times,harmonic=None):
    B=law.Basis(q,*SH,1);rec=dict(lower=2.,upper=0.,worst=[None,None],marked_period=0.)
    for t in times:
        cf=coeffs(H,kn,t)/D;xy,J=mapjets(q,cf,B);X=at(K,t,den);T=law.Basis(xy,*law.SH,1).jets(X)[:,1:3];s=4*t;i=min(len(P)-2,int(s));u=s-i
        Q=affine.matrix(((1-u)*P[i]+u*P[i+1])/U);Z=W@J@T
        G=Z@Q@Z.swapaxes(1,2);a,b,c=G[:,0,0],G[:,0,1],G[:,1,1];mid=(a+c)/2;rad=np.hypot((a-c)/2,b)
        lo,hi=mid-rad,mid+rad;v=int(lo.argmin());w=int(hi.argmax())
        if lo[v]<rec['lower']:rec['lower']=float(lo[v]);rec['worst'][0]=[float(t),q[v].tolist()]
        if hi[w]>rec['upper']:rec['upper']=float(hi[w]);rec['worst'][1]=[float(t),q[w].tolist()]
        if harmonic is not None and t==int(t) and (int(t)%13==0 or t==435):
            hb,hw=harmonic
            # Identity-isotopic shears preserve the true marked Dirichlet matrix. Evaluate on the original material clock.
            ht=hb.jets(X)[:,1:3].reshape(39,43,2,3)@np.linalg.cholesky(Q)
            rec['marked_period']=max(rec['marked_period'],affine.logp(ht,hw)[0])
    rec['peak']=max(1-rec['lower'],rec['upper']-1)
    return rec
def main():
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);result=json.loads((p/REPORT).read_text());j=result['selected']
    if j is None or not result['finished']:raise ValueError('no accepted physical crossover')
    row=result['trials'][j];tube=row['tube'];ep=row['ep']
    if not ep['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('original full rolling radius missing')
    raw=json.loads((p/law.parent.OUT).read_text());witness=raw['weighted_marks']
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];f=z['log_metric'];fd=int(z['log_metric_denominator']);rd=int(z['reference_spatial_denominator']);den=int(z['spatial_denominator']);prod=tuple(map(int,z['initial_product']))
        if hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()) or int(z['choice'])!=j or not np.array_equal(f.ravel(),np.array(row['f'],dtype=np.int64)) or not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or rd!=law.DEN or den!=8*rd or f.shape!=(9,11):raise ValueError('frozen metric or dyadic body changed')
    w=prod[0]/8;c=prod[1]/prod[2];cap=F(*ep['D_rational']);marks=np.unique(np.asarray([q for group in witness for q in group['points']]),axis=0)
    fine=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)]);hot=[];peak_times=[]
    for k,u,i in row['independent']['arg']:
        peak_times.append(k+u)
        for a in (-.003,0.,.003):
            for b in (-.003,0.,.003):hot.append(np.mod(fine[i]+[a,b],1.))
    kn=np.unique(np.r_[0.,435.,np.arange(0,436,37),peak_times])
    qt=np.unique(np.vstack([law.grid((39,43),.362),law.grid((31,37),.675),hot]),axis=0)
    W=target(qt,ref,rd,w,c,f,fd);frames=np.unique(np.r_[kn,.5*(kn[:-1]+kn[1:]),np.arange(0,436,9)])
    A,b,E=addrows(qt,W,kn,frames,K,den,marks);ns=BLOCK*len(kn);models=[];trials=[];solutions=[]
    out=dict(finished=False,source=RUN,archive=HASH,original=row['independent'],source_endpoint=ep,trials=trials,models=models,selected=None,quarter_radius_law=True)
    def save():(o/OUT).write_text(json.dumps(out))
    # A centered difference uses the actual composition, including the physical term, on a fixed collection of material directions.
    rng=np.random.default_rng(4781);nq=17;qq=qt[:nq];m0=law.Basis(qq,*SH,1);z=law.Basis(qq,*law.SH,2).jets(at(K,134.25,den));v=rng.normal(size=(nq,2));v/=np.linalg.norm(v,axis=1)[:,None]
    df=rng.normal(size=(2,*SH))*.003;mp=rng.normal(size=(3,3))*.009;mp=(mp+mp.T)/2
    DX=(v[:,None]@z[:,1:3])[:,0];val=np.einsum('ni,ij,nj->n',DX,mp,DX)
    for k,(aa,bb) in enumerate(((3,4),(4,5))):
        u=m0.jets(df[k])[:,:,0]
        deriv=(v[:,0,None]*z[:,aa]+v[:,1,None]*z[:,bb])*u[:,0,None]+z[:,1+k]*(v[:,0]*u[:,1]+v[:,1]*u[:,2])[:,None]
        val+=2*law.dot(DX,deriv)
    def probe(h):
        xy,J=mapjets(qq,h*df,m0);T=law.Basis(xy,*law.SH,1).jets(at(K,134.25,den))[:,1:3];vec=(v[:,None]@J@T)[:,0]
        return np.einsum('ni,ij,nj->n',vec,I3+h*mp,vec)
    step=1.e-5;fd_err=float(np.max(np.abs((probe(step)-probe(-step))/(2*step)-val)/(1+np.abs(val))))
    if fd_err>3.e-6:raise ArithmeticError('the composed world/material differential disagrees with centered differences')
    out['relative_centered_difference']=fd_err;save()
    for trust,world_bound in ((.004,.024),(.011,.05),(.021,.09)):
        bounds=[]
        for i in range(len(kn)):bounds.extend([(-trust,trust)]*(2*C)+([(0.,0.)] if i==0 else [(0.,world_bound)])*NJ)
        bounds.extend([(-world_bound,world_bound),(0.,1.)])
        sol=linprog(np.r_[np.zeros(ns+1),1.],A_ub=A,b_ub=b,A_eq=E,b_eq=np.zeros(E.shape[0]),bounds=bounds,method='highs')
        if not sol.success:continue
        x=sol.x;solutions.append(x.copy());models.append(dict(trust=trust,world_bound=world_bound,obj=sol.fun,material_max=float(np.max(abs(x[:-2].reshape(len(kn),BLOCK)[:,:2*C]))),initial_delta=float(x[-2]),spatial_delta=float(np.max(x[:-2].reshape(len(kn),BLOCK)[:,2*C:]))))
        for gain in (1.,.5,.25):
            H,P,bi,low,roll=true_law(kn,x,gain)
            realP=bool(np.any(P!=U*I6[None,:]));anis=float(np.max(np.abs(P-P[:,:1]*I6))/U)
            er=endpoint_pay(K,den,H,P,bi,raw,cap,ep['terminal_pair'])
            rec=dict(model=len(models)-1,gain=gain,material_lower=low,material_denominator=D,spatial_changed=realP,anisotropy=anis,endpoint=er)
            idx=len(trials);trials.append(rec);save()
            if not(er['valid'] and np.any(H)):continue
            sparse=scan(K,den,kn,H,P,qt,W,frames)
            rec['training_scan']=sparse;save()
            if sparse['peak']<row['independent']['peak']+.025:rec['eligible']=True
            print('two actual material charts and rolling physical matrices',idx,realP,anis,sparse['peak'],er['signed'],flush=True)
    rank=sorted([i for i,r in enumerate(trials) if r.get('eligible')],key=lambda i:(not trials[i]['spatial_changed'],trials[i]['training_scan']['peak']))
    if not rank:out['finished']=True;save();return
    # Independent material sites and all 436 knots plus every intervening midpoint agree with the earlier held-metric scan.
    Wf=target(fine,ref,rd,w,c,f,fd);times=np.arange(871)/2
    qr=law.grid((39,43),.421);hb=law.Basis(qr,*law.SH,1);wi=target(qr,ref,rd,w,c,f,fd);gt=np.linalg.inv(wi);tt=np.zeros((len(qr),2,3));tt[:,:,:2]=gt
    HH=affine.Periods(tt.reshape(39,43,2,3)).H;hw=np.linalg.inv(np.linalg.cholesky(HH/np.sqrt(np.linalg.det(HH))))
    for idx in rank[:3]:
        r=trials[idx]
        # Retain the actual returned LP variables; do not reconstruct them through a second optimization.
        x=solutions[r['model']]
        H,P,bi,low,roll=true_law(kn,x,r['gain']);full=scan(K,den,kn,H,P,fine,Wf,times,(hb,hw));r['independent']=full;save()
        print('independent 871-time two-shear world on the unchanged static tensor',idx,full,flush=True)
        if full['peak']>=row['independent']['peak']-1.e-8:continue
        prev=out['selected']
        if prev is None or (not r['spatial_changed'],full['peak'])<(not trials[prev]['spatial_changed'],trials[prev]['independent']['peak']):
            out['selected']=idx
            np.savez_compressed(o/PAR,shear_coefficients=H,shear_denominator=D,material_knots=kn,matrices=P,matrix_denominator=U,initial_scalar=bi,rolling_bounds=roll,log_metric=f,log_metric_denominator=fd,clock=clock,initial_product=prod,choice=idx,source=RUN)
            save()
    out['finished']=True;save()
if __name__=='__main__':main()
