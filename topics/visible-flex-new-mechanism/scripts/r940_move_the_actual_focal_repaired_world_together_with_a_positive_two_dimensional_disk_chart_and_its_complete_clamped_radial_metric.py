"""Couple actual world jets, a positive full two-dimensional material chart and one curvature-limited radial target."""
from r940_compose_two_exactly_monotone_annular_material_coordinates_without_the_old_cubic_outer_rim_attenuation import Annular
from pathlib import Path
import json,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from r940_follow_the_true_angular_orthogonal_flow_on_the_fourth_world_cap_and_price_a_jointly_released_radial_length_and_circumference import TrueTable
from r940_place_true_second_order_normal_releases_and_first_order_tangent_strains_at_the_measured_focal_and_spectral_feet_of_the_fourth_cap import Local,full_focal
from r940_release_the_entire_clamped_sublength_warp_during_the_physical_world_projection_of_the_global_regular_pole_solution import prepare,parent,edge,Added,Warp
OUT="actual-clamped-cap-with-moving-physical-feet-and-a-positive-full-material-disk"
def rotation(e):
    return np.stack((e,np.stack((-e[:,1],e[:,0]),axis=1)),axis=2)
def apply(M,V):
    return np.einsum("nij,nj...->ni...",M,V)
def disk_modes(x,peak):
    sites=[];radii=[]
    for i in np.argsort(-peak):
        norm=np.linalg.norm(x[i]);radius=min(.148,.985-norm,norm-.010)
        if radius<.034 or any(np.linalg.norm(x[i]-q)<=radius+b for q,b in zip(sites,radii)):continue
        sites.append(x[i]);radii.append(radius)
        if len(sites)==16:break
    if not sites:raise ArithmeticError("no free interior material site")
    return np.asarray(sites),np.asarray(radii)
def chart_fields(x,sites,radii):
    D=[];P=[]
    for q,R in zip(sites,radii):
        z=x-q;f=np.maximum(0.,1-np.einsum("ni,ni->n",z,z)/R**2);chi=f**4;grad=-8*f[:,None]**3*z/R**2
        for shift,B in (([1,0],[[0,0],[0,0]]),([0,1],[[0,0],[0,0]]),([0,0],[[1,0],[0,0]]),([0,0],[[0,1],[1,0]]),([0,0],[[0,0],[0,1]])):
            w=R*np.asarray(shift)+z@B;P.append(chi[:,None]*w);D.append(grad[:,:,None]*w[:,None,:]+chi[:,None,None]*np.array(B))
    return np.stack(P,axis=-1),np.stack(D,axis=-1)
def chart_lip(z):
    # The supports are disjoint. On each one |grad chi| <= 2/R and |z_material-center| <= R.
    b=z.reshape(-1,5);return float(np.max(2*np.linalg.norm(b[:,:2],axis=1)+3*np.sqrt(b[:,2]**2+2*b[:,3]**2+b[:,4]**2)))
