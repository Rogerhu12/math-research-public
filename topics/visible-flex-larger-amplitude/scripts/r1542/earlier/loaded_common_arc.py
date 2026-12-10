"""A complete, non-graph spatial tangent movie seed on three distinct loaded crown geometries.
Generate unit meridian tangents with an allowed whole turn, then solve the
three displacement moments at fixed path length by one strictly convex field.
All tensors, curvature and path diagnostics come from the integrated position.
"""
import json,itertools,numpy as np
from scipy.integrate import cumulative_simpson,simpson
from scipy.spatial import ConvexHull,cKDTree
from scipy.optimize import least_squares
from scipy.spatial.distance import pdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from loaded_port import profile
from fixed_large_asymmetric_receiver import collar,sw
from ordinary_cuff_shallow_receiver import low
from arbitrarily_oriented_cap_gate import RY

def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(norm(a),1.e-14)[...,None]
def step(x):
    t=np.clip(x,0,1)
    return t**3*(10-15*t+6*t*t)
def dphi(a):
    m=a.shape[1];k=np.fft.rfftfreq(m)*m;k[-1]=0
    return np.fft.irfft(np.fft.rfft(a,axis=1)*(1j*k).reshape((1,-1)+(1,)*(a.ndim-2)),n=m,axis=1)
def geom(o,q,shift):
    a,R,H,d,tilt,b,*_=o;U=sw(q)@RY(tilt).T;W=sw(q+shift)
    p=a*U+[d,0,H];w=R*W+[0,0,b*(1+.05*np.pi/2)]
    return p,w,U,W
def seed(o,u,q,L,shift,winding,pitch,roll,co=None):
    q=np.r_[0.,q,2*np.pi]
    p,w,U,W=geom(o,q,shift);D=w-p;B=unit(D)
    T=sw(q+np.pi/2)
    A=unit(T-dot(T,B)[:,None]*B);C=np.cross(B,A)
    au=np.arctan2(dot(U,C),dot(U,A));aw=np.arctan2(dot(W,C),dot(W,A))
    raw=np.angle(np.exp(1j*(aw-au)))
    if abs(raw[0]+np.pi)<1.e-12:raw[0]=np.pi
    dif=np.unwrap(raw)
    wrap=float((dif[-1]-dif[0])/(2*np.pi))
    if abs(wrap)>.60:return None
    left=1-step((u-.025)/.205);right=1-step((1-u-.025)/.205)
    center=1-left-right
    t0=np.arccos(np.clip(dot(U,B),-1,1));t1=np.arccos(np.clip(dot(W,B),-1,1))
    th=left[:,None]*t0+right[:,None]*t1+center[:,None]*np.arccos(np.clip(pitch*norm(D)/L,-.96,.96))
    # The winding angle progresses with constant speed on the middle strip,
    # and identical flat germs at the endpoints of every material meridian.
    v=np.clip((u-.028)/.944,0,1);ep=.07
    frac=np.where(v<ep,v*v/(2*ep),np.where(v>1-ep,1-ep-(1-v)**2/(2*ep),v-ep/2))/(1-ep)
    az=au+frac[:,None]*(dif+2*np.pi*winding)+center[:,None]*roll
    if co is not None:
        qa=np.stack([np.ones_like(q)]+[f(j*q) for j in (1,2,3) for f in (np.sin,np.cos)],axis=1)
        r0=np.stack((center,center*(2*u-1)),axis=1)
        th+=r0@co[:14].reshape(2,7)@qa.T
        az+=r0@co[14:].reshape(2,7)@qa.T
    T0=np.cos(th)[:,:,None]*B+np.sin(th)[:,:,None]*(np.cos(az)[:,:,None]*A+np.sin(az)[:,:,None]*C)
    return p[1:-1],w[1:-1],U[1:-1],W[1:-1],D[1:-1],T0[:,1:-1]
def solve(u,D,L,T0):
    m=len(D);val=np.zeros((m,3));weight=(step((u-.035)/.11)*step((1-u-.035)/.11))[:,None,None]
    def at(v,jac):
        g=T0+weight*v;n=norm(g);T=unit(g)
        err=simpson(T,x=u,axis=0)-D/L
        if not jac:return err,T,n
        HH=np.eye(3)-T[:,:,:,None]*T[:,:,None,:]
        H=simpson(HH*(weight/n[:,:,None])[:,:,:,None],x=u,axis=0)
        return err,H,T,n
    for it in range(24):
        e,H,T,n=at(val,True);nv=norm(e)
        if np.max(nv)<3.e-12:break
        dv=np.linalg.solve(H+1e-9*np.eye(3),e[:,:,None])[:,:,0]
        dv*=np.minimum(1,.45/np.maximum(norm(dv),1e-12))[:,None]
        best=val.copy();cost=nv.copy()
        for f in [1,.50,.25,.125,.0625]:
            t=val-f*dv;ec,_,_=at(t,False);v=norm(ec)
            ok=v<cost;best[ok]=t[ok];cost[ok]=v[ok]
        val=best
    e,H,T,n=at(val,True)
    return T,val,float(np.max(norm(e))*L),float(np.min(n)),float(np.min(np.linalg.eigvalsh(H)))
