"""Price one time-independent tensor with nonnegative spatial section weights on the accepted jointly registered torus."""
from pathlib import Path
import hashlib,json
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from flint import arb,ctx
from affine_conformal_rows import Basis,Periods,points,SH
from embedded_affine_candidate import eigs
from selected_embedded_reference import load_world
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from compare_a_fixed_metric_from_registered_product_sections import WEIGHT,DENSITY,WAVES,SECTIONS,marked_jets,density_basis,period_table
from actual_joint_fixed_product_torus_world import movie_bank,fixed_front_at
from real_quadratic_world_trial import sample_H
from constant_area_parallel_repair import report

GRID=(7,9)
N=GRID[0]*GRID[1]
NEW=(0,140,192,292)

def prepare_jets(seed,parent,K,ts,g,prior,M,A,q):
    J=[marked_jets(seed,ts,144,g,q,A,M)]
    J.extend(marked_jets(parent,ts,j,g,q,A) for j in SECTIONS)
    J.extend(marked_jets(K,ts,j,fixed_front_at(g,ts[j],ts,prior),q,A) for j in NEW)
    return J

class Tensor:
    def __init__(self,jets,q,c):
        # The ten independent entries are (G11,G12,G22), both lowered
        # Christoffel triples in the order (11,12,22), and the second
        # derivative combination d12G12-(d11G22+d22G11)/2.
        self.q=q;self.m=len(jets);self.F=np.zeros((len(q),self.m,6,10))
        for i,J in enumerate(jets):
            V=J@J.swapaxes(-1,-2);x,y,z=V[:,0,0],V[:,0,1],V[:,1,1]
            f=self.F[:,i];f[:,0,0]=x;f[:,0,1]=y;f[:,0,2]=z
            f[:,0,3:6]=V[:,0,2:];f[:,0,6:9]=V[:,1,2:]
            f[:,0,9]=V[:,2,4]-V[:,3,3]
            f[:,1,3]=x/2;f[:,1,5]=-z/2;f[:,1,6]=y;f[:,1,7]=z/2
            f[:,2,4]=x/2;f[:,2,5]=y;f[:,2,6]=-x/2;f[:,2,8]=z/2
            f[:,1,9]=V[:,0,4]-V[:,1,3];f[:,2,9]=V[:,1,2]-V[:,0,3]
            f[:,3,9]=-z/2;f[:,4,9]=y;f[:,5,9]=-x/2
        self.B=np.stack([w.toarray() for w in Basis(q,*GRID,2).b],axis=1)
        b,db,ddb=density_basis(q)
        self.ef=np.exp(2*(b@c));self.ds=np.einsum('pja,j->pa',db,c)
        self.dds=np.einsum('pjab,j->pab',ddb,c)
    def state(self,w):
        a=np.einsum('phn,mn->pmh',self.B,w);return np.einsum('pmh,pmhj->pj',a,self.F)
    def rows(self,idx,loads,mass=False):
        E=np.einsum('pj,pmhj->pmh',loads,self.F[idx])
        if mass:return np.einsum('pmh,phn->mn',E,self.B[idx]).ravel()
        return np.einsum('pmh,phn->pmn',E,self.B[idx]).reshape(len(idx),-1)
    def curvature(self,z,scale,ix):
        G=z[:,[0,1,1,2]].reshape(-1,2,2);U=np.linalg.inv(G)
        C=z[:,3:9].reshape(-1,2,3);gamma=U@C
        extr=z[:,9]+np.sum(C[:,:,1]*gamma[:,:,1]-C[:,:,0]*gamma[:,:,2],axis=1)
        cov=self.dds[ix]-np.einsum('pak,pa->pk',gamma,self.ds[ix])[:,[0,1,1,2]].reshape(-1,2,2)
        k=(extr/np.linalg.det(G)-np.sum(cov*U,axis=(1,2)))/(scale*self.ef[ix])
        return k,G
    def area(self,w,astar):
        v=self.state(w);G=v[:,[0,1,1,2]].reshape(-1,2,2);U=np.linalg.inv(G)
        r=self.ef*np.sqrt(np.linalg.det(G));mu=r/r.sum()
        d=np.zeros_like(v)
        d[:,:3]=-.5*mu[:,None]*np.stack((U[:,0,0],2*U[:,0,1],U[:,1,1]),axis=1)
        return astar/r.mean(),self.rows(np.arange(len(v)),d,True)

