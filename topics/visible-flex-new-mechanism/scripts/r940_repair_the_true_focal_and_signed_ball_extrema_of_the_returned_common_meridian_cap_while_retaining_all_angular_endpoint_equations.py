"""Geometry and complete Schur windows on the seventh equal-meridian world; every trial closes its actual endpoints."""
from pathlib import Path
import json,time
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog
import r940_follow_the_inverse_of_the_whole_positive_disk_chart_before_selecting_the_common_unit_meridians_and_their_actual_warp as reg
from r940_follow_the_inverse_of_the_whole_positive_disk_chart_before_selecting_the_common_unit_meridians_and_their_actual_warp import core,prepare,edge,Added
OUT="geometry-priority-world-return-of-the-seventh-closed-unit-meridian-cap"
def previous(X,c):
    s,w,T,beta,ga,p=X;_,e,Y,_=core.close(*X);m=T.shape[1];th=np.arange(m)*2*np.pi/m
    no=core.unit(np.cross(e,core.angular(Y,1)));other=np.cross(no,e);i=0;W=T.copy()
    for j in range(1,7):
        f=np.maximum(1-((s/s[-1]-j/7)*6)**2,0)**4*beta
        for k in range(4):
            for v,co in ((no,np.cos(2*k*th)),(other,np.sin(2*(k+1)*th))):
                W+=c[i]*f[:,None,None]*co[None,:,None]*v;i+=1
    if i!=len(c):raise ValueError("saved parent vector changed dimension")
    return core.close(s,w,W,beta,ga,p)[1]
def jet(s,T,Y,speed):
    d=core.angular(Y,1);n=core.unit(np.cross(T,d));P=np.stack((T,d),axis=2)
    C=np.stack((CubicSpline(s,T,axis=0)(s,1)/speed[:,None,None],core.angular(T,1),core.angular(Y,2)),axis=2)
    GG=P@P.swapaxes(-1,-2);BB=np.einsum("nmji,nmi->nmj",C,n);B=np.stack((BB[...,:2],BB[...,1:]),axis=-2);GG[0]=np.eye(2)
    I=np.linalg.inv(np.linalg.cholesky(GG));v,U=np.linalg.eigh(I@B@I.swapaxes(-1,-2));vectors=I.swapaxes(-1,-2)@U
    return P,C,n,GG,v,vectors
