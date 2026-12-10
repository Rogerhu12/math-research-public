"""Simultaneous finite physical and material corrections on the saved macro-waist cap."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy import sparse
import clarabel
from r940_move_a_positive_complete_material_disk_on_the_certified_fifth_sphere_cap_and_differentiate_all_three_gram_entries_against_its_true_initial_world import Paired,Material,World,Waist,Cap,TAU,ROLL
from r940_exchange_true_radial_seams_and_angular_extrema_of_the_last_27_step_macro_waist_cap_against_its_unchanged_physical_metric import Exchange,fill
def evaluated(p,m,z,y,u,linear=False):
    y=np.asarray(y);u=np.asarray(u);n=p.c.size;k=m.nk;p.c=z[:n].reshape(p.c.shape)
    a=z[n:n+k];b=z[n+k:];C,D,E=m.fields(y,u);Y=y+C@a;U=u+TAU*(C@b)
    if Y.min() < 0 or Y.max()>=1:raise ArithmeticError('polar range')
    Yy=1+D@a;Yu=E@a;Uy=TAU*(D@b);Uu=1+TAU*(E@b)
    P,Q,P2,PQ,Q2=p.val(Y,U);aa,r=p.frame(y)
    key=(y.tobytes(),u.tobytes());base=p.fixed.get(key)
    if base is None:
        if len(p.fixed)>1024:p.fixed.clear()
        P0,Q0,*_=p.val(y,u,0.);base=np.stack((P0/aa[:,None],Q0/r[:,None]),axis=1)
        base=np.linalg.inv(np.linalg.cholesky(base@base.swapaxes(1,2)));p.fixed[key]=base
    ey=(P*Yy[:,None]+Q*Uy[:,None])/aa[:,None];eu=(P*Yu[:,None]+Q*Uu[:,None])/r[:,None]
    tang=base@np.stack((ey,eu),axis=1);R=tang@tang.swapaxes(1,2)-np.eye(2)
    if not linear:return R
    bank=p.bank;rad=np.sqrt((1-Y)*(1+Y+Y*Y+Y**3));rad_y=-2*Y**3/rad
    order=bank.q;power=rad[:,None]**order;dyr=order*rad[:,None]**(order-1)*rad_y[:,None]
    S=bank.rad(Y)[:,3:];Sy=bank.rad(Y,1)[:,3:];wave=np.exp(1j*np.outer(U,bank.mode))*np.where(bank.cs,-1j,1);ww=wave.real;wu=(1j*bank.mode*wave).real
    rows=[]
    for v in (np.array([1.,0.]),np.array([0.,1.]),np.array([2**-.5,2**-.5])):
        dual=np.einsum('nji,j->ni',base,v);qdir=np.einsum('j,njk->nk',v,tang)
        ay=dual[:,0]/aa;au=dual[:,1]/r
        ty=ay*Yy+au*Yu;tu=ay*Uy+au*Uu;dd=ay[:,None]*D+au[:,None]*E
        dot=lambda V:np.einsum('ij,ij->i',qdir,V)
        by=dot(P2)*ty+dot(PQ)*tu;bu=dot(PQ)*ty+dot(Q2)*tu
        mat=np.column_stack((by[:,None]*C+dot(P)[:,None]*dd,TAU*(bu[:,None]*C+dot(Q)[:,None]*dd)))
        B=((Sy[:,:,None]*power[:,None,:]+S[:,:,None]*dyr[:,None,:])*ww[:,None,:]*ty[:,None,None]
           +S[:,:,None]*(power*wu)[:,None,:]*tu[:,None,None])
        B*=((qdir*p.scale)[:,bank.ax])[:,None,:]
        rows.append(2*np.column_stack((B.reshape(len(y),-1),mat)))
    return R,np.stack((rows[0],rows[2]-.5*(rows[0]+rows[1]),rows[1]),axis=1)
def pole(p,z,linear=False):
    # The angular first modes are the two Cartesian derivatives at the actual pole.
    # All material displacement controls there vanish through order two in y.
    w=p.w;b=p.bank;u=np.array([0.,np.pi/2]);n=p.c.size;rad=b.rad(np.array([1.]))[0,3:]
    xy=np.exp(1j*u)+np.exp(1j*np.outer(u,w.k))@w.H[-1,0]
    base=np.column_stack((xy.real*p.scale[0],xy.imag*p.scale[1],np.zeros(2)));D=base.copy()
    W=(np.exp(1j*np.outer(u,b.mode))*np.where(b.cs,-1j,1)).real*(b.mode==1)[None,:]
    baseW=rad[None,:,None]*W[:,None,:]*p.scale[b.ax][None,None,:]
    vals=np.einsum('ijk,jk->ik',baseW,z[:n].reshape(len(rad),len(b.mode)))
    for axis in (0,1):D[:,axis]+=vals[:,b.ax==axis].sum(axis=1)
    L=np.linalg.inv(np.linalg.cholesky(base@base.T));T=L@D;R=T@T.T-np.eye(2)
    if not linear:return R
    rows=[]
    for v in (np.array([1.,0.]),np.array([0.,1.]),np.array([2**-.5,2**-.5])):
        a=v@L;vec=v@T;d=2*np.einsum('i,ijk->jk',a,baseW)*vec[b.ax][None,:]
        rows.append(np.r_[d.ravel(),np.zeros(len(z)-n)])
    return R,np.stack((rows[0],rows[2]-.5*(rows[0]+rows[1]),rows[1]))
def table(p,m,z,y,u):
    res=[]
    for j in range(0,len(y),320):
        ev=np.linalg.eigvalsh(evaluated(p,m,z,y[j:j+320],u[j:j+320]));res.extend(np.column_stack((-ev[:,0],ev[:,1])))
    return np.asarray(res)
def sampled(p,m,z,ys,us,keep,refine):
    yy,uu=np.meshgrid(ys,us,indexing='ij');A=table(p,m,z,yy.ravel(),uu.ravel()).reshape((len(ys),len(us),2))
    from scipy.ndimage import maximum_filter
    points=[]
    for k in range(2):
        a=A[:,:,k];ii,jj=np.where(a==maximum_filter(a,size=(7,7),mode=('nearest','wrap')))
        ix=np.argsort(a[ii,jj])[-keep:]
        points.extend((int(k),float(ys[ii[j]]),float(us[jj[j]]),float(a[ii[j],jj[j]])) for j in ix)
    if refine:
        # Batched pattern searches on physical material coordinates, including fixed initial-cell seams.
        ids=np.array([q[0] for q in points],int);y=np.array([q[1] for q in points]);u=np.array([q[2] for q in points]);v=np.array([q[3] for q in points])
        offs=np.array([[a,b] for a in (-1,0,1) for b in (-1,0,1)])
        for level in range(10):
            dy=.5**(level//2)/(len(ys)-1);du=TAU*.5**(level//2)/len(us)
            Y=np.clip(y[:,None]+dy*offs[:,0],0,1-1e-7);U=(u[:,None]+du*offs[:,1])%TAU
            # The current physical knot and unchanged initial knot need separate candidates.
            Y=np.column_stack((Y,np.minimum(np.rint(y*512)/512,1-1e-7),y));U=np.column_stack((U,u,u))
            n=p.c.size;C,D,_=m.fields(y,u);rad=z[n:n+m.nk];actual=y+C@rad;target=np.clip(np.rint(512*actual)/512,0,1-1e-7)
            Y[:,-1]=np.clip(y-(actual-target)/(1+D@rad),0,1-1e-7)
            for _ in range(2):
                c,d,_=m.fields(Y[:,-1],u);Y[:,-1]=np.clip(Y[:,-1]-(Y[:,-1]+c@rad-target)/(1+d@rad),0,1-1e-7)
            val=table(p,m,z,Y.ravel(),U.ravel()).reshape(len(y),-1,2);arr=np.take_along_axis(val,ids[:,None,None],axis=2)[:,:,0]
            j=arr.argmax(1);i=np.arange(len(j));better=arr[i,j]>=v;v=np.where(better,arr[i,j],v);y=np.where(better,Y[i,j],y);u=np.where(better,U[i,j],u)
        points.extend(list(zip(ids,y,u,v)))
    return float(max(A.max(),abs(np.linalg.eigvalsh(pole(p,z))).max(),max(q[3] for q in points))),points
def cone_step(p,m,z,contacts,geom,ex,trust):
    n=p.c.size;N=len(z);yu=np.array(sorted(contacts));parts=[]
    for j in range(0,len(yu),64):
        a=yu[j:j+64];parts.append(evaluated(p,m,z,a[:,0],a[:,1],True))
    rp,jp=pole(p,z,True);parts.append((rp[None],jp[None]));R=np.concatenate([a for a,_ in parts]);J=np.concatenate([b for _,b in parts]);mid=.5*(R[:,0,0]+R[:,1,1]);dif=.5*(R[:,0,0]-R[:,1,1])
    jm=.5*(J[:,0]+J[:,2]);jd=.5*(J[:,0]-J[:,2]);forms=[];rhs=[];cones=[]
    for sign in (1,-1):
        # Clarabel uses Ax+s=b. The slack vector is (tau-sign*mid, dif, R12).
        A=np.stack((sign*jm,-jd,-J[:,1]),axis=1).reshape(-1,N)
        tau=np.tile([-1.,0,0],len(R));forms.append(sparse.hstack((sparse.csc_matrix(A),tau[:,None]),format='csc'))
        rhs.append(np.column_stack((-sign*mid,dif,R[:,0,1])).ravel());cones.extend(clarabel.SecondOrderConeT(3) for _ in R)
    focal=[];fb=[]
    for y,u in sorted(geom):
        o=ex.obj(y,u);st,rows,_,ii=o.station(0,z[:n],True)
        if not len(ii):continue
        k0=3
        for kap in st[2][0]:
            h=abs(kap)*ROLL
            if h<=.92:continue
            v=np.zeros(N);v[ii]=rows[k0]/(3*np.clip((h-.92)/.08,.15,3));k0+=1;focal.append(v);fb.append(.986-h)
    if not focal:raise ValueError('no actual focal contacts')
    F=np.asarray(focal);forms.append(sparse.hstack((sparse.csc_matrix(F),sparse.csc_matrix((len(F),1)))));rhs.append(np.asarray(fb));cones.append(clarabel.NonnegativeConeT(len(F)))
    scale=np.r_[np.full(n,trust),np.full(N-n,trust*.10)]/np.maximum(1.,np.maximum(np.abs(J).max(axis=(0,1)),abs(F).max(axis=0)))
    A=sparse.vstack(forms,format='csc')@sparse.diags(np.r_[scale,1.]);I=sparse.eye(N,format='csc')
    A=sparse.vstack((A,sparse.hstack((I,sparse.csc_matrix((N,1)))),sparse.hstack((-I,sparse.csc_matrix((N,1))))),format='csc')
    rhs.extend([np.ones(N),np.ones(N)]);cones.append(clarabel.NonnegativeConeT(2*N))
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=130
    H=sparse.diags(np.r_[np.full(N,.0002),0.],format='csc')
    rr=clarabel.DefaultSolver(H,np.r_[np.zeros(N),1.],A,np.concatenate(rhs),cones,opts).solve()
    if str(rr.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(rr.status))
    return scale*np.asarray(rr.x[:-1]),dict(status=str(rr.status),tau=float(rr.x[-1]),cones=len(R)*2,focal=len(F))
def joint_run(root,out):
    out.mkdir(exist_ok=True);fw,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');fd,=root.rglob('actual-015-closed-cap-after-focal-exchange.npz')
    old,=root.rglob('actual-015-focal-exchange.json');history=json.loads(old.read_text());d=np.load(fd)
    w=World(fw);waist=Waist(w);ns=int(d['ns']);mm=int(d['mm']);p=Paired(w,waist,d['world'],ns,mm);m=Material(18,7)
    n=p.c.size;z=np.r_[d['world'],np.zeros(m.nc)];ex=Exchange(w,waist,ns,mm)
    print('ACTUAL PHYSICAL PARENT',hashlib.sha256(fd.read_bytes()).hexdigest(),n,m.nc,flush=True)
    y=np.linspace(.013,.968,39);u=(np.arange(39)*2.39996)%TAU;v=np.sin(np.arange(len(z))*.816+.31);v/=np.linalg.norm(v)
    _,J=evaluated(p,m,z,y,u,True);eps=1e-7;fdR=(evaluated(p,m,z+eps*v,y,u)-evaluated(p,m,z-eps*v,y,u))/(2*eps)
    fdv=fdR[:,[0,0,1],[0,1,1]];jv=J@v;err=float(abs(fdv-jv).max()/(1+abs(fdv).max()));print('FULL THREE GRAM JOINT DERIVATIVE',err,flush=True)
    raw=evaluated(p,m,z,y,u);gap=0.
    for i in (0,11,22,38):
        cap=Cap(w,waist,y[i:i+1],u[i:i+1],.15,ns,mm);stats=cap.station(0,z[:n]);gap=max(gap,float(abs(raw[i]-stats[-1][0]).max()))
    print("INDEPENDENT FULL MATRIX AGAINST ORIGINAL PHYSICAL BANK",gap,flush=True)
    rp,jp=pole(p,z,True);pd=(pole(p,z+eps*v)-pole(p,z-eps*v))/(2*eps);perr=float(abs(pd[[0,0,1],[0,1,1]]-jp@v).max())
    near=evaluated(p,m,z,np.full(5,1-1e-9),np.linspace(0,5,5));plim=float(abs(np.linalg.eigvalsh(near)-np.linalg.eigvalsh(rp)).max())
    print("CARTESIAN POLE AND LIMIT",np.linalg.eigvalsh(rp).tolist(),perr,plim,flush=True)
    if err>2e-5 or gap>1e-8 or perr>2e-6 or plim>2e-5:raise ValueError(('combined derivative',err,gap,perr,plim))
    sy=np.unique(np.r_[np.arange(1024)/1024,np.arange(ns)/ns,1-1e-7]);su=TAU*(np.arange(263)+.739)/263
    banks=[Cap(w,waist,s,su,.15,ns,mm) for s in np.array_split(sy,12)]
    gsites=set((float(v[1]),float(v[2])) for h in history['history'] for v in h['worst'] if v[0]<2)
    def physical(z,refine=True):
        xs=[];f=-1.;support=np.inf
        for c in banks:
            q,a=fill(c,w,z[:n]);f=max(f,q['focal']);support=min(support,q['support']);xs.extend(b for b in a if b[0]<2)
        ss=[b for k in (0,1) for b in sorted((a for a in xs if a[0]==k),key=lambda a:-a[3])[:22]]
        if refine:
            more=ex.refine(ss,z[:n]);ss.extend(more);f=max(f,max(a[3] for a in more))
        return f,support,ss
    yy=np.unique(np.r_[0.,(np.arange(107)+.486)/107,np.arange(ns)/ns,1-1e-7]);uu=TAU*(np.arange(161)+.197)/161
    other=list(root.rglob('actual-015-positive-two-coordinate-map.npz'))
    if other:
        cold=z.copy();ref=np.load(other[0]);chart=ref['map'];assert len(chart)==m.nc and int(ref['radial'])==m.n and int(ref['angular'])==7
        candidates=[]
        for fraction in (0.,.125,.25,.5,1.):
            candidate=np.r_[cold[:n],fraction*chart];lip=m.lip(candidate[n:])
            if lip<.7:
                value,_=sampled(p,m,candidate,yy,uu,20,True);candidates.append((value,fraction));print('SAME CURRENT WORLD REPRICED MATERIAL SEED',fraction,value,lip,flush=True)
        _,portion=min(candidates);z=np.r_[cold[:n],portion*chart]
    prev,rr=sampled(p,m,z,yy,uu,32,True);geo,sup,gg=physical(z)
    print('ORIGINAL ATTAINED PHYSICAL AND MATERIAL PEAKS',prev,geo,sup,flush=True)
    sites=set();stepdata=[];trust=.058
    for it in range(15):
        sites.update((float(a[1]),float(a[2])) for a in rr);gsites.update((float(a[1]),float(a[2])) for a in gg)
        dx,solver=cone_step(p,m,z,sites,gsites,ex,trust);accept=False
        if dx is not None:
            for j in range(11):
                a=2.**-j;zz=z+a*dx;lip=m.lip(zz[n:])
                if lip>=.70:continue
                sample,ss=sampled(p,m,zz,yy,uu,32,False)
                if sample>=prev-3e-7:
                    sites.update((float(k[1]),float(k[2])) for k in sorted(ss,key=lambda q:-q[3])[:5]);continue
                f,support,gs=physical(zz,False)
                if f>=.990 or support<.27:
                    gsites.update((float(q[1]),float(q[2])) for q in gs);continue
                q,ss=sampled(p,m,zz,yy,uu,32,True);ff,sp,gs=physical(zz)
                if q>=prev-3e-7 or ff>=.990:
                    sites.update((float(k[1]),float(k[2])) for k in sorted(ss,key=lambda q:-q[3])[:7]);gsites.update((float(k[1]),float(k[2])) for k in gs);continue
                z=zz;prev=q;geo=ff;sup=sp;rr=ss;gg=gs;trust=min(.12,1.25*trust);accept=True
                obj=dict(iteration=it,alpha=a,peak=q,focal=ff,support=sp,global_Lip=lip,solver=solver,world_norm=float(np.linalg.norm(zz[:n]-d['world'])),material_norm=float(np.linalg.norm(zz[n:])))
                stepdata.append(obj);print('ACCEPTED JOINT FULL CONE',json.dumps(obj),flush=True)
                np.savez_compressed(out/'actual-joint-015-physical-and-material.npz',world=z[:n],material=z[n:],t=.15,ns=ns,mm=mm,waist=d['waist'],material_radial=m.n,material_angular=7);break
        if not accept:
            trust*=.35;print('UNACCEPTED JOINT DIRECTION',it,solver,trust,flush=True)
            if trust<.0001:break
    yy=np.unique(np.r_[0.,(np.arange(173)+.749)/173,np.arange(ns)/ns,1-1e-7]);uu=TAU*(np.arange(251)+.824)/251;held,_=sampled(p,m,z,yy,uu,56,True)
    whole=Cap(w,waist,np.r_[0.,(np.arange(231)+.77)/231,1-2e-7],TAU*(np.arange(331)+.174)/331,.15,ns,mm).audit(z[:n],True)
    ret=dict(steps=stepdata,independent_registered_peak=held,raw_physical=whole,last_focal=geo,last_support=sup,global_Lip=m.lip(z[n:]),source_object=hashlib.sha256(fd.read_bytes()).hexdigest())
    (out/'actual-joint-015-price.json').write_text(json.dumps(ret,separators=(',',':')));print('INDEPENDENT JOINT COMPLETE CAP',json.dumps({k:v for k,v in ret.items() if k!='steps'}),flush=True)
if __name__=='__main__':joint_run(Path(sys.argv[1]),Path(sys.argv[2]))
