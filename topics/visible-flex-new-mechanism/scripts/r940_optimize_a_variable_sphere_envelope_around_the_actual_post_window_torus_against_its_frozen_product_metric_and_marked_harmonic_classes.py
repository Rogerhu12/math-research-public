"""Minimize the frozen product tensor mismatch by actual variable normal envelopes of the post-window torus."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.linalg import qr
from flint import arb,ctx
from parallel_envelope import Center,bump,power_pairs,power_direction
from latest_post_window_world import Actual
from finite_cylindrical_world_cones import spectrum,period_data
from physical_conormal_world import focal
from joint_period_physical_torus_step import points,unique_rows,distances,report
from affine_conformal_rows import Periods
from actual_parabolic_arc_loads import actual_sites,edge_response

DEN=2**31


def dictionary(A,b,q):
    axes=np.eye(3);H=A.ref.at(q);candidates=[]
    for t in np.unique(np.r_[A.ts[::26],A.ts[[0,1,2,140,164,192,328,-1]]]):
        F,T,n,N=A.query(t,q);X=F-b*n
        err,L,e,V=spectrum(T,H);ii,jj=np.unravel_index(np.argsort(err.ravel())[-36:],err.shape)
        for i,j in zip(ii,jj):
            v=(V[i,:,j]@L[i])@T[i];v/=np.linalg.norm(v)
            candidates.append((float(err[i,j]),X[i],v,n[i]))
        k,ix=focal(T,N,limit=8)
        for i,kk in zip(ix,k):candidates.append((.31*A.r*np.sqrt(kk),X[i],T[i,0]/np.linalg.norm(T[i,0]),n[i]))
    locations=[]
    for score,x,v,n in sorted(candidates,key=lambda c:-c[0]):
        if all(np.linalg.norm(x-old[0])>.32 for old in locations):locations.append((np.rint(x*256)/256,v,n))
        if len(locations)>=13:break
    terms=[]
    for i,(x,v,n) in enumerate(locations):
        dirs=[v,np.cross(n,v)];r=.42 if i%2==0 else .59
        center=x.tolist();zero=np.zeros(3);M=np.zeros((3,3))
        terms.append((center,r,zero.tolist(),M.tolist(),1))
        for u in dirs:
            u=np.rint(128*u);u=u/np.linalg.norm(u)
            terms.append((center,r,u.tolist(),M.tolist(),0))
            terms.append((center,r,zero.tolist(),np.outer(u,u).tolist(),0))
        e=np.cross(n,v)+v;e/=np.linalg.norm(e)
        terms.append((center,r,zero.tolist(),np.outer(e,e).tolist(),0))
    return terms


def columns(C,terms):
    ds=[C.response(*bump(C.X,*q)) for q in terms]
    return tuple(np.stack(a,axis=-1) for a in zip(*ds))


def world(C,terms,c):
    if np.count_nonzero(c)==0:return C.F,C.T,C.n,C.N,None
    h=np.zeros(len(C.X));g=np.zeros_like(C.X);H=np.zeros((len(g),3,3))
    for v,q in zip(c,terms):
        if v:
            a,b,d=bump(C.X,*q);h+=v*a;g+=v*b;H+=v*d
    return C.evaluate(h,g,H,r=0.)


def weights(clock,t,bank):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    u=np.clip((t-clock[j])/(clock[j+1]-clock[j]),0.,1.)
    return ((1-u)*bank[j]+u*bank[j+1])/DEN


def terminal_factors(A,b,terms):
    # The mathematical centers are evaluated from the actual parent and its exact material marks.
    labels=np.unique([i for source in A.proof['signed'] for i in source['labels']])
    F,_,n,_=A.query(1.,points((25,29))[labels]);X=F-b*n;out=[]
    for c,w,_,_,_ in terms:
        d2=((X-np.asarray(c))**2).sum(1).min();out.append(np.clip((d2-w*w)/((w+.025)**2-w*w),0.,1.))
    return np.array(out)


def positive_mass(n,N):
    b=np.einsum('pi,pi->p',n,np.cross(N[:,0],N[:,1]))
    return float(np.maximum(b,0.).mean()),b


def area_direction(C,du,terms,target):
    # Both rows use the original material as the measure coordinate.  The harmonic periods
    # and the unfiltered registered area density therefore generate independent loads.
    hs=[];gs=[]
    for term in terms:
        h,g,_=bump(C.X,*term);hs.append(h);gs.append(np.einsum('pia,pa->pi',C.E,g))
    phi=np.stack(hs,axis=1);v=np.stack(gs,axis=1);D=np.linalg.inv(C.Di)
    G=C.T@C.T.swapaxes(-1,-2);J=np.sqrt(np.linalg.det(G));trS=np.trace(C.S@D,axis1=1,axis2=2)
    weak=C.b*np.einsum('pmi,pij,pnj,p->mn',v,D,v,J,optimize=True)-phi.T@(phi*(J*trS)[:,None])
    dlog=np.einsum('pia,pian->pn',np.linalg.solve(G,C.T),du)
    direct=phi.T@(dlog*J[:,None])
    dest=phi.T@(np.sqrt(np.linalg.det(target))-J)
    norm=np.sqrt((phi*phi).T@J);active=norm>1e-5*max(norm.max(),1.)
    area_row=(J@dlog)/J.sum();area_res=float(np.log(J.sum()/np.sqrt(np.linalg.det(target)).sum()))
    if not active.any():return np.zeros(len(terms)),[0,0.,0.],area_row,area_res
    W=direct[active]/norm[active,None];b=dest[active]/norm[active]
    g=-W.T@b;g/=(1e-25+np.abs(g).sum())
    # Compare the Galerkin integration-by-parts evaluation with the direct full-world derivative.
    discrepancy=float(np.linalg.norm(weak-direct)/max(np.linalg.norm(direct),1e-20))
    return g,[int(active.sum()),float(np.linalg.norm(b)/np.sqrt(len(J))),discrepancy],area_row,area_res


def optimize(A,b,t,q,gq,hq,hg,H,href,terms,period_cap,terminal):
    m=len(terms)
    if t==0:return np.zeros(m),[0.,None]
    S=Center(*A.query(t,q),b);_,dt,_,_=columns(S,terms)
    err,L,_,V=spectrum(S.T,H);p,j=np.unravel_index(np.argsort(err.ravel())[-180:],err.shape)
    w=np.einsum('pi,pij->pj',V[p,:,j],L[p]);z=np.einsum('pi,pia->pa',w,S.T[p])
    G=2*(2*j-1)[:,None]*np.einsum('pi,piam,pa->pm',w,dt[p],z)
    Z=Center(*A.query(t,gq),b);_,dz,dnu,dn=columns(Z,terms)
    k,_,dK=focal(Z.T,Z.N,dz,dn,180)
    U=Center(*A.query(t,hq),b);_,du,_,ndu=columns(U,terms)
    h=Periods(U.T.reshape(*hg,2,3)).H;Lh=np.linalg.inv(np.linalg.cholesky(href))
    ev,Q=np.linalg.eigh(Lh@h@Lh.T);cl=(Lh.T@Q).T
    raw=np.zeros((len(hq),6,3,m));raw[:,1:3]=du
    refclasses=np.array([[1.,0.],[0.,1.],[1.,1.]])@Lh
    classes=np.vstack((cl,refclasses));_,log_energy,allJ=period_data(U.T,hg,classes,[(np.arange(len(hq)),raw)])
    J=allJ[:2];ec=np.exp(log_energy[2:]);denergy=ec[:,None]*allJ[2:]
    eta=.5*(ec[2]-ec[0]-ec[1])/ec[0]
    deta=(.5*(denergy[2]-denergy[0]-denergy[1])-eta*denergy[0])/ec[0]
    logs=np.log(ev);pr=period_cap if t!=A.ts[328] else min(period_cap,max(abs(logs))*.994)
    cons=[];rhs=[]
    def block(X,tau,y):
        cons.append(np.column_stack((X,np.zeros_like(X),np.full(len(X),tau))));rhs.extend(y)
    block(G,-1.,-err[p,j]);block(A.r**2*dK,0.,1-1e-5-A.r**2*k)
    Hcols=np.stack([bump(Z.X,*term)[0] for term in terms],axis=1)
    tree=cKDTree(Z.X)
    for l,i,j,d,di,pk in power_pairs(Z,Z.F,Z.n,A.r,tree):
        low=np.argsort(pk)[:140]
        dp=power_direction(Z,l,i[low],j[low],d[low],di[low],Hcols,dnu)
        block(-dp,0.,pk[low]-2e-6)
    block(np.vstack((J,-J)),0.,np.r_[pr-logs,pr+logs])
    I=np.eye(m)
    for sign in (-1,1):
        cons.append(np.column_stack((sign*I,-I,np.zeros(m))));rhs.extend(np.zeros(m))
    # Bound the true whole endpoint displacement and the conormal angle at every material point.
    grad=np.array([3.01/a[1] for a in terms]);loss=1+1.42*abs(b)*grad
    cons.extend([np.r_[np.zeros(m),loss,0][None,:],np.r_[np.zeros(m),grad,0][None,:]])
    rhs.extend([.12 if t==1 else .21,.52])
    limits=[(0.,0.) if t==1 and z<1 else (-.07,.07) for z in terminal]
    density_load,density_check,area_row,area_res=area_direction(U,du,terms,A.ref.at(hq))
    invariant_rows=np.vstack((area_row,allJ[2],deta));invariant_res=np.array([area_res,np.log(ec[0]),eta])
    singular=np.linalg.svd(invariant_rows,compute_uv=False);piv=qr(invariant_rows,pivoting=True,mode='economic')[2][:3]
    density_check.extend([invariant_res.tolist(),singular.tolist(),piv.tolist(),invariant_rows[:,piv].tolist()])
    mass,curvature=positive_mass(U.n,U.N)
    weight=.5*(1+curvature/np.hypot(curvature,.01))
    dmass=(np.einsum('pi,pim->pm',np.cross(U.N[:,1],U.n),ndu[:,0])
           +np.einsum('pi,pim->pm',np.cross(U.n,U.N[:,0]),ndu[:,1]))
    volume_gradient=(weight@dmass)/len(U.n)
    contour_gradient,edge_check=edge_response(A,t,b,terms,(33,39))
    # A true trial contour has a material tangent, and runs counterclockwise about K>0.
    # Its exact normal variation is measured against the independent regularized area derivative.
    discrepancy=np.linalg.norm(contour_gradient-volume_gradient)/max(np.linalg.norm(contour_gradient),1e-20)
    direction=contour_gradient if edge_check[0] else volume_gradient
    gauss_load=(mass-A.mass0)*direction;gauss_load*=min(1.,abs(mass-A.mass0)/.25)/(1e-25+np.abs(gauss_load).sum())
    density_check.append([mass,A.mass0,edge_check,discrepancy])
    invariant_load=invariant_rows.T@invariant_res;invariant_load/=1e-25+np.abs(invariant_load).sum()
    z=linprog(np.r_[.015*density_load+.015*invariant_load+.004*gauss_load,np.full(m,1e-7),1.],A_ub=np.vstack(cons),b_ub=rhs,
              bounds=limits+[(0.,.07)]*m+[(0.,2.)],method='highs')
    return (z.x[:m] if z.success else np.zeros(m)),[float(err.max()),float(z.fun) if z.success else None,density_check]


def foot(Y,n,r):
    trees=[cKDTree(Y),cKDTree(Y+r*n),cKDTree(Y-r*n)];best=np.zeros(2)
    for s in (-1,1):
        side=Y+s*r*n
        for k,tree in enumerate((trees[0],trees[2 if s==1 else 1])):
            j=tree.query(side,k=6)[1];i=np.arange(len(Y))[:,None]+np.zeros_like(j)
            keep=i!=j;j=j[keep];i=i[keep];d=Y[j]-Y[i];den=(d*d).sum(1)
            if np.any(den<=0):raise ArithmeticError('coincident different held points')
            if k==0:v=2*r*abs((d*n[i]).sum(1))/den
            else:
                a=abs((d*(n[i]+n[j])).sum(1));v=r*(a+np.hypot(a,np.sqrt(den)*np.linalg.norm(n[i]-n[j],axis=1)))/den
            best[k]=max(best[k],float(v.max()))
    return best


def compare(A,b,terms,bank,clock,q,times,gains,feet=False):
    H=A.ref.at(q);res=np.zeros((len(gains),6));where=np.zeros((len(gains),3,3))
    for t in times:
        C=Center(*A.query(t,q),b);c=weights(clock,t,bank)
        center_tree=cKDTree(C.X) if feet else None
        for j,h in enumerate(gains):
            F,T,n,N,margins=world(C,terms,h*c)
            if margins is not None and np.min(margins)<=0:
                res[j]=np.maximum(res[j],1e12);continue
            e=spectrum(T,H)[0]
            k,ii=focal(T,N,limit=1);i=e.argmax(axis=0);v=np.r_[e[i,np.arange(2)],A.r*np.sqrt(k[0])];i=np.r_[i,ii[0]]
            for z,val in enumerate(v):
                if val>res[j,z]:res[j,z]=val;where[j,z]=[t,*q[i[z]]]
            if feet:
                res[j,3:5]=np.maximum(res[j,3:5],foot(F,n,A.r))
                res[j,5]=max(res[j,5],*(1-a[-1].min() for a in power_pairs(C,F,n,A.r,center_tree)))
    return res,where


def checks(A,b,terms):
    best=np.zeros(4);power_error=0.;registered=0.;active=0;material_checked=False;h=2**-17
    q=points((23,25),.413)
    for t in (0.,.371,.714,1.):
        C=Center(*A.query(t,q),b)
        for term in terms:
            y,grad,hes=bump(C.X,*term);ii=np.argmax(abs(y)+np.linalg.norm(grad,axis=1)+np.linalg.norm(hes,axis=(1,2)))
            if np.linalg.norm(hes[ii])+np.linalg.norm(grad[ii])+abs(y[ii])<1e-3:continue
            chosen=q[[ii]];V=C.response(y,grad,hes);lp=C.evaluate(-h*y,-h*grad,-h*hes)[:4];hp=C.evaluate(h*y,h*grad,h*hes)[:4]
            for j in range(4):best[j]=max(best[j],float(abs((hp[j][ii]-lp[j][ii])/(2*h)-V[j][ii]).max()/(1+abs(V[j][ii]).max())))
            active+=1
            if not material_checked and np.linalg.norm(hes[ii])+np.linalg.norm(grad[ii])>1:
                def one(q0):
                    cc=Center(*A.query(t,q0),b);a,d,H=bump(cc.X,*term)
                    return cc.evaluate(.007*a,.007*d,.007*H)
                u=one(chosen)
                tree=cKDTree(C.X)
                for l,i,j,d,di,K in power_pairs(C,C.F,C.n,A.r,tree,k=4):
                    a=np.flatnonzero((i==ii)|(j==ii))[:8]
                    if not len(a):continue
                    i,j,d,di=i[a],j[a],d[a],di[a]
                    val=power_direction(C,l,i,j,d,di,y[:,None],V[2][:,:,None])[:,0]
                    def evaluate(F,n):
                        f=np.einsum("pi,pi->p",F-C.X,n)
                        return 1+(2*(f[i]+l)*np.einsum("pi,pi->p",n[i],d)+(f[i]-f[j])*(f[i]+f[j]+2*l))/di
                    approx=(evaluate(hp[0],hp[2])-evaluate(lp[0],lp[2]))/(2*h)
                    power_error=max(power_error,float(np.max(abs(val-approx)/(1+abs(val)))))
                for k in range(2):
                    e=h*np.eye(2)[k];lo=one((chosen-e)%1);hi=one((chosen+e)%1)
                    for j,j0 in ((0,1),(2,3)):
                        registered=max(registered,float(abs((hi[j]-lo[j])/(2*h)-u[j0][:,k]).max()/(1+abs(u[j0][:,k]).max())))
                material_checked=True
    if not material_checked or not active or max(max(best),registered,power_error)>3e-5:raise ArithmeticError(('actual strong world jet verification',best,registered,power_error,active))
    return [best.tolist(),registered,power_error,active]


def run():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Actual(p)
    b=getattr(A,"center_depth",.125);clock=np.unique(np.r_[A.ts[::12],A.ts[[0,1,2,3,23,140,144,164,168,191,192,193,194,195,230,292,327,328,-1]],(np.arange(19)+.39)/19])
    q=unique_rows(np.vstack((points((33,37),.313),A.qh[::7])));gq=unique_rows(np.vstack((points((43,47),.413),A.g['BG'].x[::4])))
    hg=(27,31);hq=points(hg);targetH=A.ref.period(hg);H=A.ref.at(q)
    periods=np.stack([Periods(A.query(t,hq)[1].reshape(*hg,2,3)).H for t in clock]);cap=float(distances(periods,targetH).max())
    first=Center(*A.query(0.,hq),b);A.mass0=positive_mass(first.n,first.N)[0]
    terms=actual_sites(A,b,dictionary(A,b,q));terminal=terminal_factors(A,b,terms);audit=checks(A,b,terms);bank=[];sol=[]
    for t in clock:
        c,info=optimize(A,b,t,q,gq,hq,hg,H,targetH,terms,cap,terminal);bank.append(np.rint(DEN*c).astype(np.int64));sol.append(info)
    raw_ticks=np.stack(bank);bank=raw_ticks.astype(float);bank[-1]*=terminal
    radii=np.array([term[1] for term in terms]);db=np.abs(bank)/DEN@(3.01/radii)
    if np.any(bank[0]) or db.max()>.521:raise ArithmeticError('physical normal cone interval')
    gain=[0.,1.,.5,.25,.125,.0625,.03125];loss=arb(0)
    for x,row in zip(raw_ticks[-1],terms):
        r0,r1=float(row[1]).as_integer_ratio();w=arb(r0)/r1
        loss+=arb(abs(int(x)))/DEN*(1+arb(142)/100*arb(abs(b))*arb(301)/(100*w))
    signed=[[str(((s*A.raw_mark_scale)/A.D).lower()) for s in A.signed] for beta in gain]
    imgs=[str((A.image-beta*loss).lower()) for beta in gain]
    wt=np.unique(np.r_[clock,A.ts[::6],(np.arange(31)+.579)/31]);work,wa=compare(A,b,terms,bank,clock,q,wt,gain)
    ids=[0]+[j for j in range(1,len(gain)) if work[j,:2].max()<work[0,:2].max()-1e-8 and work[j,2]<1.005 and min(map(arb,signed[j]))>arb(3)/10 and arb(imgs[j])>0]
    hg=(43,47);pq=points(hg);T0=A.ref.period(hg);pt=np.unique(np.r_[clock,A.ts[::3],(np.arange(37)+.603)/37]);HS=[];areas=[];masses=[]
    for t in pt:
        C=Center(*A.query(t,pq),b);z=weights(clock,t,bank);gr=[];ar=[];ms=[]
        for i in ids:
            _,T,n,N,_=world(C,terms,gain[i]*z);P=Periods(T.reshape(*hg,2,3));gr.append(P.H);ar.append(float(P.density.mean()));ms.append(positive_mass(n,N)[0])
        HS.append(gr);areas.append(ar);masses.append(ms)
    HS=np.asarray(HS);areas=np.asarray(areas);masses=np.asarray(masses);harm={}
    for j,i in enumerate(ids):
        h=HS[:,j];i328=np.flatnonzero(pt==A.ts[328])[0];i140=np.flatnonzero(pt==A.ts[140])[0]
        harm[i]=[float(distances(h,T0).max()),float(distances(h,h[0]).max()),float(distances(h[[i140]],h[0])[0]),float(distances(h[[i328]],h[0])[0]),float(abs(np.log(areas[:,j]/areas[0,j])).max()),float(masses[0,j]),float(masses[-1,j]),float(np.abs(masses[:,j]-masses[0,j]).max())]
    ids=[0]+sorted([i for i in ids[1:] if harm[i][0]<=harm[0][0]+2e-7 and max(harm[i][2:4])<=max(harm[0][2:4])+2e-7],key=lambda j:work[j,:2].max())[:3]
    qq=unique_rows(np.vstack((A.qh,gq,points((53,59),.697),wa.reshape(-1,3)[:,1:])))
    times=np.unique(np.r_[A.ts,clock,(np.arange(81)+.819)/81]);held,at=compare(A,b,terms,bank,clock,qq,times,[gain[i] for i in ids])
    fq=unique_rows(np.vstack((points((39,43),.613),gq[::2],at.reshape(-1,3)[:,1:])));geo={}
    retain=[j for j in range(1,len(ids)) if held[j,:2].max()<held[0,:2].max()-1e-8 and held[j,2]<1]
    if retain:
        measured,_=compare(A,b,terms,bank,clock,fq,times,[gain[ids[j]] for j in retain],True)
        for j,row in zip(retain,measured):geo[ids[j]]=row[2:].tolist()
    ok=[j for j in retain if max(geo[ids[j]])<1.];chosen=ids[min(ok,key=lambda j:held[j,:2].max())] if ok else 0
    rec=dict(actual_world=A.world,target=A.ref.sha,center_offset=b,terms=terms,clock=clock.tolist(),fits=sol,derivatives=audit,
             work=work.tolist(),held_ids=ids,held=held.tolist(),held_sites=at.tolist(),gains=gain,marked_periods_area=harm,feet=geo,signed=signed,image=imgs,
             D=str(A.D),terminal_displacement=str(loss.upper()),terminal_mark_factors=terminal.tolist(),global_bound_gradient=float(db.max()),selected=chosen,grid=[len(times),len(qq),len(fq)])
    report(o,'a_variable_normal_envelope_on_the_actual_post_window_physical_torus_against_the_same_frozen_product_tensor.json',rec)
    np.savez_compressed(o/'scalar_world_sphere_envelope_coefficients_of_the_latest_post_window_torus.npz',clock=clock,ticks_before_terminal_mark_factors=raw_ticks,terminal_mark_factors=terminal,denominator=DEN,selected=gain[chosen],b=b)
    print('post-window true envelope with frozen tensor',A.world,A.ref.sha,chosen,held.tolist(),geo,harm,signed,imgs,flush=True)


if __name__=='__main__':run()