def shortcut(E,F,G,X,o,q,phase):
    n,m=G.shape;du=1/(n-1);dq=2*np.pi/m
    # Numerical path metric on physical parameter segments, including
    # diagonals, using both endpoint derivative norms. No chord is used as
    # an upper certificate; this diagnostic has no interval quadrature proof.
    ii=[];jj=[];ds=[];I=np.arange(n*m).reshape(n,m)
    for a,b in [(1,0),(0,1),(1,1),(1,-1)]:
        S=np.arange(n-a);A=I[S];B=np.roll(I[S+a],-b,axis=1)
        ww=np.sqrt(np.maximum(0,E*(a*du)**2+2*F*(a*du)*(b*dq)+G*(b*dq)**2))
        d=(ww[S]+np.roll(ww[S+a],-b,axis=1))*.5
        ii.extend(A.ravel());jj.extend(B.ravel());ds.extend(d.ravel())
    M=coo_matrix((ds,(ii,jj)),shape=(n*m,n*m)).tocsr()
    short=dijkstra(M,directed=False,indices=I[0])[:,I[-1]]
    a,R,H,dx,tilt,bc,*_=o;fixed=X[-1];peak=np.zeros_like(short)
    for h in 2*np.pi*np.arange(40)/40:
        points=(a*sw(q+h)@RY(tilt).T+[dx,0,H])@rot(h)
        peak=np.maximum(peak,np.linalg.norm(points[:,None]-fixed,axis=-1))
    return float(np.max((peak*peak-short*short)/(peak*peak+short*short))),float(np.min(short))
def rot(h):
    return np.array([[np.cos(h),-np.sin(h),0],[np.sin(h),np.cos(h),0],[0,0,1.]])
def trial(o,L,phase,wind,pitch,roll,n,m,off,doPath=False,co=None,objective=False):
    u=np.linspace(0,1,n);q=2*np.pi*(np.arange(m)+off)/m
    sd=seed(o,u,q,L,phase,wind,pitch,roll,co)
    out=dict(L=L,phase=phase,wind=wind,pitch=pitch,roll=roll,mesh=[n,m],offset=off)
    if sd is None:out['status']='frameWinding';return out
    p,w,U,W,D,T0=sd
    if norm(D).max()>=L:out['status']='shortLength';return out
    T,v,err,mn,mineig=solve(u,D,L,T0)
    X=p[None]+L*cumulative_simpson(T,x=u,axis=0,initial=0)
    # Make actual full flat germs exact even at finite moment quadrature.
    correction=w-X[-1]
    X+=step((u-.06)/.88)[:,None,None]*correction
    V=dphi(X);S=L*T
    z=np.clip((u-.06)/.88,0,1)
    S+=(30*z*z*(1-z)**2/.88)[:,None,None]*correction
    EE=dot(S,S);FF=dot(S,V);GG=dot(V,V);N=np.cross(S,V);area=norm(N)
    N=N/np.maximum(1.e-12,area)[:,:,None]
    SS=np.gradient(S,u,axis=0,edge_order=2);SQ=dphi(S);QQ=dphi(V)
    l=dot(N,SS);mi=dot(N,SQ);nn=dot(N,QQ)
    h=(l*GG-2*FF*mi+EE*nn)/np.maximum(1.e-15,2*area**2)
    K=(l*nn-mi*mi)/np.maximum(1.e-15,area**2)
    Cfield=abs(h)+np.sqrt(np.maximum(0,h*h-K))
    C=float(np.max(Cfield))
    if objective:
        y=FF/(L*np.sqrt(np.maximum(1.e-12,GG)));yy=y-np.mean(y,axis=1)[:,None]
        z=np.log(np.maximum(1.e-12,GG));zz=z-np.mean(z,axis=1)[:,None]
        sm=area/np.maximum(1.e-12,L*np.sqrt(GG));guard=np.maximum(0,.40-sm)
        return np.r_[yy.ravel(),zz.ravel(),.25*np.maximum(0,np.log(np.maximum(1.,Cfield))).ravel(),
                     1.4*guard.ravel(),.04*co,3.*err]
    lim=0.
    for shift in range(m):
        e,f,g=[np.roll(x,shift,axis=1) for x in (EE,FF,GG)]
        trace=(e*GG+g*EE-2*f*FF)/np.maximum(1.e-15,area**2);det=(e*g-f*f)/np.maximum(1.e-15,area**2)
        lmax=.5*(trace+np.sqrt(np.maximum(0,trace**2-4*det)))
        lm=det/np.maximum(lmax,1.e-12)
        lim=max(lim,float(np.max(np.maximum(lmax-1,1-lm))))
    out.update(status='evaluated',trueMomentResidual=err,regularLower=mn,hessianLower=mineig,
               maxBoost=float(norm(v).max()),Edeviation=float(np.max(abs(EE/L**2-1))),
               Gram=lim,C=C,minArea=float(area.min()),meridCurv=float(np.max(norm(SS)/L**2)),
               nzMin=float(np.min(N[:,:,2])),closedMax=float(np.max(norm(X[-1]-w))),integratedTangentFD=float(np.max(norm(np.gradient(X,u,axis=0,edge_order=2)-S))))
    if doPath:
        vmin,md=shortcut(EE,FF,GG,X,o,q,phase)
        out['pathGate']=vmin;out['minDiscretePath']=md
        a,R,H,dx,t,b,bl,d,psi,al,bu,top=o
        r,zz,ang,shaft=profile(a,al,bu,top,17)
        cap=((r[:,None,None]*sw(q)+zz[:,None,None]*np.array([0,0,1]))@RY(t).T+[dx,0,H]).reshape(-1,3)
        side,sn,w0,zr=collar(R,b,1,21,m);Z,Zn,Clo,cen=low(w0,d,psi,21,m,bl)
        pts=np.vstack((X.reshape(-1,3),cap,side,Z,cen))
        diam=max(pdist(pts[ConvexHull(pts).vertices]));out['Dcloud']=diam
        out['CDcloud']=diam*max(C,1/(1.05*b),1/bu,Clo)
        capN=((np.sin(ang)[:,None,None]*sw(q)+np.cos(ang)[:,None,None]*np.array([0,0,1]))@RY(t).T).reshape(-1,3)
        upper=np.vstack((X.reshape(-1,3),cap));un=np.vstack((N.reshape(-1,3),capN))
        fixed=np.vstack((side,Z,cen));fn=np.vstack((sn,Zn,[0.,0.,-1.]))
        tau=.1*diam
        ray=lambda v:np.column_stack((np.hypot(v[:,0],v[:,1]),v[:,2]))
        selfGap=cKDTree(upper-tau*un).query(upper+tau*un)[0].min()-2*tau
        mixed=min(cKDTree(ray(fixed+tau*fn)).query(ray(upper-tau*un))[0].min(),
                  cKDTree(ray(fixed-tau*fn)).query(ray(upper+tau*un))[0].min())-2*tau
        out.update(selfOppositeGap=float(selfGap),fixedMovingGap=float(mixed))
    return out