class World:
    def __init__(self,model,F,warp,r,u):
        self.model=model;self.F=F;self.warp=warp
        xy=[];pp=[];dd=[]
        for ids in np.array_split(np.arange(len(r)),max(1,(len(r)+199)//200)):
            z=r[ids];theta=u[ids];v,t,dr,dt,_=parent.chart(*model.args,z,theta,model.inner)
            A,C=model.factors(v);e=np.c_[np.cos(t),np.sin(t)]
            inv=rotation(e)@np.linalg.inv(np.stack((dr/A[:,None],dt*v[:,None]/C[:,None]),axis=2))
            raw=parent.raw(F.w,F.x,z,theta);D=F.new(F.S*(1-z),theta)
            pp.append(inv@np.stack((-F.S*raw[:,1],raw[:,2]/z[:,None]),axis=1));dd.append(apply(inv,np.stack((-F.S*D[:,1],D[:,2]/z[:,None,None]),axis=1)))
            xy.append(v[:,None]*e)
        self.x=np.concatenate(xy);self.P=np.concatenate(pp);self.D=np.concatenate(dd);self.dp=self.dj=None
    def geometry(self,y,c,z,ids,der):
        x=self.x[ids];P=self.P[ids]+self.D[ids]@y;dp,dj=(self.dp[ids],self.dj[ids]) if self.dp is not None else (None,None)
        J=np.broadcast_to(np.eye(2),(len(x),2,2))
        if dp is not None:x=x+dp@z;J=J+dj@z
        r=np.linalg.norm(x,axis=1);e=x/r[:,None];R=rotation(e);n=R[:,:,1];warp=self.warp
        M,f=warp.matrix(r);C=f+M@c;A=self.model.factors(r)[0];h=J@(R*np.stack((A,C/r),axis=1)[:,None,:]);inv=np.linalg.inv(h);T=inv@P;ev,V=np.linalg.eigh(T@T.swapaxes(1,2));logs=np.log(ev)
        if not der:return logs
        u=inv.swapaxes(1,2)@V;ut=u.swapaxes(1,2);TV=V.swapaxes(1,2)@T
        dw=2*np.einsum("nij,nijk->nik",TV,np.einsum("nij,njkl->nikl",ut,self.D[ids]))/ev[:,:,None]
        dc=-2*V[:,1,:]**2/C[:,None]
        if dp is None:raise ArithmeticError("missing material fields")
        rv=np.einsum("ni,nik->nk",e,dp);ang=np.einsum("ni,nik->nk",n,dp)/r[:,None];ell=warp.ell(r)
        c1=np.where(ell<=warp.a,1.,warp.C0*(warp.kg+warp.K*(warp.L-ell)));inter=(ell>warp.a)&(ell<warp.b)
        c1[inter]=warp.spline(ell[inter],1)@c;c1*=warp.ell(r,1)
        # A is supplied independently by the material metric. Its radial derivative alone is differenced.
        ep=2.0e-7;up=np.minimum(1.,r+ep);dn=np.maximum(0.,r-ep)
        ad=(self.model.factors(up)[0]-self.model.factors(dn)[0])/(up-dn);b=C/r;bd=(c1-b)/r
        basis=np.stack((e[:,:,None]*ad[:,None,None]*rv[:,None,:]+n[:,:,None]*A[:,None,None]*ang[:,None,:],n[:,:,None]*bd[:,None,None]*rv[:,None,:]-e[:,:,None]*b[:,None,None]*ang[:,None,:]),axis=2)
        dH=np.einsum("nij,njkl->nikl",J,basis)+np.einsum("nijl,njk->nikl",dj,R*np.stack((A,b),axis=1)[:,None,:])
        dz=-2*np.einsum("nji,njkl,nki->nil",u,dH,V)
        return logs,dw,dz,dc,M
    def all(self,y,c,z):
        return np.concatenate([self.geometry(y,c,z,i,False) for i in np.array_split(np.arange(len(self.x)),max(1,(len(self.x)+1999)//2000))])
    def attach(self,sites,radii):
        self.dp,self.dj=chart_fields(self.x,sites,radii)

def port_material(bank,L,coef,scale,store_result):
    original=(bank.x,bank.P,bank.D);xyz=[];p=[];d=[];zr=scale*coef[:L.nr];zt=scale*coef[L.nr:]
    for ix in np.array_split(np.arange(len(bank.x)),max(1,(len(bank.x)+499)//500)):
        xy=bank.x[ix];r=np.linalg.norm(xy,axis=1);e=xy/r[:,None];n=rotation(e)[:,:,1];t=np.arctan2(xy[:,1],xy[:,0])
        a,b,g=L.basis(r,t,0);R=r+a@zr;DR=(1+b@zr)[:,None]*e+((g@zr)/r)[:,None]*n
        a,b,g=L.basis(R,t,1);ang=t+a@zt;dt=(b@zt)[:,None]*DR+((1+g@zt)/r)[:,None]*n
        en=np.c_[np.cos(ang),np.sin(ang)];nn=rotation(en)[:,:,1];J=DR[:,:,None]*en[:,None,:]+(R[:,None]*dt)[:,:,None]*nn[:,None,:]
        if np.linalg.det(J).min()<=0:raise ArithmeticError("lost actual annular support chart")
        inv=np.linalg.inv(J);xyz.append(R[:,None]*en);p.append(inv@bank.P[ix]);d.append(apply(inv,bank.D[ix]))
    bank.x,bank.P,bank.D=np.concatenate(xyz),np.concatenate(p),np.concatenate(d)
    return original

def search_focal(F,r,u,y):
    F.weight=y
    kv=abs(parent.sr(F.field(F.S*(1-r),u))).max(axis=1);xy=r[:,None]*np.c_[np.cos(u),np.sin(u)]
    chosen=[]
    for i in np.argsort(-kv):
        if all(np.linalg.norm(xy[i]-xy[j])>.04 for j in chosen):chosen.append(i)
        if len(chosen)>=20:break
    loc=np.c_[r[chosen],u[chosen]];peak=kv[chosen];step=np.repeat([[.004,.022]],len(chosen),axis=0)
    dirs=np.array([[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,1],[1,-1],[-1,-1]])
    for _ in range(30):
        z=loc[:,None,:]+step[:,None,:]*dirs;z[:,:,0]=np.clip(z[:,:,0],.00030,.999999);z[:,:,1]%=2*np.pi
        zr,zt=z.reshape(-1,2).T
        a=abs(parent.sr(F.field(F.S*(1-zr),zt))).max(axis=1).reshape(len(peak),8)
        j=a.argmax(1);v=a[np.arange(len(peak)),j];advance=v>peak+2e-13
        loc[advance]=z[np.arange(len(peak)),j][advance];peak=np.maximum(v,peak);step[~advance]*=.5
        if step.max()<2e-6:break
    j=int(peak.argmax());return [float(peak[j]),float(loc[j,0]),float(loc[j,1])]

def scaled_random(rng,n):
    a=rng.normal(size=n);return a/max(np.linalg.norm(a),1.)
def test_jvp(B,y,c,z):
    rng=np.random.default_rng(2341);dy=scaled_random(rng,len(y));dc=scaled_random(rng,len(c));dz=scaled_random(rng,len(z))
    active=np.flatnonzero(np.max(abs(B.dp),axis=(1,2))>0);i=rng.choice(active,min(120,len(active)),replace=False);i=np.r_[i,np.linspace(0,len(B.x)-1,56,dtype=int)]
    L,jw,jz,jc,M=B.geometry(y,c,z,i,True);out=[]
    for Y,C,Z in ((dy,np.zeros_like(dc),np.zeros_like(dz)),(np.zeros_like(dy),dc,np.zeros_like(dz)),(np.zeros_like(dy),np.zeros_like(dc),dz),(dy,dc,dz)):
        ep=2e-6;direct=(B.geometry(y+ep*Y,c+ep*C,z+ep*Z,i,False)-B.geometry(y-ep*Y,c-ep*C,z-ep*Z,i,False))/(2*ep);pred=jw@Y+jz@Z+jc*(M@C)[:,None];out.append(float(abs(pred-direct).max()))
    if max(out)>8.e-5:raise ArithmeticError(("separate physical, radial, two-dimensional material, and joint spectrum differential",out))
    return out
def save(y,c,z,sites,radii,scale):
    np.savez_compressed(OUT+".npz",world_weights=y,circumference=c,material_coefficients=z,material_sites=sites,material_radii=radii,annular_scale=scale)

def main():
    st=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    f,=Path("installed-wider").rglob("*.npz")
    with np.load(f) as a:
        w.C=Added(w.C,a["positive_radial_difference"],float(a["positive_half_width"]),1,0);sh=Added(sh,a["negative_radial_difference"],float(a["negative_half_width"]),-1,sh.S);inner=float(a["material_compression"])
    f,=Path("fourth").rglob("*.npz")
    with np.load(f) as a:base=parent.Physical(w,x,parent.Open(w.S),a["clamped_modes"]);base.weight=a["physical_weights"]
    f,=Path("local-world").rglob("*.npz")
    with np.load(f) as a:
        modes=list(zip(a["centers"],a["support"],a["linear"],a["quadratic"],a["directions"]));y=a["physical_weights"];c=a["radial_warp_controls"]
    F=Local(base,modes);F.weight=y.copy();warp=Warp(w,H,h,clk,K);model=TrueTable(w,F,H,h,clk,K,reg,q0,q1,q,inner)
    r0,u0=parent.grid(83,143);r1,u1=parent.grid(121,193);rh,uh=parent.grid(183,287)
    banks=[World(model,F,warp,r,u) for r,u in ((r0,u0),(r1,u1),(rh,uh))]
    f,=Path("returned-chart").rglob("*.npz");L=Annular(w.S)
    with np.load(f) as a:
        coeff=a["correction"]
        if not np.array_equal(a["radial_centers_widths"],L.ch):raise ArithmeticError("different base support discs")
    options=[]
    for scale in (0.,.5,1.):
        val=[]
        for b in banks:
            previous=port_material(b,L,coeff,scale,False) if scale else None
            val.append(float(abs(b.all(y,c,None)).max()))
            if previous is not None:b.x,b.P,b.D=previous
        options.append([scale,val])
    scale,selected=min(options,key=lambda pair:max(pair[1]))
    if scale:
        for b in banks:port_material(b,L,coeff,scale,True)
    print("RESTORED ANNULAR CHART ON THIS NEW ACTUAL WORLD",options,scale,flush=True)
    start=[b.all(y,c,None) for b in banks];sites,radii=disk_modes(banks[-1].x,np.max(abs(start[-1]),axis=1));z=np.zeros(5*len(sites));ny=len(y);nz=len(z);nc=len(c)
    for b in banks:b.attach(sites,radii)
    save(y,c,z,sites,radii,scale);fd=test_jvp(banks[0],y,c,z);print("FULL WORLD AND TWO MATERIAL DIRECTIONS VERIFIED",len(sites),fd,flush=True)
    rr,uu=parent.grid(107,173);s=F.S*(1-rr)
    def sixbank(s,u):
        dv=[];v=[]
        for ids in np.array_split(np.arange(len(s)),max(1,(len(s)+175)//176)):
            dv.append(F.new(s[ids],u[ids]));v.append(parent.raw(w,x,1-s[ids]/F.S,u[ids]))
        return np.concatenate(v),np.concatenate(dv)
    raw,DV=sixbank(s,uu);f0=search_focal(F,rh,uh,y);extra=[tuple(f0[1:])];current_f=float(f0[0]);history=[];held0=[float(abs(v).max()) for v in start];y0=y.copy()
    for it in range(5):
        full=[b.all(y,c,z) for b in banks];p0=[float(abs(v).max()) for v in full];rows=[];rhs=[]
        for b,L in zip(banks,full):
            ids=np.argsort(-abs(L).max(1))[:850];l,dy,dz,dc,M=b.geometry(y,c,z,ids,True)
            for j in (0,1):
                U=hstack((csr_matrix(dy[:,j]),csr_matrix(dz[:,j]),M.multiply(dc[:,j,None])),format="csr")
                for sign in (-1,1):rows.append(hstack((sign*U,-np.ones((len(ids),1)))));rhs.append(-sign*l[:,j])
        if extra:
            re,ue=np.array(extra).T;v2,d2=sixbank(F.S*(1-re),ue);rawk=np.concatenate((raw,v2));dk=np.concatenate((DV,d2))
        else:rawk,dk=raw,DV
        W=rawk+dk@y;ks=parent.sr(W);i=np.flatnonzero(abs(ks).max(1)>.935);sub=W[i];field=dk[i];ep=1.5e-6
        ds=np.stack([(parent.sr(sub+ep*field[:,:,:,k])-parent.sr(sub-ep*field[:,:,:,k]))/(2*ep) for k in range(ny)],axis=-1).reshape(-1,ny)
        goal=max(.99968,current_f-.00022)
        for sign in (-1,1):rows.append(hstack((sign*csr_matrix(ds),csr_matrix((len(ds),nz+nc+1)))));rhs.append(goal-sign*ks[i].ravel())
        rows.append(hstack((csr_matrix((warp.ine.shape[0],ny+nz)),warp.ine,csr_matrix((warp.ine.shape[0],1)))));rhs.append(-warp.ine@c)
        E=hstack((csr_matrix((6,ny+nz)),warp.eq,csr_matrix((6,1))));bounds=[(-.026,.026)]*ny+[(max(-.012,-.038-a),min(.012,.038-a)) for a in z]+[(-.055,.055)]*nc+[(0,None)]
        sol=linprog(np.r_[np.zeros(ny+nz+nc),1.],A_ub=vstack(rows,format="csr"),b_ub=np.concatenate(rhs),A_eq=E,b_eq=warp.rhs-warp.eq@c,bounds=bounds,method="highs")
        if not sol.success:history.append(dict(accepted=False,message=sol.message));break
        dy,dz,dc=np.split(sol.x[:-1],[ny,ny+nz]);tries=[];accepted=False
        for kk in range(10):
            a=2.**-kk;yn=y+a*dy;zn=z+a*dz;cn=c+a*dc;row=dict(alpha=a,Lip=chart_lip(zn));tries.append(row)
            if row["Lip"]>=.64:continue
            p=[float(abs(b.all(yn,cn,zn)).max()) for b in banks];row["log"]=p
            if max(p)>max(p0)-1e-7:continue
            k=float(abs(parent.sr(rawk+dk@yn)).max());row["focal"]=k
            if k>max(.999995,current_f-.00002*a):continue
            F.weight=yn;focal=search_focal(F,rh,uh,yn);row["refined_focal"]=focal;extra.append(tuple(focal[1:]))
            if focal[0]>max(.999995,current_f-.00002*a):continue
            geom=edge.two_geometry(F,np.zeros(1),sh,jet);ball=max(geom["four_sampled_ball_ratios"]);D=geom["sampled_centered_diameter"];row.update(ball=ball,D=D)
            if max(ball,geom["cap"]["max_focal"])>=1 or D>=10.09998:continue
            y,c,z=yn,cn,zn;current_f=focal[0];accepted=True;break
        F.weight=y;history.append(dict(predicted=float(sol.fun),accepted=accepted,work=p0,trials=tries,physical_l2=float(np.linalg.norm(y-y0))))
        save(y,c,z,sites,radii,scale);print("FINITE POSITIVE LEAF AND GENUINE WORLD UPDATE",json.dumps(history[-1],separators=(",",":")),flush=True)
        if not accepted and not any("refined_focal" in t for t in tries):break
    final_log=[float(abs(b.all(y,c,z)).max()) for b in banks];final_geom=edge.two_geometry(F,np.zeros(1),sh,jet);final_focal=search_focal(F,rh,uh,y)
    out=dict(annular_scale=scale,annular_candidates=options,parent=48396273519,independent_shape=[183,287],initial_log=held0,jacobian_test=fd,initial_focal=f0,history=history,final_log=final_log,final_focal=final_focal,final_geometry=final_geom,warp=warp.audit(c),world_l2=float(np.linalg.norm(y-y0)),chart_lip=chart_lip(z),elapsed=time.perf_counter()-st)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));print("JOINT ACTUAL CAP POSITION AND TWO DIMENSIONAL LEAF RETURN",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
