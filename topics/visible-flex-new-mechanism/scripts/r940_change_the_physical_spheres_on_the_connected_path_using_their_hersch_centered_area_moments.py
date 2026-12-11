"""Differentiate the Hersch-centered conformal area moments on the actual closed spherical meshes."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)

def normalize_jac(x,dx):
    mag=np.linalg.norm(x,axis=1);y=x/mag[:,None]
    return y,(dx-y[:,None,:]*np.einsum('ni,nki->nk',y,dx)[:,:,None])/mag[:,None,None]

def chart(u,f,x,dx):
    n=len(x);k=dx.shape[1];f=np.asarray(f,int);tri=x[f];E=(tri[:,1:]-tri[:,:1]).transpose(0,2,1)
    G=E.transpose(0,2,1)@E;B=np.linalg.inv(G);area=np.sqrt(np.linalg.det(G))/2
    D=np.array([[-1.,1.,0.],[-1.,0.,1.]]);base=B@D
    K=area[:,None,None]*(D.T@base)
    row,col=np.repeat(f,3,axis=1).ravel(),np.tile(f,(1,3)).ravel()
    mat=coo_matrix((K.ravel(),(row,col)),shape=(n,n)).tocsc();solve=splu(mat[1:,1:])
    poles=unit(np.array([[1,1,1],[-1,-1,1],[1,-1,-1],[-1,1,-1]],float));fc=unit(u[f].sum(axis=1))
    ids=cKDTree(fc).query(poles)[1];anchors=cKDTree(u).query(unit(np.array([[.2,1,.1],[-1,-.3,.5],[.7,-.5,-.2]])))[1]
    rhs=np.zeros((n,8))
    for i,t in enumerate(ids):
        s=np.sqrt(G[t,0,0]);rhs[f[t],2*i]=D[0]/s;rhs[f[t],2*i+1]=s/(2*area[t])*(D[1]-G[t,0,1]/G[t,0,0]*D[0])
    z=np.vstack((np.zeros((1,8)),solve.solve(rhs[1:])))
    w=np.bincount(f.ravel(),weights=np.repeat(area/3,3),minlength=n);ws=w.sum();w/=ws
    dw=np.zeros((n,k));dz=np.zeros((n,k,8))
    for b in range(0,k,10):
        e=min(k,b+10);dtri=dx[f,b:e,:];dE=(dtri[:,1:]-dtri[:,:1]).transpose(0,2,3,1);g1=E[:,None].transpose(0,1,3,2)@dE;dg=g1+g1.transpose(0,1,3,2)
        da=area[:,None]*np.einsum('fij,fkji->fk',B,dg)/2
        dK=da[:,:,None,None]*(D.T@base)[:,None]-area[:,None,None,None]*(base.transpose(0,2,1)[:,None]@dg@base[:,None])
        rel=np.zeros((n,e-b,8));load=dK@z[f][:,None]
        for ii in range(3):
            np.add.at(rel,f[:,ii],-load[:,:,ii,:]);np.add.at(dw[:,b:e],f[:,ii],da/3)
        for idx,t in enumerate(ids):
            s=np.sqrt(G[t,0,0]);ds=dg[t,:,0,0]/(2*s);mu=G[t,0,1]/G[t,0,0]
            dmu=(dg[t,:,0,1]-mu*dg[t,:,0,0])/G[t,0,0]
            rel[f[t],:,2*idx]+=(-ds[:,None]*D[0]/s**2).T
            der=(ds/s-da[t]/area[t])[:,None]*rhs[f[t],2*idx+1]-(s/(2*area[t]))*dmu[:,None]*D[0]
            rel[f[t],:,2*idx+1]+=der.T
        dz[1:,b:e]=solve.solve(rel[1:].reshape(n-1,-1)).reshape(n-1,e-b,8)
    if k:dw=(dw-w[:,None]*dw.sum(axis=0))/ws
    yy=np.zeros((n,3));dy=np.zeros((n,k,3));weights=(1-u@fc[ids].T)**3
    for j in range(4):
        zc=z[:,2*j]+1j*z[:,2*j+1];dzc=dz[:,:,2*j]+1j*dz[:,:,2*j+1];a,b,c=zc[anchors];da,db,dc=dzc[anchors]
        H=(zc-a)*(b-c);J=(zc-c)*(b-a);dH=(dzc-da)*(b-c)+(zc-a)[:,None]*(db-dc);dJ=(dzc-dc)*(b-a)+(zc-c)[:,None]*(db-da)
        v=H*J.conj();dv=dH*J.conj()[:,None]+H[:,None]*dJ.conj()
        y=np.stack((2*v.real,2*v.imag,abs(H)**2-abs(J)**2),axis=-1)
        dY=np.stack((2*dv.real,2*dv.imag,2*(H.conj()[:,None]*dH-J.conj()[:,None]*dJ).real),axis=-1)
        y,dY=normalize_jac(y,dY);yy+=weights[:,j,None]*y;dy+=weights[:,j,None,None]*dY
    yy,dy=normalize_jac(yy,dy)
    def boost(a):
        return ((1-a@a)*yy+2*(1+yy@a)[:,None]*a)/(1+2*(yy@a)+a@a)[:,None]
    ball=lambda a:a/np.sqrt(1+a@a)
    res=least_squares(lambda a:w@boost(ball(a)),np.zeros(3),gtol=2e-14,xtol=2e-14,ftol=2e-14,max_nfev=48);a=ball(res.x);Y=boost(a)
    den=1+2*(yy@a)+a@a;dot=yy@a
    dy=((1-a@a)*dy+2*np.einsum('nki,i->nk',dy,a)[:,:,None]*(a-Y)[:,None,:])/den[:,None,None]
    da=2*((1+dot)[:,None,None]*np.eye(3)-(yy+Y)[:,:,None]*a[None,None,:]+(a-Y)[:,:,None]*yy[:,None,:])/den[:,None,None]
    if k:
        aj=-np.linalg.solve(np.einsum('n,nij->ij',w,da),np.einsum('nk,ni->ik',dw,Y)+np.einsum('n,nki->ik',w,dy))
        dy+=(da@aj).transpose(0,2,1)
    det=np.linalg.det(Y[f]);sign=np.sign(np.median(det));F=Y[f];aa,bb,cc=F.transpose(1,0,2)
    area2=2*np.arctan2(det,1+np.sum(aa*bb+bb*cc+cc*aa,axis=1))
    meta=[float(area2.sum()/(4*np.pi)),int(np.count_nonzero(sign*det<=0)),float(np.linalg.norm(w@Y)),float(np.linalg.norm(a))]
    return Y,dy,w,dw,meta

def moments(u,f,x,dx,degrees=(2,3,4,5,6)):
    y,j,w,dw,meta=chart(u,f,x,dx);L=degrees;terms=[(l,) for l in L]+[(l,h) for i,l in enumerate(L[:3]) for h in L[:3][i:]]
    vals=np.zeros(len(terms));der=np.zeros((len(terms),dx.shape[1]));hh=np.empty((len(L),len(w)))
    for sl in np.array_split(np.arange(len(w)),max(1,(len(w)+383)//384)):
        T=np.clip(y[sl]@y.T,-1,1)
        for i,l in enumerate(L):hh[i,sl]=Legendre.basis(l)(T)@w
    for h,term in enumerate(terms):
        idx=[L.index(l) for l in term];v=np.prod(hh[idx],axis=0);vals[h]=w@v
        if not dx.shape[1]:continue
        dwc=v.copy();dnc=np.zeros_like(y);eta={}
        for z,i in enumerate(idx):
            eta[i]=eta.get(i,np.zeros(len(w)))+w*(hh[idx[1-z]] if len(idx)==2 else 1)
        for sl in np.array_split(np.arange(len(w)),max(1,(len(w)+383)//384)):
            T=np.clip(y[sl]@y.T,-1,1)
            for i,wt in eta.items():
                pol=Legendre.basis(L[i]);p=pol(T);dp=pol.deriv()(T);dwc[sl]+=p@wt
                dnc[sl]+=(dp*(wt[sl,None]*w[None,:]+w[sl,None]*wt[None,:]))@y
        der[h]=dwc@dw+np.einsum('ni,nki->k',dnc,j)
    return vals,der,meta

def triangle_map(vertices,faces,values,q):
    """Inverse direction of a homogeneous triangle and its full ambient first derivative."""
    faces=np.asarray(faces,int);tri=vertices[faces];inv=np.linalg.inv(tri.transpose(0,2,1))
    cand=cKDTree(unit(tri.mean(axis=1))).query(q,k=min(36,len(faces)))[1]
    weights=np.einsum('nkij,nj->nki',inv[cand],q);score=weights.min(axis=2)
    pick=score.argmax(axis=1);t=cand[np.arange(len(q)),pick]
    for i in np.flatnonzero(score.max(axis=1)<-2e-11):
        aa=inv@q[i];k=aa.min(axis=1).argmax()
        if aa[k].min()<-2e-10:raise ValueError('finite angular chart does not cover direction')
        t[i]=k
    M=values[faces[t]].transpose(0,2,1)@inv[t];y=(M@q[:,:,None])[:,:,0];r=np.linalg.norm(y,axis=1);y/=r[:,None]
    J=(M-y[:,:,None]*np.einsum('ni,nij->nj',y,M)[:,None,:])/r[:,None,None]
    return y,J

def chart_price(sc,u,f,can,canonical_directions,old_clock,first_canonical,joint):
    p,_=old_clock(u)
    ht,_=triangle_map(u,f,can,p)
    A,S,B=np.linalg.svd(ht.T@first_canonical)
    Q=A@np.diag([1.,1.,np.linalg.det(A@B)])@B
    rays=canonical_directions@Q.T;d,J=triangle_map(can,f,u,rays)
    G,X,_=sc.metric(d);E=joint.local_frame(canonical_directions)
    D=joint.gram(joint.local_frame(d),J@(Q@E))
    H=joint.gram(D,G@D)
    return H,X,S/len(p),Q

def main():
    import json,sys
    from pathlib import Path
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    import r940_connect_the_actual_spherical_curvature_regions_before_selecting_the_entire_physical_time_path as pathmod
    last,actual,prev,joint,pair=pathmod.last,pathmod.actual,pathmod.prev,pathmod.joint,pathmod.pair
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda name:np.load(next(root.rglob(name)))
    path=get('actual-time-dependent-physical-coefficient-bridge.npz');geo=get('whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz');evs=geo['records'];route=geo['route']
    v=path['donor'];goal=float(path['target']);ref=path['reference'];delta=float(path['delta'])
    cA=path['base'];cB=path['old'];dc=path['end_correction'];axes=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    end=get('new-terminal-physical-sphere-and-registered-clock.npz');old=get('complete-sampled-physical-bridge-and-new-material-layers.npz')
    par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    ang,w=joint.quad(cfg['quadrature']);tab=m.tab(ang);R=.8245090603834353+cfg['reserve']
    def init(ss):
        t,a,b=[np.interp(ss,evs[:,0],evs[:,j]) for j in (1,2,6)]
        return t,(1-a)*last.mix(t,cA)+a*(last.mix(t,cB)+last.late(t)*dc)+b*v
    def section(c):
        z=prev.fit_mass(c,v,tab,w,goal)[0]
        return prev.Section(m,z,delta,tab,w,v,ref)
    def maps(n,t):
        j=min(31,int(t*32));a=t*32-j;p,J=pair.maps(par,cur,bal,n,t)
        p,J=joint.fixed_layers(p,J,old['centers'],old['layer_'+str(j)],1-a);p,J=joint.fixed_layers(p,J,old['centers'],old['layer_'+str(j+1)],a)
        return joint.fixed_layers(p,J,end['centers'],end['steps'],last.late(t))
    def observe(sc,level,der):
        u,f=joint.sphere(level)[:2];nl=[];xl=[]
        for nn in np.array_split(u,max(1,len(u)//220)):
            res=sc.metric(nn,der);xl.append(res[1])
            if der:nl.append(res[-1])
        x=np.vstack(xl);dx=np.concatenate(nl) if der else np.empty((len(x),0,3))
        return moments(u,f,x,dx)
    first=section(init(0.)[1]);des,_,met=observe(first,cfg['levels'][0],False)
    den=np.maximum(np.abs(des),np.array([.005]*5+[.00015]*6));goalvec=des/den
    guard=joint.sphere(cfg['guard'])[0];gt=m.tab(guard);raw=last.RawGeometry(axes,guard)
    n=joint.sphere(cfg['work'])[0];C=joint.sphere(cfg['maps'])[0];ww=np.full((2,len(n)),1/len(n));joint.measures=prev.marked
    g0,x0,_=first.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0));k=len(v)-1;nk=k+2*len(C)
    critical=evs[np.argmin(evs[:,3:6].min(axis=1)),0];mx=geo['metric'];peak=mx[np.argmax(np.maximum(-np.log(mx[:,3]),np.log(mx[:,4]))),0]
    kk=np.unique(np.clip(np.r_[0.,1.,np.linspace(0,1,cfg['stations']),critical,peak],0,1))
    kk=[z for i,z in enumerate(kk) if i==0 or z-kk[i-1]>.0002 or z==1.]
    positions=[];states=[];hists=[];deltas=[];results=[]
    for ii,ss in enumerate(kk):
        t,coeff=init(ss);sc=section(coeff);p,J=maps(n,t);hist=[];st=[];initial=sc.c.copy()
        # Terminal conditions already have their own marked price. This operation changes interior sections only.
        for it in range(cfg['steps'] if ss>1e-4 and ss<1-1e-4 else 0):
            rr=joint.evaluate(sc,p,J,L,x0,ww,C,True);val,jv,meta=observe(sc,cfg['levels'][0],True)
            vv=val/den-goalvec;jv=np.pad(jv/den[:,None],((0,0),(0,nk-k)))
            gs=actual.guards(sc,gt,R);ix=np.unique(np.argpartition(gs,25,axis=0)[:25].ravel())
            g,jg=actual.guards(sc,m.tab(guard[ix]),R,True);jg=np.pad(jg.reshape(-1,k),((0,0),(0,nk-k)))
            if ii==1 and it==0:
                dr=np.cos(np.arange(k)*.613);dr/=np.linalg.norm(dr);dd=1e-6
                cs=sc.c.copy();cs[1:]+=dd*dr;xx=observe(section(cs),cfg['levels'][0],False)[0]
                cs[1:]-=2*dd*dr;yy=observe(section(cs),cfg['levels'][0],False)[0]
                discrepancy=np.max(abs((xx-yy)/(2*dd)-jv[:,:k]@dr*den))
                print('ACTUAL FORTY EIGHT DIRECTION MEASURE DERIVATIVE CHECK',discrepancy,meta,flush=True)
                assert discrepancy<.003
            def block(j,q):
                slack=np.zeros((len(j),3));slack[:,q]=-1;return np.c_[j,-j,slack]
            A=np.vstack((block(rr['J'],0),block(-rr['J'],0),block(jv,1),block(-jv,1),block(-jg,2),np.r_[np.ones(2*nk),0,0,0][None]))
            b=np.r_[-rr['res'],rr['res'],-vv,vv,g.ravel(),cfg['trust']]
            bounds=[(0,cfg['shape_step'])]*k+[(0,cfg['map_step'])]*(nk-k)
            lp=linprog(np.r_[np.full(2*nk,.0007),1.,cfg['weight'],100.],A_ub=csr_matrix(A),b_ub=b,bounds=bounds+bounds+[(0,None)]*3,method='highs')
            if not lp.success:break
            d=lp.x[:nk]-lp.x[nk:2*nk];merit=rr['peak']+cfg['weight']*max(abs(vv))+100*max(0.,-np.min(gs));taken=False
            for a in .5**np.arange(11):
                z=sc.c.copy();z[1:]+=a*d[:k]
                try:ns=section(z)
                except (ValueError,AssertionError):continue
                pp,jj=joint.compose(p,J,C,a*d[k:]);va=joint.evaluate(ns,pp,jj,L,x0,ww,C)
                gu=actual.guards(ns,gt,R);nval,_,mta=observe(ns,cfg['levels'][0],False)
                if min(raw.budget(ns))<min(R,min(raw.budget(sc)))-.00002:continue
                merit2=va['peak']+cfg['weight']*max(abs(nval/den-goalvec))+100*max(0.,-np.min(gu))
                if merit2>=merit-2e-6:continue
                sc=ns;p,J=pp,jj;hist.append([a,va['peak'],max(abs(nval/den-goalvec)),merit2,*raw.budget(ns),*mta]);st.append(a*d[k:]);taken=True;break
            if not taken:break
        st=np.asarray(st).reshape(-1,2*len(C));states.append(st);deltas.append(sc.c-initial);positions.append(ss);hists.append(hist)
        print('ACTUAL PHYSICAL GREEN DIFFERENTIAL SECTION',ss,t,len(st),hist[-1:] if hist else [],flush=True)
        np.savez_compressed(out/'physical-area-moment-sphere-section-{:02d}.npz'.format(ii),coeff=sc.c,steps=st,history=hist)
    np.savez_compressed(out/'whole-time-spherical-shapes-with-physical-area-moment-directions.npz',stations=positions,corrections=deltas,centers=C,**{'layer_'+str(i):st for i,st in enumerate(states)})
    n=joint.sphere(cfg['validation'])[0];g0,x0,_=first.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0));fine=last.RawGeometry(axes,joint.sphere(cfg['guard']+1)[0]);check=[];charts=[]
    for ss in np.unique(np.r_[positions,np.linspace(0,1,cfg['final_times'])]):
        i=min(len(kk)-2,max(0,np.searchsorted(kk,ss,side='right')-1));a=(ss-kk[i])/(kk[i+1]-kk[i])
        t,cc=init(ss);sc=section(cc+(1-a)*deltas[i]+a*deltas[i+1]);p,J=maps(n,t)
        p,J=joint.fixed_layers(p,J,C,states[i],1-a);p,J=joint.fixed_layers(p,J,C,states[i+1],a)
        g,Y,_=sc.metric(p);B=joint.gram(joint.local_frame(p),J)@L.transpose(0,2,1);eig=np.linalg.eigvalsh(joint.gram(B,g@B))
        check.append([ss,t,eig.min(),eig.max(),*fine.budget(sc)])
        if min(abs(ss-q) for q in [0,.25,.5,.75,1])<1e-8:
            for level in cfg['levels']:
                va,_,meta=observe(sc,level,False);charts.append([ss,level,*meta,*va])
    result=np.array(check);W,mark=actual.measures(x0,Y,240)
    print('WHOLE PHYSICAL UNMARKED AREA MEASURE UPDATE',len(result),sum(len(s) for s in states),'spectrum',result[:,2].min(),result[:,3].max(),'radii',np.min(result[:,4:7],axis=0),'marks',mark,'centering and orientation',np.array(charts)[:,:6],flush=True)
    np.savez_compressed(out/'whole-spherical-movie-after-the-conformal-area-correction-check.npz',metric=result,uniformization=charts,weights=W,material=n)
    # Construct the full material correspondence on nine times via the two actual atlas maps.
    ul,fl=joint.sphere(cfg['chart_price'])[:2];vcan=joint.sphere(cfg['work'])[0];cfirst=None;actual_clocks=[];positions=[];spectral=[];rotations=[]
    for ss in np.linspace(0,1,9):
        i=min(len(kk)-2,max(0,np.searchsorted(kk,ss,side='right')-1));a=(ss-kk[i])/(kk[i+1]-kk[i])
        t,cc=init(ss);sc=section(cc+(1-a)*deltas[i]+a*deltas[i+1])
        xp=sc.metric(ul)[1];can,_,ww,_,meta=chart(ul,fl,xp,np.empty((len(xp),0,3)))
        if meta[1] or abs(abs(meta[0])-1)>.0001:
            print('EXPLICIT MATERIAL ATLAS FOLDS',ss,meta,flush=True);break
        if cfirst is None:cfirst=can.copy()
        def old_clock(u):
            p,J=maps(u,t);p,J=joint.fixed_layers(p,J,C,states[i],1-a)
            return joint.fixed_layers(p,J,C,states[i+1],a)
        H,X,sing,Q=chart_price(sc,ul,fl,can,vcan,old_clock,cfirst,joint)
        if not actual_clocks:C0=np.linalg.inv(np.linalg.cholesky(H))
        relative=np.linalg.eigvalsh(C0@H@C0.transpose(0,2,1));ev=np.linalg.eigvalsh(H)
        actual_clocks.append([ss,relative.min(),relative.max(),ev[:,0].min(),ev[:,1].max(),min(sing),*meta])
        positions.append(X);spectral.append(ev);rotations.append(Q)
    if len(positions)==9:
        D=np.asarray(spectral);mn=D[:,:,0].min(axis=0);mx=D[:,:,1].max(axis=0);width=(mx-mn)/(mx+mn)
        weights,mark=actual.measures(positions[0],positions[-1],240)
        print('ASSEMBLED THREE COMPONENT SPHERICAL MATERIAL REGISTRATION',np.min(np.asarray(actual_clocks)[:,1]),np.max(np.asarray(actual_clocks)[:,2]),'free common scalar minimax',max(width),'signed',mark,'least Wahba singular',min(s[5] for s in actual_clocks),flush=True)
        np.savez_compressed(out/'registered-physical-points-and-common-conformal-density-spectrum.npz',records=actual_clocks,spectrum=D,optimal_density=(mx+mn)/2,mesh=vcan,positions=positions,weights=weights,rotations=rotations)

if __name__=='__main__':main()
