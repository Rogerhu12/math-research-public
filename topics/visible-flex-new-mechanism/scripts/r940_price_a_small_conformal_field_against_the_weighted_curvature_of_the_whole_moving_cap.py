"""Fit a smooth small scalar on each entire northern angular disk.

The auxiliary field has zero two-jet at the waist and is zero in a
neighborhood of the pole. All reported out-of-fit prices use the actual
curvature conformal law and physical quadratures on independent half cells.
"""
from r940_correct_the_squared_radius_of_both_complete_cap_disks_about_their_axial_centers_on_all_142_links import (
    np,sys,json,hashlib,Path,Files,Domain,corrected,basis,dot,swap,raw_model,scalar_jets)
from scipy.interpolate import BSpline
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve


def material_operator(X,model):
    u,u1,u2,U11,U12,U22=scalar_jets(X)
    E,F,G,jac,gi,C,K,wt=model
    r=np.sqrt(2*u)
    a,b=u1/r,u2/r
    va=gi[0]*a+gi[1]*b
    vb=gi[1]*a+gi[2]*b
    q=a*va+b*vb
    pos=1-q
    if np.min(pos)<=0:raise ValueError('the reference angular metric is degenerate')
    B=[s-A+c*u1+d*u2 for s,A,(c,d) in zip((E,F,G),(U11,U12,U22),C)]
    p2=r*r*pos
    curvature=-(r**4/p2**2)*((B[0]*B[2]-B[1]**2)/jac-K*p2)
    H=[(t+v*w/pos)*r*r for t,v,w in zip(gi,(va,va,vb),(va,vb,vb))]
    Hxx,Hxy,Hyy=H
    Hmix=[Hxx,2*Hxy,Hyy]
    rh=[(orig-ci*u1-cj*u2-di*dj)/r for orig,(ci,cj),di,dj in zip(
        (U11,U12,U22),C,(a,a,b),(a,b,b))]
    lapr=sum(A*d for A,d in zip(Hmix,rh))
    dx=-sum(A*cs[0] for A,cs in zip(Hmix,C))+lapr*va/pos
    dy=-sum(A*cs[1] for A,cs in zip(Hmix,C))+lapr*vb/pos
    # raw_model accounts for both halves. Only the upper disk is charged.
    weight=.5*wt*np.sqrt(p2)/r**3
    return curvature,weight,H,(dx,dy)


def fields(D,modal_count):
    # Use separate cubic pieces on all original meridian cells. Suppress the
    # last three basis functions to match the zero function in the pole cap.
    nodes=np.asarray(D.N.v)
    knots=np.asarray(sorted(set(D.N.v[::int(round(len(nodes)/102))].tolist()+[1.])))
    if len(knots)!=103:raise ValueError(len(knots))
    t=np.r_[[knots[0]]*3,knots,[knots[-1]]*3]
    size=len(t)-4
    spline=BSpline(t,np.eye(size),3)
    jets=[spline(nodes,i)[:,3:-4] for i in range(3)]
    # Three leading zero coefficients enforce V=V_v=V_vv=0 at v=0.
    # Final four zero coefficients leave at least one entire polar cell zero.
    idx=[[i for i in range(jets[0].shape[1]) if any(abs(z[j,i])>0 for z in jets)]
         for j in range(len(nodes))]
    order=2*np.arange(modal_count+1)
    envelope=np.array([np.cos(D.N.phi[:,None]*order),-order*np.sin(D.N.phi[:,None]*order),
                       -(order**2)*np.cos(D.N.phi[:,None]*order)])
    return jets,idx,envelope


