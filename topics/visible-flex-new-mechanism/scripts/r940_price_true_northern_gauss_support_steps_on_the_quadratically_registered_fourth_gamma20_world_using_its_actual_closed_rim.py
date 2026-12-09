"""Move the actual cap by a northern normal support with a C2 horizontal material lift."""
import time,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_apply_a_northern_gauss_support_by_a_true_horizontal_material_graph_using_only_the_two_jets_of_the_actual_cap import Horizontal,Supports
from r940_release_the_entire_clamped_sublength_warp_during_the_physical_world_projection_of_the_global_regular_pole_solution import prepare,parent,edge,Added,Warp
from r940_follow_the_true_angular_orthogonal_flow_on_the_fourth_world_cap_and_price_a_jointly_released_radial_length_and_circumference import TrueTable
from r940_compose_two_exactly_monotone_annular_material_coordinates_without_the_old_cubic_outer_rim_attenuation import Annular
OUT="northern-gauss-support-and-the-actual-fourth-cap-two-jet-world"
def directions(N,logs):
    found=[];cuts=[]
    for i in np.argsort(-abs(logs).max(axis=1)):
        n=N[i];nu=n[1]
        if nu<.21:continue
        angle=min(.49,np.arcsin(min(1.,nu))-.102)
        if any(np.linalg.norm(n-z)<.23 for z in found):continue
        found.append(n);cuts.append(np.cos(angle))
        if len(found)>=32:break
    if not found:raise ArithmeticError("no active northern normals")
    return Supports(found,cuts)
def gaussian_second(support):
    c=support.cuts;d=1-c;A=20*(1+c)/d;B=45*c/d
    v=np.clip(6*A/(4*B+np.sqrt(16*B**2+1440*A)),0.,1.)
    return np.maximum(5/d-1,A*v**3-B*v**4-24*v**5)