def evaluate(M,A,w,astar,raw,periods,shape,r):
    scale,dls=A.area(w,astar);v=M.state(w);ii=np.arange(len(v))
    k,G=M.curvature(v,scale,ii);factor=scale*M.ef;H=G*factor[:,None,None]
    lo,hi=eigs(raw,H);ph=period_table(H[:np.prod(shape)],shape);L=np.linalg.inv(np.linalg.cholesky(ph.H))
    h=np.max(abs(np.log(np.linalg.eigvalsh(L@periods@L.T))))
    return [float(max(1-lo.min(),hi.max()-1)),float(h),float(max(abs(k))*r*r)],(H,k,ph,lo,hi,v,scale,dls)

def period_grad(M,ph,shape):
    n=np.prod(shape);i=np.arange(n);U=ph.inverse.reshape(n,2,2);D=ph.D.reshape(n,2,2)
    rho=ph.density.ravel();B=U@D;rows=[]
    for a,b in ((0,0),(0,1),(1,1)):
        Q=.5*np.sum(D[:,:,a]*B[:,:,b],axis=1)[:,None,None]*U-B[:,:,a,None]*B[:,None,:,b]
        Q*=rho[:,None,None]/n
        # The derivatives are with respect to the raw tensor G. The common
        # pointwise conformal scale cancels from the conductivity.
        load=np.zeros((n,10));load[:,:3]=np.stack((Q[:,0,0],Q[:,1,0]+Q[:,0,1],Q[:,1,1]),axis=1)
        rows.append(M.rows(i,load,True))
    return np.stack(rows)

def packed(v):return np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)

def local_rows(M,A,w,Ht,raw,shape,astar,r,value,record):
    H,k,ph,lo,hi,state,scale,dls=record;rows=[];rhs=[]
    for side,rat in ((-1,lo),(1,hi)):
        score=side*(rat-1);times=np.argmax(score,axis=0);scores=score[times,np.arange(len(times))]
        ix=np.argsort(-scores)[:205];weights=[];vec=[]
        for j in ix:
            E,V=eigh(raw[times[j],j],H[j]);b=0 if side<0 else 1;weights.append(-side*E[b]);vec.append(V[:,b])
        weights=np.asarray(weights);v=np.array(vec);load=np.zeros((len(ix),10))
        load[:,:3]=packed(v)*(scale*M.ef[ix])[:,None]
        deriv=weights[:,None]*(M.rows(ix,load)+dls[None])
        rows.extend(np.column_stack((deriv,-np.ones(len(ix)),np.zeros(len(ix)))));rhs.extend(-scores[ix])
    n=int(np.prod(shape));G=state[:n,[0,1,1,2]].reshape(n,2,2)
    # A common pointwise conformal factor leaves both genuine periodic
    # harmonic one-forms and their energy unchanged.
    rawph=period_table(G,shape);hh=period_grad(M,rawph,shape)
    if np.max(abs(ph.H-rawph.H))>3e-9:raise ArithmeticError('conformal invariance')
    for target in Ht:
        E,V=eigh(target,ph.H)
        for b in (0,1):
            s=-1 if E[b]<1 else 1
            rows.append(np.r_[-s*packed(V[:,b][None])[0]@hh,0,-1]);rhs.append(-s*np.log(E[b]))
    ix=np.argsort(-abs(k))[:160];der=curvature_grad(M,state,scale,ix,dls,k)
    for sg in (-1,1):
        upper=max(.76,value[2]-.0001)
        rows.extend(np.column_stack((sg*r*r*der,np.zeros((len(ix),2)))));rhs.extend(upper-sg*r*r*k[ix])
    return rows,rhs

def curvature_grad(M,state,scale,ix,dls,k):
    v=state[ix];load=np.zeros_like(v)
    for j in range(10):
        z=v.astype(complex);z[:,j]+=1e-26j
        load[:,j]=M.curvature(z,scale,ix)[0].imag/1e-26
    return M.rows(ix,load)-k[ix,None]*dls[None]

def propose(M,A,w,ht,raw,shape,astar,r,base,rec,trust):
    rows,rhs=local_rows(M,A,w,ht,raw,shape,astar,r,base,rec);m=M.m;nm=m*N
    for j in range(N):
        d=np.zeros(nm);d[j::N]=1
        rows.extend((np.r_[d,0,0],np.r_[-d,0,0]));rhs.extend((1.25-w[:,j].sum(),w[:,j].sum()-.77))
    # Bound neighboring control jumps in both material directions. This
    # parametrizes a genuine smooth positive tensor across all spatial cells.
    from scipy.sparse import coo_matrix,vstack,csr_matrix
    ii=[];jj=[];vv=[];extra=[]
    for a in range(m):
        for x in range(GRID[0]):
            for y in range(GRID[1]):
                j=x*GRID[1]+y
                for h in (((x+1)%GRID[0])*GRID[1]+y,x*GRID[1]+(y+1)%GRID[1]):
                    for s in (-1,1):
                        nr=len(extra);ii.extend([nr,nr]);jj.extend([a*N+j,a*N+h]);vv.extend([s,-s])
                        extra.append(.16-s*(w[a,j]-w[a,h]))
    matrix=vstack((csr_matrix(np.asarray(rows)),coo_matrix((vv,(ii,jj)),shape=(len(extra),nm+2))),format='csr')
    lim=[(max(-v,-trust),trust) for v in w.ravel()]+[(0,None),(0,None)]
    return linprog(np.r_[np.zeros(nm),1.,.37],A_ub=matrix,b_ub=np.r_[rhs,extra],bounds=lim,method='highs')