def main():
    ws=json.load(open('crown_windows_fine.json'))['result']['best']
    rows=[];ret=[]
    for i in [0,1,3]:
        o=ws[i]['o'];a=[]
        for L,ph,k,p,r in itertools.product((7.8,8.8,9.8),(-.45,0,.45),(-1,1),(.85,1.05),(-.5,.5)):
            a.append(trial(o,L,ph,k,p,r,49,32,.16))
        good=[z for z in a if z['status']=='evaluated']
        winners=sorted(good,key=lambda x:np.log1p(x['Gram'])+.7*np.log1p(x['C'])+2*min(x['trueMomentResidual'],5))[:3]
        fine=[trial(o,z['L'],z['phase'],z['wind'],z['pitch'],z['roll'],129,96,.41,True) for z in winners]
        fitrec=None
        ufit=np.linspace(0.,1.,35)
        qfit=2*np.pi*(np.arange(24)+.21)/24
        eligible=[]
        for ztest in winners:
            pars=tuple(ztest[key] for key in ('L','phase','wind','pitch','roll'))
            sd=seed(o,ufit,qfit,*pars)
            if sd is not None and norm(sd[4]).max()<pars[0]:
                eligible.append(ztest)
        if eligible:
            z=eligible[0]
            args=(o,z['L'],z['phase'],z['wind'],z['pitch'],z['roll'])
            fun=lambda c:trial(*args,35,24,.21,False,c,True)
            initial=np.zeros(28)
            fit=least_squares(fun,initial,bounds=(-1.25,1.25),max_nfev=15,ftol=1e-7,xtol=1e-7,gtol=1e-7)
            np.save('coupled_angles_'+str(i)+'.npy',fit.x)
            fitrec=dict(nfev=fit.nfev,status=fit.status,controlCount=28,
                        independent=trial(*args,129,96,.41,True,fit.x))
        rows.append(a);ret.append(dict(i=i,count=len(a),evaluated=len(good),fine=fine,fit=fitrec))
    print('COMMON_ARC '+json.dumps(ret),flush=True)
    json.dump(rows,open('loaded_common_arc_trials.json','w'))
if __name__=='__main__':main()