class Bank:
    def __init__(self,F,model,warp,c,z,L,scale,r,u):
        self.F=F;self.r=r;self.u=u;buf=[];zr=scale*z[:L.nr];zt=scale*z[L.nr:]
        for ids in np.array_split(np.arange(len(r)),max(1,(len(r)+199)//200)):
            a,b=r[ids],u[ids];v,t,dr,dt,_=parent.chart(*model.args,a,b,model.inner)
            A,C=model.factors(v);dr=dr/A[:,None];dt=dt/C[:,None]
            o,g,j=L.basis(v,t,0);R=v+o@zr;Dr=(1+g@zr)[:,None]*dr+(j@zr)[:,None]*dt
            o,g,j=L.basis(R,t,1);Dth=(g@zt)[:,None]*Dr+(1+j@zt)[:,None]*dt
            M,fix=warp.matrix(R);A=model.factors(R)[0];C=fix+M@c
            buf.append(np.linalg.inv(np.stack((A[:,None]*Dr,C[:,None]*Dth),axis=2)))
        self.inv=np.concatenate(buf);self.V=F.field(F.S*(1-r),u)
    def price(self,F=None,with_field=False):
        V=self.V if F is None else F.field(F.S*(1-self.r),self.u)
        P=V[:,1:3];G=P@P.swapaxes(1,2);n=np.cross(P[:,0],P[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        B=np.einsum("nki,ni->nk",V[:,3:],n);II=np.stack((B[:,:2],B[:,1:]),axis=1)
        R=np.linalg.inv(np.linalg.cholesky(G));k,Z=np.linalg.eigh(R@II@R.swapaxes(1,2));C=Z.swapaxes(1,2)@R@P
        raw=np.stack((-self.F.S*P[:,0],P[:,1]/self.r[:,None]),axis=1);T=self.inv@raw
        ev,W=np.linalg.eigh(T@T.swapaxes(1,2));Lg=np.log(ev)
        if with_field:
            D=-P@(C.swapaxes(1,2)@(k[:,:,None]*C));return Lg,n,k,C,D,T,ev,W
        return float(abs(Lg).max()),float(np.sqrt(np.mean(Lg**2))),float(1.01*abs(k).max())
    def derivatives(self,support):
        log,n,k,C,dn,T,ev,W=self.price(with_field=True);co=n@support.axes.T;d=1-support.cuts
        x=np.maximum(0.,(co-support.cuts)/d);h=x**5;hp=5*x**4/d;hpp=20*x**3/(d*d)
        nd=np.maximum(.075,n[:,1]);q=hp/nd[:,None]
        gh=q[:,:,None]*support.axes[None,:,:];gh[:,:,1]-=h/nd[:,None]**2
        raw=np.einsum("nij,nkj->nik",dn,gh);raw[:,0]*=-self.F.S;raw[:,1]/=self.r[:,None]
        change=self.inv@raw;V=W.swapaxes(1,2);tid=(V@T)[:,:,1];dg=2*tid[:,:,None]*(V@change)/ev[:,:,None]
        dk=1.01*k[:,:,None]**2*(hpp[:,None,:]*np.einsum("nki,ai->nka",C,support.axes)**2+(h-hp*co)[:,None,:])
        return log,dg,k*1.01,dk
def main():
    begin=time.perf_counter();w,x,H,q0,q1,q,h,reg,pa,clk,K,sh,jet=prepare();K=float(K)
    a,=Path("installed-wider").rglob("*.npz")
    with np.load(a) as z:
        w.C=Added(w.C,z["positive_radial_difference"],float(z["positive_half_width"]),1,0)
        sh=Added(sh,z["negative_radial_difference"],float(z["negative_half_width"]),-1,sh.S);inner=float(z["material_compression"])
    a,=Path("fourth").rglob("*.npz")
    with np.load(a) as z:
        F=parent.Physical(w,x,parent.Open(w.S),z["clamped_modes"]);F.weight=z["physical_weights"];c=z["radial_warp_controls"]
    a,=Path("returned-chart").rglob("*.npz");L=Annular(w.S)
    with np.load(a) as z:
        chart=z["correction"]
        if not np.array_equal(z["radial_centers_widths"],L.ch):raise ArithmeticError("wrong annular chart support")
    model=TrueTable(w,F,H,h,clk,K,reg,q0,q1,q,inner);warp=Warp(w,H,h,clk,K)
    opts=[]
    r,u=parent.grid(61,103)
    for a in (0.,.5,1.):
        B=Bank(F,model,warp,c,chart,L,a,r,u);opts.append([a,B.price()])
    scale=min(opts,key=lambda z:z[1][0])[0]
    banks=[Bank(F,model,warp,c,chart,L,scale,*parent.grid(*shape)) for shape in ((69,117),(103,167))]
    g,n,*_=banks[-1].price(with_field=True);sup=directions(n,g);m=len(sup.axes);bound=gaussian_second(sup);data=[b.derivatives(sup) for b in banks]
    start=[b.price() for b in banks];peak=max(x[0] for x in start);rows=[];rhs=[]
    # Preserve both tails. A second LP can descend the global RMS inside the first true peak model.
    for log,dg,k,dk in data:
        ids=np.argsort(-abs(log).max(axis=1))[:600]
        J=dg[ids].reshape(-1,m);ell=log[ids].ravel()
        hot=abs(k).max(1)>.948
        for sign in (-1,1):
            rows.append(np.c_[sign*J,-np.ones(len(J))]);rhs.append(-sign*ell)
            Fk=dk[hot].reshape(-1,m);rows.append(np.c_[sign*Fk,np.zeros(len(Fk))]);rhs.append(.999995-sign*k[hot].ravel())
    A=np.vstack(rows);rhs=np.hstack(rhs);sizes=.08/bound
    res=linprog(np.r_[np.zeros(m),1.],A_ub=A,b_ub=rhs,bounds=[(-s,s) for s in sizes]+[(0,None)],method="highs")
    if not res.success:raise ArithmeticError(res.message)
    target=min(peak+2e-6,res.fun+1e-5);grad=sum(np.einsum("ni,nik->k",v[0],v[1])/v[0].size for v in data)
    bnds=[(-v,v) for v in sizes]
    tighten=linprog(grad,A_ub=A[:,:-1],b_ub=rhs-A[:,-1]*target,bounds=bnds,method="highs")
    dz=tighten.x if tighten.success else res.x[:-1]
    # Keep ||B S|| below one on the measured banks. Every finite world is then separately repriced.
    dz*=min(1.,.33/(bound@abs(dz)+1e-30));rows=[];saved=None
    for a in (1.,.5,.25,.125):
        z=a*dz;Y=Horizontal(F,sup,z);ww=banks[0].price(Y);row=dict(alpha=a,work=ww,inverse=Y.max_inverse);rows.append(row)
        if ww[0]>start[0][0]+8e-6 or ww[1]>=start[0][1]-5e-8 or ww[2]>=1:continue
        hh=banks[1].price(Y);row["held"]=hh
        if hh[0]>start[1][0]+8e-6 or hh[1]>=start[1][1]-5e-8 or hh[2]>=1:continue
        geo=edge.two_geometry(Y,np.zeros(1),sh,jet);row["geometry"]=geo
        if max(geo["four_sampled_ball_ratios"])>=1 or geo["sampled_centered_diameter"]>=10.09998 or geo["cap"]["max_focal"]>=1:continue
        saved=z;break
    if saved is None:saved=np.zeros(m)
    np.savez_compressed(OUT+".npz",support_weights=saved,attempted_ray=dz,axes=sup.axes,cuts=sup.cuts,chart_scale=scale)
    out=dict(parent=48390010861,chart=48381081595,supports=m,minimum_supported_normal=float(min(sup.south)),chart_options=opts,selected_chart=scale,
         initial=start,predicted=float(res.fun),sum_B_bound=float(bound@abs(dz)),accepted=bool(np.any(saved)),trials=rows,seconds=time.perf_counter()-begin)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));print("NORTH EXACT GRAPH POSITION RETURN",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