def audit(M,A,w,astar,shape,make):
    rng=np.random.default_rng(94283);m=M.m
    trial=.81*w+.19/m
    phase=rng.uniform(0,2*np.pi,(m,1))
    coords=np.indices(GRID).reshape(2,-1)
    trial+=.003*np.sin(2*np.pi*(coords[0]/GRID[0]+coords[1]/GRID[1])+phase)
    d=rng.normal(size=trial.shape);d/=max(abs(d).ravel())
    ix=np.arange(0,len(M.q),max(1,len(M.q)//43));n=np.prod(shape);step=1e-5
    sc,ds=A.area(trial,astar);v=M.state(trial);U,G=M.curvature(v,sc,np.arange(len(v)))
    dk=curvature_grad(M,v,sc,ix,ds,U)@d.ravel()
    dp=period_grad(M,period_table(G[:n],shape),shape)@d.ravel()
    K=[];H=[]
    for s in (-1,1):
        ww=trial+s*step*d;sc2,_=A.area(ww,astar);vv=M.state(ww);k,g=M.curvature(vv,sc2,np.arange(len(v)))
        K.append(k[ix]);mm=period_table(g[:n],shape).H;H.append(mm[[0,0,1],[0,1,1]])
    ek=np.max(abs((K[1]-K[0])/(2*step)-dk))/max(1.,max(abs(dk)))
    eh=np.max(abs((H[1]-H[0])/(2*step)-dp))/max(1.,max(abs(dp)))
    # Independent spatial K from first and second differences of the actual
    # metric fields; this also tests terms with nonconstant weight gradients.
    q=np.array([[.29134091,.38651732],[.71358714,.56783213],[.6218271,.8323445]])
    h=3e-5
    off=np.array([(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)])
    W=make(np.concatenate([q+h*z for z in off]))
    vv=W.state(trial);kk,g=W.curvature(vv,sc,np.arange(len(vv)))
    g=(sc*W.ef[:,None,None]*g).reshape(len(off),len(q),2,2)
    d1=(g[1]-g[2])/(2*h);d2=(g[3]-g[4])/(2*h)
    a=(g[1]+g[2]-2*g[0])/h**2;b=(g[3]+g[4]-2*g[0])/h**2;ab=(g[5]-g[6]-g[7]+g[8])/(4*h*h)
    C=np.zeros((len(q),2,3));dg=[d1,d2]
    for c in range(2):
        for l,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            C[:,c,l]=.5*(dg[i][:,j,c]+dg[j][:,i,c]-dg[c][:,i,j])
    gamma=np.linalg.inv(g[0])@C
    alt=(ab[:,0,1]-.5*(a[:,1,1]+b[:,0,0])+np.sum(C[:,:,1]*gamma[:,:,1]-C[:,:,0]*gamma[:,:,2],axis=1))/np.linalg.det(g[0])
    ex=float(np.max(abs(alt-kk[:len(q)])/np.maximum(1,abs(kk[:len(q)]))))
    if max(ek,eh)>4e-5 or ex>.01:raise ArithmeticError(('local section weights K and H derivatives',ek,eh,ex))
    return dict(directional_curvature=float(ek),directional_period=float(eh),spatial_metric_only_curvature=ex)

def main():
    ctx.prec=180;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    seed,ts,g,oldtimes=load_world();parent,ts,_,_,_=accepted()
    (K,ts,maps,proof),identity,prior_receipt=load_actual()
    if identity['target']!='immutable affine section 144':raise ArithmeticError('unknown world for the variable-section target')
    parentdata=np.load(p/'one_fixed_product_section_comparison_tensor_with_an_area_normalized_conformal_density.npz')
    if str(parentdata['physical_controls_SHA256'])!=hashlib.sha256(parent.astype('<i8').tobytes()).hexdigest() or int(parentdata['weight_denominator'])!=WEIGHT:
        raise ArithmeticError('immutable defining world')
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    r=float(arb(proof['initial_physical_diameter']).upper())/10
    a=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    mat=a['physical_tensor']/int(a['denominator']);c=parentdata['density']/int(parentdata['density_denominator'])
    Aref=Basis(points((101,113),.321),*SH,1)
    def make(q):
        return Tensor(prepare_jets(seed,parent,K,ts,g,prior,mat,Aref,q),q,c)
    shape=(29,35);q=np.vstack((points(shape),points((41,47),.391),g['q'][::3]))
    M=make(q);A=make(points((75,83),.512))
    w=np.repeat(np.r_[parentdata['weights']/WEIGHT,np.zeros(len(NEW))][:,None],N,axis=1)
    tests=audit(M,A,w,g['astar'],shape,make);print('nonconstant material mixture verified at the actual physical second jets',tests,flush=True)
    times=np.unique(np.r_[ts[::4],ts[list(SECTIONS)],(np.arange(53)+.742)/53])
    htimes=np.unique(np.r_[ts[::7],ts[list(SECTIONS)],(np.arange(24)+.157)/24])
    HH=sample_H(K,ts,htimes,Basis(points(shape),*SH,1),shape)
    G=movie_bank(K,ts,g,q,Aref,times,prior)
    history=[];states=[w.copy()]
    for it in range(8):
        value,rec=evaluate(M,A,w,g['astar'],G,HH,shape,r)
        sol=propose(M,A,w,HH,G,shape,g['astar'],r,value,rec,max(.015,.10*.84**it))
        log=dict(before=value,solver=sol.message,trials=[]);history.append(log)
        if not sol.success:break
        best=None
        for gain in (1.,.5,.25,.125,.0625):
            nw=np.rint((w+gain*sol.x[:-2].reshape(w.shape))*WEIGHT).astype(np.int64)/WEIGHT
            if nw.min()<0 or nw.sum(0).min()<.769999 or nw.sum(0).max()>1.250001:raise ArithmeticError('control positivity')
            vals,_=evaluate(M,A,nw,g['astar'],G,HH,shape,r)
            log['trials'].append([gain,*vals])
            if vals[0]<value[0]-5e-7 and vals[1]<value[1]+1e-7 and vals[2]<max(.76,value[2]-.00005):
                merit=vals[0]+.37*vals[1]
                if best is None or merit<best[0]:best=merit,nw,gain
        if best is None:break
        _,w,gain=best;log['accepted']=gain;states.append(w.copy());print('actual independent spatial weight step',it,log,flush=True)
    wh=(43,49);q2=np.vstack((points(wh),points((55,63),.517),g['q']))
    wide=make(q2);aw=make(points((111,121),.421))
    ht=np.unique(np.r_[ts,oldtimes,(np.arange(107)+.451)/107]);ht2=np.unique(np.r_[htimes,ts[::4],(np.arange(51)+.723)/51])
    gb=movie_bank(K,ts,g,q2,Aref,ht,prior);hh=sample_H(K,ts,ht2,Basis(points(wh),*SH,1),wh)
    vals=[];period=[]
    for z in states:
        v,rec=evaluate(wide,aw,z,g['astar'],gb,hh,wh,r);vals.append(v);period.append(rec[2].H.tolist())
    good=[j for j,v in enumerate(vals) if j and v[0]<vals[0][0] and v[1]<vals[0][1] and v[2]<max(.76,vals[0][2]-.00005)]
    k=min(good,key=lambda j:vals[j][0]+.37*vals[j][1]) if good else 0
    np.savez_compressed(out/'spatially_varying_nonnegative_section_controls_on_the_actual_joint_torus.npz',
        weights=np.rint(states[k]*WEIGHT).astype(np.int64),weight_denominator=WEIGHT,grid=GRID,base_sections=SECTIONS,added_sections=NEW,
        density=parentdata['density'],density_denominator=parentdata['density_denominator'],wave_vectors=WAVES,
        physical_sha=hashlib.sha256(K.astype('<i8').tobytes()).hexdigest(),old_physical_sha=str(parentdata['physical_controls_SHA256']),
        initial_weights=parentdata['weights'],prior_chart_sha=hashlib.sha256(prior.astype('<i8').tobytes()).hexdigest(),
        all_values=vals,all_periods=period,accepted_steps=[x.get('accepted',0.) for x in history],sites=q2,times=ht)
    info=dict(physical_identity=identity,selected=k,grid=GRID,number_of_section_functions=M.m,control_count=M.m*N,
        min_control=float(states[k].min()),min_nodal_total=float(states[k].sum(0).min()),max_nodal_total=float(states[k].sum(0).max()),
        work_history=history,independent=vals,independent_H=period,tests=tests,held_sites=len(q2),held_times=len(ht),radius_upper=r)
    report(out,'one_fixed_curvature_priced_intrinsic_torus_metric_with_positive_spatial_weights_on_real_registered_immersions.json',info)
    print('selected one actual variable-weight tensor at independent spacetime, K and full H grids',k,vals,period[k],len(q2),len(ht),flush=True)
if __name__=='__main__':main()
