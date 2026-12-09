"""Trace actual registered radial material curves before imposing one common arclength on all of them."""
from pathlib import Path
import json,time
from functools import lru_cache
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.optimize import linprog
import r940_close_all_real_gamma20_disk_meridians_at_one_flat_pole_and_the_true_open_gauss_codazzi_rim_by_a_vector_convex_endpoint_equation as core
from r940_put_the_wider_certified_negative_curvature_surface_into_the_complete_returned_world_and_reprice_all_real_material_tangents import bridge,edge,Added,prepare
OUT="whole-chart-inverse-and-the-actual-registered-common-unit-meridian-fields"
def trace(w,x,reg,q0,q1,q,clk,inner,m,nr):
    sh=edge.fit.prior.parent.Shears()
    def evaluate(P):
        r=core.norm(P);u=np.arctan2(P[:,1],P[:,0]);r=np.maximum(r,1e-10);U=np.c_[np.cos(u),np.sin(u)];rot=np.stack((U,np.c_[-U[:,1],U[:,0]]),axis=1)
        Q,D=bridge.evaluate(r,u,w,reg,q0,q1,q,sh,inner=inner)
        return Q,D,rot,r,u
    radial=np.unique(np.r_[0.,np.linspace(.0001,.998,nr),np.linspace(1-.09/w.S,1,21),1.])
    th=np.arange(m)*2*np.pi/m;v,phi=np.meshgrid(radial,th,indexing="ij");v=v.ravel();phi=phi.ravel()
    sw,dw=edge.cutoff(w.S*(1-v));theta=phi.copy()
    for k in range(5):
        f,df=clk.read(theta);theta-=(theta+sw*f-phi)/(1+sw*df)
    f,df=clk.read(theta);dth=w.S*dw*f/(1+sw*df);U=np.c_[np.cos(theta),np.sin(theta)];tar=v[:,None]*U;dv=U+dth[:,None]*v[:,None]*np.c_[-U[:,1],U[:,0]]
    rz,az=np.meshgrid(np.linspace(.00001,1.,85),np.arange(144)*2*np.pi/144,indexing="ij");bank=rz.ravel()[:,None]*np.c_[np.cos(az.ravel()),np.sin(az.ravel())];Y=evaluate(bank)[0];P=bank[cKDTree(Y).query(tar)[1]].copy();P[v<1e-8]=1e-10*U[v<1e-8]
    for step in range(18):
        qq,D,R,r,u=evaluate(P);res=qq-tar;mask=(v>1e-8)&(core.norm(res)>5e-12)
        if not np.any(mask):break
        basic=np.linalg.solve(D[mask].swapaxes(1,2),res[mask,:,None])[:,:,0];delta=np.einsum("ij,ijk->ik",basic,R[mask])
        ids=np.flatnonzero(mask);P[ids]-=delta*np.minimum(1,.04/(core.norm(delta)+1e-20))[:,None]
        rr=core.norm(P[ids]);P[ids]/=np.maximum(1,rr)[:,None]
    qq,D,R,r,u=evaluate(P);err=core.norm(qq-tar);du=np.linalg.solve(D.swapaxes(1,2),dv[:,:,None])[:,:,0]
    fields=[]
    for ids in np.array_split(np.arange(len(r)),max(1,len(r)//220)):
        A=edge.reference(w,x,w.S*(1-r[ids]),u[ids]);fields.append(np.stack((A[:,0],(-w.S*du[ids,0,None])*A[:,1]+du[ids,1,None]/r[ids,None]*A[:,2]),axis=1))
    z=np.concatenate(fields).reshape(len(radial),m,2,3);W=z[:,:,0];V=z[:,:,1];W[0]=W[0].mean(axis=0)
    # Source polar derivatives at the exact pole are recovered from the common Cartesian map.
    V[0]=2*V[1]-V[2] if radial[2]<2.2*radial[1] else V[1]
    arc=cumulative_simpson(core.norm(V),x=radial,axis=0,initial=0)
    if np.any(np.diff(arc,axis=0)<=0):raise ArithmeticError("unordered true meridian arclength")
    record=dict(maximum_inverse_defect=float(err[v>1e-8].max()),minimum_inverse_chart_det=float(np.linalg.det(D).min()),actual_meridian_lengths=[float(arc[-1].min()),float(arc[-1].mean()),float(arc[-1].max())])
    if record["maximum_inverse_defect"]>1e-5:raise ArithmeticError(record)
    return arc,core.unit(V),W,record
def base(trace_info,raw,clk,setting,n):
    arc,V,W,record=trace_info;ga,ss,T=raw;m=len(V[0]);ga=core.resample(ga,m,axis=0);gc=CubicSpline(ss,core.resample(T,m,axis=1),axis=0)
    length,poleheight,blend=setting;L=length*np.mean(arc[-1]);s,w=core.panels(L,n)
    T=np.stack([CubicSpline(arc[:,j],V[:,j])((s/L)*arc[-1,j]) for j in range(m)],axis=1)
    p=W[0].mean(axis=0);p[0]=p[2]=0;p[1]+=poleheight
    u=np.arange(m)*2*np.pi/m;circle=np.c_[np.cos(u),np.sin(u)];aa,_,bb=np.linalg.svd(circle.T@T[0][:,[0,2]],full_matrices=False);flat=np.zeros((m,3));flat[:,[0,2]]=circle@(aa@bb)
    vp=core.smooth((s-.04)/blend);T=core.unit((1-vp[:,None,None])*flat[None]+vp[:,None,None]*core.unit(T))
    inside=L-s;gh=core.smooth((inside-1/64)/(1/32-1/64));take=inside<1/32+1e-10
    T[take]=core.unit(gh[take,None,None]*T[take]+(1-gh[take,None,None])*gc(inside[take]))
    beta=core.smooth((s-.04)/blend)*core.smooth((inside-1/32)/blend)
    return s,w,T,beta,ga,p
def refine(X,clk,K,angles=6):
    s,w,T,beta,ga,P=X;m=T.shape[1];A,e,Y,rr=core.close(*X);ct=np.arange(m)*2*np.pi/m
    ref=e.copy();norm=core.unit(np.cross(e,core.angular(Y,1)));unit2=np.cross(norm,e)
    # Compact real fields change physical meridians in two orthogonal tangent-sphere directions.
    # Odd angular sine factors for the angular parity, even cosine factors for the normal.
    fields=[];L=s[-1]
    for j in range(1,7):
        a=(s/L-j/7)*6;f=np.maximum(1-a*a,0)**4*beta
        for k in range(angles):
            for src,co in ((norm,np.cos(2*k*ct)),(unit2,np.sin(2*(k+1)*ct))):
                fields.append(f[:,None,None]*co[None,:,None]*src)
    fields=np.array(fields);c=np.zeros(len(fields));I=np.eye(3)
    def geom(z,grad=False):
        W=T+np.tensordot(z,fields,axes=(0,0));aa,F,Y,root=core.close(s,w,W,beta,ga,P);A,C2,N,geo=core.score(s,F,Y)
        # Include every radial level and both symmetry axes in this merit.
        valid=s>max(.04,.002*L);ii=np.flatnonzero(valid);C=np.sqrt(.5*(C2.max(1)+C2.min(1)));C[0]=1.
        cross=A/C[:,None];g=C2/C[:,None]**2-1
        two=np.stack((cross,g),axis=-1)[ii];den=np.sqrt(np.mean(two**2)+.015**2)
        val=float(np.sqrt(np.mean(two**2)));rms=float(np.sqrt(np.mean(two**2)))
        if not grad:return (val,geo,aa,F,Y,root,A,C2)
        V=W+beta[:,None,None]*aa[None];jproj=(I-F[...,None]*F[...,None,:])/core.norm(V)[:,:,None,None]
        J=np.einsum("i,i,ijkl->jkl",w,beta,jproj)
        drows=[]
        for dv in fields:
            ff=np.einsum("ijkl,ijl->ijk",jproj,dv)
            da=-np.linalg.solve(J,np.einsum("i,ijk->jk",w,ff)[...,None])[:,:,0]
            ff+=beta[:,None,None]*np.einsum("ijkl,jl->ijk",jproj,da);xx=cumulative_simpson(ff,x=s,axis=0,initial=0);d=core.angular(xx,1);dd=core.angular(Y,1)
            dc2=2*np.sum(d*dd,axis=2);mx=np.argmax(C2,axis=1);mn=np.argmin(C2,axis=1);dC=.25*(dc2[np.arange(len(C)),mx]+dc2[np.arange(len(C)),mn])/C
            dc=(np.sum(ff*dd+F*d,axis=2)-cross*dC[:,None])/C[:,None];dg=dc2/C[:,None]**2-2*(g+1)*dC[:,None]/C[:,None]
            drows.append(np.stack((dc,dg),axis=-1)[ii])
        D=np.stack(drows,axis=-1).reshape(-1,len(fields));return two.reshape(-1),D,geo,root
    hist=[];start=geom(c)
    for it in range(7):
        res,J,geo,_=geom(c,True);sel=np.argsort(-abs(res))[:1800];cur=geom(c);old=float(abs(res).max());rhs=np.r_[-res[sel],res[sel]]
        J=J[sel];mat=np.r_[J,-J];sol=linprog(np.r_[np.zeros(len(c)),1],A_ub=np.c_[mat,-np.ones(len(mat))],b_ub=rhs,bounds=[(-.022,.022)]*len(c)+[(0,None)],method="highs")
        if not sol.success:break
        accepted=False;attempts=[]
        for j in range(8):
            v=c+sol.x[:-1]/2**j;val,gg,aa,e,Y,rc,A,C2=geom(v);C=np.sqrt(.5*(C2.max(1)+C2.min(1)));C[0]=1.;ii=s>max(.04,.002*L)
            vpeak=float(max(abs(A[ii]/C[ii,None]).max(),abs(C2[ii]/C[ii,None]**2-1).max()))
            attempts.append([j,val,vpeak,gg["focal"],gg["diameter_centered"]])
            if vpeak<old-2e-6 and val<=cur[0]+.002 and gg["focal"]<max(1.0002,geo["focal"]*1.002) and gg["diameter_centered"]<max(10.0999,geo["diameter_centered"]+.00001):
                c=v;accepted=True;break
        hist.append(dict(accepted=accepted,trials=attempts))
        if not accepted:break
    val,gg,aa,e,Y,rc,A,C2=geom(c);return c,fields,aa,e,Y,dict(history=hist,geometry=gg,root=rc,targets=core.free_radius(s,A,C2,clk,K))
def main():
    start=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K);C=edge.actual_rim();[f]=Path("installed-wider").rglob("*.npz")
    with np.load(f) as z:
        sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S);w.C=Added(w.C,z["positive_radial_difference"],float(z["positive_half_width"]),1,0);inner=float(z["material_compression"])
    raw=core.collar(C,clk,K);rows=[];fine=None
    for size in (0,1):
        m,nr,n=(96,167,88) if not size else (192,329,180)
        tr=trace(w,x,reg,q0,q1,q,clk,inner,m,nr);print("FULL MATERIAL INVERSE",tr[-1],flush=True)
        settings=[(ll,hh,b) for ll in (.987,1.,1.013) for hh in (-.04,0.,.04) for b in (.7,1.45)] if not size else [best["setting"]]
        for setting in settings:
            X=base(tr,raw,clk,setting,n);s,wgt,T,b,ga,p=X;a,e,Y,cs=core.close(*X);A,C2,N,geo=core.score(s,e,Y)
            targets=core.free_radius(s,A,C2,clk,K);pe=targets[-1].get("full_log_max",20.)
            rank=4*np.log(max(1,geo["focal"]))+15*np.log(max(1,geo["diameter_centered"]/10.1))+pe
            row=dict(setting=setting,size=size,rank=rank,root=cs,geometry=geo,targets=targets)
            rows.append(row)
        if not size:best=min(rows,key=lambda r:r["rank"])
        else:
            X=base(tr,raw,clk,best["setting"],n);s=X[0];c,F,a,e,Y,fine=refine(X,clk,K,angles=4);N=core.unit(np.cross(e,core.angular(Y,1)));fine["sampled_whole_balls"]=core.ball_price(s,Y,N,sh,clk)
            np.savez_compressed(OUT+".npz",ell=s,world=Y,meridian=e,root=a,actual_world_weights=c,field_count=len(F),setting=best["setting"])
        Path(OUT+".json").write_text(json.dumps(dict(row=rows,selected=best,independent=fine,trace=tr[-1],seconds=time.perf_counter()-start),allow_nan=False))
    print("FULL POSITIVE REGISTRATION BEFORE TRUE ENDPOINT CLOSURE",json.dumps(dict(rows=rows,selected=best,independent=fine,trace=tr[-1],seconds=time.perf_counter()-start),separators=(",",":")),flush=True)
if __name__=="__main__":main()