def foot_rows(Y,N,sh,mult=1):
    ns,m=Y.shape[:2];ir=np.unique(np.r_[np.linspace(2,ns-1,37*mult).astype(int),np.where((Y[:,0,1]>Y[0,0,1]-.5)&(np.arange(ns)>0))[0][::max(1,5//mult)]])
    jt=np.arange(0,m,max(1,m//(48*mult)));ids=(ir[:,None]*m+jt).ravel();p=Y.reshape(-1,3)[ids];n=N.reshape(-1,3)[ids]
    u=np.arange(60*mult)*2*np.pi/(60*mult);s,a=np.meshgrid(np.linspace(0,sh.S,32*mult,endpoint=False),u,indexing="ij");F=sh.field(s.ravel(),a.ravel());hn=edge.neck.prices(F.reshape(*s.shape,6,3))[1].reshape(-1,3)
    zz=np.linspace(0,sh.height,10*mult,endpoint=False);g,t,_=sh.curve(sh.curve.R*np.tile(u,len(zz)));g[:,1]+=np.repeat(zz,len(u));up=np.zeros_like(t);up[:,1]=1
    a=np.r_[p,F[:,0],g];nn=np.r_[n,hn,core.unit(np.cross(t,up))];ix=np.r_[ids,np.full(len(F)+len(g),-1,int)];mi=np.array([1.,-1.,1.]);ii=np.where(abs(a[:,1])>1e-10)[0]
    x=np.r_[a,a[ii]*mi];norms=np.r_[nn,nn[ii]*mi];source=np.r_[ix,ix[ii]];mirror=np.ones_like(x);mirror[len(a):]=mi
    ratios=[];inds=[]
    for i in range(0,len(x),32):
        d=x[None,:,:]-x[i:i+32,None,:];sq=np.maximum(np.sum(d*d,axis=2),1e-28);p=np.einsum("ijk,ik->ij",d,norms[i:i+32]);q=np.einsum("ijk,jk->ij",d,norms)
        b=p+q;dn=norms[i:i+32,None,:]-norms[None,:,:];v=np.sqrt(b*b+sq*np.sum(dn*dn,axis=2));score=np.stack((2.02*abs(p)/sq,1.01*(v+b)/sq,1.01*(v-b)/sq),axis=-1)
        score[np.arange(len(d)),np.arange(i,i+len(d))]=0
        take=np.argpartition(-score.ravel(),min(20,score.size-1))[:20];j,k,f=np.unravel_index(take,score.shape);ratios.extend(score[j,k,f]);inds.extend(np.c_[j+i,k,f])
    take=np.argsort(-np.asarray(ratios))[:260];i,j,h=np.array(inds)[take].T
    return x[i],x[j],norms[i],norms[j],source[i],source[j],mirror[i],mirror[j],h,np.array(ratios)[take]
def selected_ball(x,y,n,m,h):
    d=y-x;D=np.maximum(np.sum(d*d,axis=1),1e-28);p=np.sum(d*n,axis=1);q=np.sum(d*m,axis=1);b=p+q;dn=n-m;v=np.sqrt(b*b+D*np.sum(dn*dn,axis=1))
    return np.where(h==0,2.02*abs(p)/D,1.01*(v+np.where(h==1,b,-b))/D)
class Returning:
    def __init__(self,X,old,sh,clk,K,coarse=True):
        s,w,T,b,ga,p=X;self.s=s;self.w=w;self.b=b;self.ga=ga;self.p=p;self.sh=sh;self.clk=clk;self.K=K
        self.T=previous(X,old);n,m=T.shape[:2];self.m=m;u=np.arange(m)*2*np.pi/m;self.u=u
        ang=np.c_[np.cos(u),np.zeros(m),np.sin(u)];az=np.c_[-np.sin(u),np.zeros(m),np.cos(u)];up=ang*0;up[:,1]=1
        sp=s/s[-1];self.time=core.smooth((sp-.07)/.86);q=np.clip((sp-.07)/.86,0,1);self.dtime=30*q*q*(1-q)**2/(.86*s[-1])
        fields=[]
        for j in (.115,.19,.28,.415,.59,.75,.91):
            f=np.maximum(1-((sp-j)/(.12 if j<.3 else .17))**2,0)**4*b
            for k in range(3):
                for dirn,co in ((up,np.cos(2*k*u)),(ang,np.cos(2*k*u)),(az,np.sin(2*(k+1)*u))):
                    fields.append(f[:,None,None]*co[None,:,None]*dirn[None,:,:])
        self.fields=np.stack(fields);self.n=len(fields)+2
    def physical(self,z):
        l=self.s+z[-1]*self.time;weights=self.w*(1+z[-1]*self.dtime)
        W=self.T+np.tensordot(z[:-2],self.fields,axes=1);P=self.p.copy();P[1]+=z[-2]
        a,T,_,stats=core.close(l,weights,W,self.b,self.ga,P)
        speed=1+z[-1]*self.dtime;Y=P+cumulative_simpson(speed[:,None,None]*T,x=self.s,axis=0,initial=0)
        return l,W,P,a,T,Y,stats
    def report(self,z,feet=True,warp=False):
        l,W,P,a,T,Y,stats=self.physical(z);E,C,N,G,k,V=jet(self.s,T,Y,1+z[-1]*self.dtime);k[0]=0;f=1.01*abs(k);B=foot_rows(Y,N,self.sh) if feet else None
        A=np.sum(T*E[:,:,1],axis=2);C2=np.sum(E[:,:,1]**2,axis=2);mC=np.sqrt(.5*(C2.max(1)+C2.min(1)));mC[0]=1
        geom=dict(focal=float(f.max()),focal_where=[float(l[np.unravel_index(f.argmax(),f.shape)[0]]),float(2*np.pi*np.unravel_index(f.argmax(),f.shape)[1]/self.m)],diameter=float(2*core.norm(Y).max()),pointwise_cross=float(abs(A/mC[:,None]).max()),angular_squared_spread=float(abs(C2[1:]/mC[1:,None]**2-1).max()),root=stats)
        if B is not None:geom["active_ball"]=float(max(B[-1]))
        if warp:geom["targets"]=core.free_radius(l,A,C2,self.clk,self.K)
        return geom,(l,W,P,a,T,Y,E,C,N,G,k,V,B)
    def rows(self,z):
        record,(l,W,P,a,T,Y,E,C,N,G,k,U,B)=self.report(z)
        n,m=T.shape[:2];K=1.01*k;active=np.argsort(-abs(K).ravel())[:2100];I,J,sg=np.unravel_index(active,K.shape);fk=K[I,J,sg];vv=U[I,J,:,sg];ea=E[I,J];ca=C[I,J];nn=N[I,J];gg=np.linalg.inv(G[I,J]);av=E[:,:,1];aa=np.sum(T*av,axis=2);cc=np.sum(av*av,axis=2)
        rC=np.sqrt(.5*(cc.max(1)+cc.min(1)));rC[0]=1.;iL=np.arange(n);imax=cc.argmax(1);imin=cc.argmin(1)
        dx=aa/rC[:,None];dy=cc/rC[:,None]**2-1;dy[0]=0;ab=np.stack((dx,dy),axis=2);at=np.argsort(-abs(ab).ravel())[:1100];I2,J2,K2=np.unravel_index(at,ab.shape);data=ab[I2,J2,K2]
        x,y,nx,ny,xi,yi,fx,fy,h,bv=B;both=np.unique(np.r_[xi[xi>=0],yi[yi>=0]]);bi,bj=np.unravel_index(both,(n,m));ix=np.searchsorted(both,np.maximum(0,xi));iy=np.searchsorted(both,np.maximum(0,yi));ix=np.minimum(ix,len(both)-1);iy=np.minimum(iy,len(both)-1)
        W0=W+self.b[:,None,None]*a;proj=(np.eye(3)-T[...,None]*T[...,None,:])/core.norm(W0)[:,:,None,None]
        mult=1+z[-1]*self.dtime;wt=self.w*mult;Jac=np.einsum("i,i,ijkl->jkl",wt,self.b,proj)
        dcols=[];dkcols=[];bcols=[];aY=[];yf=Y.reshape(-1,3);iyx=np.argsort(-core.norm(yf))[:70]
        for idx in range(self.n):
            pole=np.array([0.,float(idx==self.n-2),0.]);lvar=float(idx==self.n-1);dv=self.fields[idx] if idx<self.n-2 else np.zeros_like(T)
            Gv=np.einsum("ijkl,ijl->ijk",proj,dv);da=-np.linalg.solve(Jac,(pole+np.einsum("i,ijk->jk",wt,Gv)+lvar*np.einsum("i,ijk->jk",self.w*self.dtime,T))[...,None])[:,:,0]
            dT=Gv+self.b[:,None,None]*np.einsum("ijkl,jl->ijk",proj,da)
            dY=pole+cumulative_simpson(mult[:,None,None]*dT+lvar*self.dtime[:,None,None]*T,x=self.s,axis=0,initial=0)
            dD=core.angular(dY,1);dp=np.stack((dT,dD),axis=2)
            dCi=np.stack((CubicSpline(self.s,dT,axis=0)(self.s,1)/mult[:,None,None]-lvar*self.dtime[:,None,None]*C[:,:,0]/mult[:,None,None],core.angular(dT,1),core.angular(dY,2)),axis=2)[I,J]
            dNa=-np.einsum("nki,nkl,nlj,nj->ni",ea,gg,dp[I,J],nn)
            dform=np.einsum("nki,ni->nk",dCi,nn)+np.einsum("nki,ni->nk",ca,dNa);dg=dp[I,J]@ea.swapaxes(1,2)+ea@dp[I,J].swapaxes(1,2)
            dB=np.stack((dform[:,:2],dform[:,1:]),axis=1);dkcols.append(1.01*np.einsum("ni,nij,nj->n",vv,dB-k[I,J,sg,None,None]*dg,vv))
            dN=-np.einsum("nki,nkl,nlj,nj->ni",E[bi,bj],np.linalg.inv(G[bi,bj]),dp[bi,bj],N[bi,bj])
            xx=dY[bi,bj][ix]*fx*(xi>=0)[:,None];yy=dY[bi,bj][iy]*fy*(yi>=0)[:,None];dn=dN[ix]*fx*(xi>=0)[:,None];dm=dN[iy]*fy*(yi>=0)[:,None]
            delta=3e-5;bcols.append((selected_ball(x+delta*xx,y+delta*yy,nx+delta*dn,ny+delta*dm,h)-selected_ball(x-delta*xx,y-delta*yy,nx-delta*dn,ny-delta*dm,h))/(2*delta))
            dc=2*np.sum(dD*av,axis=2);dR=.25*(dc[iL,imax]+dc[iL,imin])/rC
            cx=(np.sum(dT*av+T*dD,axis=2)-dx*dR[:,None])/rC[:,None];cy=dc/rC[:,None]**2-2*(dy+1)*dR[:,None]/rC[:,None]
            dcols.append(np.where(K2==0,cx[I2,J2],cy[I2,J2]));aY.append(2*np.sum(core.unit(yf[iyx])*dY.reshape(-1,3)[iyx],axis=1))
        self.check_sites=(I,J,sg);return record,dict(focal=(fk,np.array(dkcols).T),balls=(bv,np.array(bcols).T),shape=(data,np.array(dcols).T),diam=(2*core.norm(yf[iyx]),np.array(aY).T))
def run():
    st=time.perf_counter();w,x,H,q0,q1,q,h,rs,pa,clk,K,sh,jet=prepare();K=float(K);curve=edge.actual_rim();[f]=Path("installed-wider").rglob("*.npz")
    with np.load(f) as zz:
        sh=Added(sh,zz["negative_radial_difference"],float(zz["negative_half_width"]),-1,sh.S);w.C=Added(w.C,zz["positive_radial_difference"],float(zz["positive_half_width"]),1,0);inner=float(zz["material_compression"])
    [f]=Path("seventh-meridian").rglob("*.npz")
    with np.load(f) as zz:old=zz["actual_world_weights"];setting=zz["setting"]
    raw=core.collar(curve,clk,K)
    def problem(m,nr,n):
        tr=reg.trace(w,x,rs,q0,q1,q,clk,inner,m,nr);X=reg.base(tr,raw,clk,setting,n);return Returning(X,old,sh,clk,K)
    model=problem(112,194,96);z=np.zeros(model.n);init,bc=model.report(z,True,True);hist=[]
    for it in range(15):
        state,parts=model.rows(z);f,J=parts["focal"];b,G=parts["balls"];q,D=parts["shape"];diam,Y=parts["diam"]
        present=max(abs(f).max(),b.max());old_s=max(state["pointwise_cross"],state["angular_squared_spread"]);lim=max(.245,old_s+.012) if present>1.001 else max(.18,old_s)
        Gm=[np.c_[J,-np.ones(len(f))],np.c_[-J,-np.ones(len(f))],np.c_[G,-np.ones(len(b))],np.c_[D,np.zeros(len(q))],np.c_[-D,np.zeros(len(q))],np.c_[Y,np.zeros(len(diam))]];bounds=np.r_[-f,f,-b,lim-q,lim+q,10.0999-diam]
        m=linprog(np.r_[np.zeros(model.n),1],A_ub=np.vstack(Gm),b_ub=bounds,bounds=[(-.02,.02)]*(model.n-2)+[(-.025,.025),(-.032,.032),(0,None)],method="highs")
        if not m.success:hist.append(dict(message=m.message));break
        dz=m.x[:-1];ok=False;trials=[]
        if it==0:
            rng=np.random.default_rng(20261209);v=rng.normal(size=model.n);v/=np.linalg.norm(v);eps=2e-5;Ii,Jj,Ss=model.check_sites
            plus=model.report(z+eps*v,False)[1][10][Ii,Jj,Ss];minus=model.report(z-eps*v,False)[1][10][Ii,Jj,Ss]
            fd=1.01*(plus-minus)/(2*eps);pred=J@v
            print("ACTUAL IMPLICIT FOCAL DIRECTIONAL CHECK",float(np.linalg.norm(fd-pred)/np.linalg.norm(fd)),float(max(abs(fd-pred))),flush=True)
        for j in range(9):
            zz=z+2.**-j*dz;new,_=model.report(zz,True);p=max(new["focal"],new["active_ball"]);trials.append([j,p,new["diameter"],new["pointwise_cross"],new["angular_squared_spread"]])
            if p>=present-8e-6 or new["diameter"]>10.09995 or max(trials[-1][-2:])>lim+.001:continue
            z=zz;ok=True;break
        hist.append(dict(accepted=ok,pred=m.fun,trials=trials));np.savez_compressed(OUT+".npz",actual_weights=z,original_seven=old,setting=setting)
        print("TRUE EQUAL-MERIDIAN GEOMETRY STEP",hist[-1],flush=True)
        if not ok:break
    out={}
    for key,model in (("work",model),("independent",problem(224,371,206))):
        row,(l,W,P,a,T,Y,E,C,N,*_)=model.report(z,True,True);row["whole_reflected_ball"]=core.ball_price(l,Y,N,sh,clk);out[key]=row
        if key=="independent":np.savez_compressed(OUT+".npz",ell=l,world=Y,unit_meridian=T,actual_weights=z,original_seven=old,setting=setting)
    info=dict(initial=init,history=hist,final=out,seconds=time.perf_counter()-st);Path(OUT+".json").write_text(json.dumps(info,separators=(",",":"),allow_nan=False));print("ACTUAL CURVATURE AND BALLS AFTER IMPLICIT UNIT MERIDIAN REPAIR",json.dumps(info,separators=(",",":")),flush=True)
if __name__=="__main__":run()
