"""Actual tilted upper-core disks with new lower floors and both true normal fans.
The nested planar chart is perturbed to its new exact rim, rather than replaced
by a star-domain assumption. All accepted geometry belongs to one actual body.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import core_first_yaw as previous
import noncoaxial_core as displacement
base,raised=previous.base,previous.raised

def matrix(a):
    co,si=np.cos(a),np.sin(a)
    return np.array([[1.,0.,0.],[0.,co,-si],[0.,si,co]])

def posed_rim(uj,c,Q):
    P,N=base.rim_j(uj,c);zero=P[0]*0
    rel=[P[0],P[1],P[2]-c["height"]]
    p=[sum((Q[i,j]*rel[j] for j in range(3)),zero) for i in range(3)]
    n=[sum((Q[i,j]*N[j] for j in range(3)),zero) for i in range(3)]
    p[2]=p[2]+c["height"];return p,n

def old_planar(pj,uj,c):
    A,_=base.amplitude_j(pj,c)
    B=pj**3/3*base.smooth((pj-c["core_neck"])/c["planar_ramp"])
    taper=base.smooth((pj-c["core_neck"]-.001)/.002)
    return [(pj+taper*A)*base.cos(uj)-taper*B*base.cos(3*uj),
            (pj-taper*A)*base.sin(uj)+taper*B*base.sin(3*uj)]

def layout(c,Q,nr,nu,nv,shift):
    ps=c["core_neck"]+.001
    p=np.unique(np.r_[np.linspace(ps,c["rho"],nr),ps+np.array([.00025,.0005,.001,.0015,.002,.003])])
    u=2*np.pi*(np.arange(nu)+shift)/nu;v=np.linspace(0,1,nv)
    pp,uu=np.meshgrid(p,u,indexing="ij");pj,uj=base.J.var(pp.ravel(),1),base.J.var(uu.ravel(),2)
    old,_=base.rim_j(uj,c);new,_=posed_rim(uj,c,Q);xy=old_planar(pj,uj,c)
    w=base.smooth((pj-ps)/(c["rho"]-ps))
    X,Y=xy[0]+w*(new[0]-old[0]),xy[1]+w*(new[1]-old[1])
    fc=base.true_derivatives([X,Y,raised.raised_j(base.sqrt(X*X+Y*Y),c)])
    fl=np.c_[pp.ravel(),uu.ravel()]
    vv,wu=np.meshgrid(v,u,indexing="ij");vj,uj=base.J.var(vv.ravel(),1),base.J.var(wu.ravel(),2)
    P,_=posed_rim(uj,c,Q);f=raised.raised_j(base.sqrt(P[0]*P[0]+P[1]*P[1]),c)
    wc=base.true_derivatives([P[0],P[1],(1-vj)*P[2]+vj*f]);wl=np.c_[vv.ravel(),wu.ravel()]
    uj=base.J.var(u,2);P,N=posed_rim(uj,c,Q)
    planar_jac=fc[1,:,0]*fc[2,:,1]-fc[1,:,1]*fc[2,:,0]
    return dict(s=p,u=u,v=v,floor=fc,floor_labels=fl,wall=wc,wall_labels=wl,
        topedge=base.true_derivatives(P),hardnormal=base.true_derivatives(N)[:6],
        rim=(len(p)-1)*len(u)+np.arange(len(u)),planar_jacobian=planar_jac)

def hard_core_xy(z,c,Q):
    x,y=z.T;s=x*x+y*y;R=c["offset_radius"];f=2*R/(1+s);w=2*R/(1+s)**2
    C=np.c_[x-x**3/3+x*y*y+f*x,y+x*x*y-y**3/3-f*y,x*x-y*y-R*(1-s)/(1+s)]
    C=C@Q.T;C[:,2]+=c["height"]
    J=np.empty((len(z),3,2));J[:,0,0]=(1-x*x+y*y)*(1+w);J[:,0,1]=2*x*y*(1-w)
    J[:,1,0]=2*x*y*(1+w);J[:,1,1]=(1+x*x-y*y)*(1-w)
    J[:,2,0]=2*x*(1+w);J[:,2,1]=-2*y*(1-w)
    J=np.einsum("ab,nbc->nac",Q,J)
    return C,J

def inverse(target,c,Q,nr,u):
    t=target.reshape(nr,len(u),2);z=None;out=np.empty((nr,len(u)));worst=0.
    for i in range(nr-1,-1,-1):
        if z is None:z=c["rho"]*np.c_[np.cos(u),np.sin(u)]
        else:z=z.copy()
        for k in range(60):
            C,J=hard_core_xy(z,c,Q);f=C[:,:2]-t[i];err=np.linalg.norm(f,axis=1)
            if err.max()<3e-13:break
            J=J[:,:2];step=np.linalg.solve(J,f[...,None])[...,0];scale=np.ones(len(u))
            for search in range(30):
                trial=z-scale[:,None]*step;TC,_=hard_core_xy(trial,c,Q)
                te=np.linalg.norm(TC[:,:2]-t[i],axis=1)
                bad=(te>err)|(np.sum(trial*trial,axis=1)>(c["rho"]+2e-10)**2)
                if not bad.any():break
                scale=np.where(bad,scale/2,scale)
            z=z-scale[:,None]*step
        C,J=hard_core_xy(z,c,Q);err=np.linalg.norm(C[:,:2]-t[i],axis=1)
        worst=max(worst,float(err.max()))
        if err.max()>3e-10:raise ArithmeticError(("tilted actual core inverse unresolved",i,float(err.max())))
        out[i]=C[:,2]
    return out.ravel(),worst

def read(c,Q,spec,quarter,ql,hard,tabs,out,tag):
    l=layout(c,Q,*spec);nu=len(l["u"])
    row=dict(tag=tag,outer_gap=float((l["wall"][0,:nu,2]-l["wall"][0,-nu:,2]).min()),
        planar_jacobian_minimum=float(l["planar_jacobian"].min()))
    arrays=dict(floor=l["floor"],wall=l["wall"],floor_labels=l["floor_labels"],wall_labels=l["wall_labels"],
        planar_jacobian=l["planar_jacobian"])
    if row["outer_gap"]<=0 or row["planar_jacobian_minimum"]<=0:
        row.update(passed_finite=False,failure="Actual outer gap or orientation of the new nested planar chart")
        np.savez_compressed(out/(tag+".npz"),**arrays);return row
    top,err=inverse(l["floor"][0,:,:2],c,Q,len(l["s"]),l["u"])
    row.update(actual_upper_inverse_residual=err,whole_sampled_core_gap=float((top-l["floor"][0,:,2]).min()))
    items,j,N,k,labels,seam=displacement.body(c,l,quarter,ql)
    pieces=[previous.summarize_piece(name,f,lab) for name,f,lab in items]
    row.update(points=j.shape[1],curvature=float(abs(k).max()),pieces=pieces,seam=seam)
    good=row["whole_sampled_core_gap"]>0 and row["curvature"]<1/c["target_reach"] and seam<2e-7
    good=good and all(x["normal_factor_minimum"]>0 and x["normal_identity_error"]<2e-5
        and x.get("offset_identity_error",0)<2e-5 and x.get("fan_angle_range",[0,0])[1]<np.pi for x in pieces)
    if good:
        hx,hn=hard;center=np.array([0,0,c["height"]]);hx=(hx-center)@Q.T+center;hn=hn@Q.T;r=c["target_reach"]
        fixed=(hx,hn,{s:cKDTree(hx+s*r*hn) for s in (-1,0,1)},tabs)
        row["geometry"]=previous.gates(c,j,N,fixed)
        vals=[p[key] for p in row["geometry"]["orders"] for key in ("self","upper","lower")]
        good=min(vals)>=-1e-9 and row["geometry"]["finite_inside_ball_diameter_expression"]<c["diameter_limit"]
    row["passed_finite"]=bool(good)
    arrays.update(actual=j,normal=N,curvature=k,labels=labels,actual_upper_core_height=top)
    for name,f,_ in items:
        for key in ("nj","core_k","normal_factor","edge_core_k","psi"):
            if key in f:arrays[name+"_"+key]=f[key]
    np.savez_compressed(out/(tag+".npz"),**arrays);return row

def main(config,out):
    started=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    rec=previous.restore(cfg["parent"],out/"retained");previous.write(out/"restore-receipt.json",rec)
    c=json.loads((out/"retained"/"smaller-geometry.json").read_text())
    end=np.pi*c["roll"]/2+c["ramp"];c["g"]=float(base.quarter(np.array([end]),c["roll"],c["ramp"])[0][0])
    c["core_neck"]=c["hole"]-c["g"]-c["offset_radius"]
    c["target_reach"]=cfg["radius"];c["diameter_limit"]=cfg["diameter_limit"]
    quarter,ql=previous.quarter_from_retained(out/"retained");hard=base.hard(c,67,313);tabs=base.meridians(c,771)
    np.savez_compressed(out/"shared-new-hard-grid-and-meridians.npz",position=hard[0],normal=hard[1],
        **{"lower_meridians_"+str(s):v for s,v in tabs.items()})
    rows=[]
    for i,(a,lift) in enumerate(cfg["new_inputs"]):
        ci=dict(c,raise_amount=lift);Q=matrix(a)
        previous.write(out/f"actual-input-{i:02d}.json",dict(configuration=ci,rotation=Q.tolist(),angle=a))
        try:
            row=read(ci,Q,[37,157,29,.367],quarter,ql,hard,tabs,out,f"new-tilted-core-{i:02d}-work")
        except ArithmeticError as error:
            row=dict(passed_finite=False,failure=str(error),unresolved_inverse=True)
        row.update(index=i,angle=a,raise_amount=lift,layout="work");rows.append(row)
        previous.write(out/f"new-tilted-core-{i:02d}-work.json",row);print("NEW_TILTED_CORE",json.dumps(row),flush=True)
        if row["passed_finite"]:
            row=read(ci,Q,[73,331,57,.471],quarter,ql,hard,tabs,out,f"new-tilted-core-{i:02d}-held")
            row.update(index=i,angle=a,raise_amount=lift,layout="held");rows.append(row)
            previous.write(out/f"new-tilted-core-{i:02d}-held.json",row);print("NEW_TILTED_HELD",json.dumps(row),flush=True)
    result=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),results=rows,
        seconds=time.perf_counter()-started,scope="Actual tilted new initial body pieces; no transferred marked-motion lower bound, common g, C2 seam field or continuous tube.")
    previous.write(out/"summary.json",result);print("NEW_TILTED_RESULT",json.dumps(result),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();main(a.config,a.out)