def operators(D,fields,H,lower):
    jets,idx,trig=fields
    dim=jets[0].shape[1]*trig.shape[2]
    nz,na=H[0].shape
    rows=[];cols=[];values=[];basis_values=[];d1=[];d2=[]
    for j in range(nz):
        active=np.array(idx[j],dtype=int)
        if not len(active):continue
        W=float(np.asarray(D.lam[j]).ravel()[0])
        L=float(np.asarray(D.N.L).ravel()[0])
        p0,p1,p2=[v[j,active] for v in jets]
        U=p0[:,None,None]*trig[0]
        Ux=p1[:,None,None]*trig[0]/L
        Uy=p0[:,None,None]*trig[1]/W
        Uxx=p2[:,None,None]*trig[0]/L**2
        Uxy=p1[:,None,None]*trig[1]/(L*W)
        Uyy=p0[:,None,None]*trig[2]/W**2
        total=(H[0][j,:,None]*Uxx+2*H[1][j,:,None]*Uxy+H[2][j,:,None]*Uyy
               +lower[0][j,:,None]*Ux+lower[1][j,:,None]*Uy+2*U)
        shape=total.shape
        rows.append(np.broadcast_to((j*na+np.arange(na))[None,:,None],shape).ravel())
        cols.append(np.broadcast_to(active[:,None,None]*trig.shape[2]+np.arange(trig.shape[2])[None,None,:],shape).ravel())
        for bag,X in ((values,total),(basis_values,U),(d1,Ux),(d2,Uy)):bag.append(X.ravel())
    where=(np.concatenate(rows),np.concatenate(cols))
    return [coo_matrix((np.concatenate(v),where),shape=(nz*na,dim)).tocsr()
            for v in (values,basis_values,d1,d2)]


def fit(Y,model,D,flds,full):
    cur,wt,inv,lower=material_operator(Y,model)
    mats=operators(D,flds,inv,lower)
    M,P,Vx,Vy=mats
    shp=wt.shape
    ii,jj=np.indices(shp)
    train=(ii%2==0)&(jj%2==0)
    hold=(ii%2==1)&(jj%2==1)
    w=wt.ravel();c=cur.ravel()
    keep=np.flatnonzero(train.ravel()&(w>0))
    N=M[keep].multiply(np.sqrt(w[keep])[:,None]).tocsr()
    H=(N.T@N).tocsc()
    diag=np.maximum(np.sqrt(H.diagonal()),1e-14)
    Dinv=diags(1/diag,format='csc')
    HH=Dinv@H@Dinv
    corr=Dinv@spsolve(HH+diags(np.full(HH.shape[0],1e-11)),Dinv@(N.T@(np.sqrt(w[keep])*c[keep])))
    u=(P@corr).reshape(shp);ux=(Vx@corr).reshape(shp);uy=(Vy@corr).reshape(shp)
    grad=np.sqrt(np.maximum(0.,inv[0]*ux**2+2*inv[1]*ux*uy+inv[2]*uy**2))
    lap=(M@corr).reshape(shp)-2*u
    err=np.exp(-2*u)*(cur-lap-np.expm1(2*u))
    def rms(f,mask,weight):
        return float(np.sqrt((weight[mask]*f[mask]**2).sum()*weight.sum()/weight[mask].sum()))
    out=dict(base_train=rms(cur,train,wt),base_hold=rms(cur,hold,wt),
             fitted_train=rms(err,train,wt*np.exp(2*u)),fitted_hold=rms(err,hold,wt*np.exp(2*u)),
             max_value=float(abs(u).max()),max_grad=float(grad.max()),max_K=float(abs(cur).max()),
             real_support=float((dot(Y[0],np.cross(Y[2],Y[1],axis=0))
                 /np.sqrt(dot(np.cross(Y[2],Y[1],axis=0),np.cross(Y[2],Y[1],axis=0)))).min()),
             directions=int(len(corr)))
    if full:out['coefficients']=corr.tolist()
    return out


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af)
    plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    legacy=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D=Domain(setup,setup.sites,120,4)
    V=basis(D,legacy,False)
    chosen={0,32,71,110,142}
    shapes={}
    for j,(_,_,X,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in chosen:
            Z=X.copy();Z[0,2]-=.70;shapes[j]=Z
    assert len(shapes)==len(chosen)
    results=[]
    modes=int(sys.argv[6])
    flds=fields(D,modes)
    for mid in (False,True):
        model=raw_model(shapes[142 if mid else 0],D)
        for j in sorted(chosen):
            if (j==0 and not mid) or (j==142 and mid):continue
            for side in ([0,1] if j==0 and mid else [0]):
                Y=swap(shapes[j]) if side else shapes[j]
                out=fit(Y,model,D,flds,True)
                out.update(node=j,target='middle' if mid else 'initial',side=side,order=modes)
                results.append(out)
                print('WEAK_CAP',json.dumps({k:v for k,v in out.items() if k!='coefficients'}),flush=True)
    Path('weak-cap-'+str(modes)+'.json').write_text(json.dumps(results,separators=(',',':')))

if __name__=='__main__':main()
