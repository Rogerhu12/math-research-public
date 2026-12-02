"""Evaluate both physical first derivatives and the true warped Gram on independent inner-shoulder meshes."""
import argparse
import json
from pathlib import Path
import numpy as np
from arc_port_jet import sha
from geometric_gram_step import strain
from physical_center_jet import center, lift
from readback_closed_step import eval_field
from smallcut_c2_representative import SharedJetQuintic
from true_profile import TrueTurns, v as exact


def mesh(knots, end, sub, radial_offset, edges, whole):
    old = knots if whole else knots[knots<=end]
    frac = (np.arange(sub)+radial_offset)/sub
    if np.min(frac)<0 or np.max(frac)>=1:
        raise ValueError("Radial fractions must belong to the original quintic span")
    internals = old[:-1,None]+np.diff(old)[:,None]*frac
    edge = end-.045+.045*(np.arange(edges)+radial_offset)/edges
    selected = end-np.array([.001,.002,.004,.008,.016,.032,.065,.12,.20,.36,.55])
    all_points=np.unique(np.r_[old,internals.ravel(),edge,selected,end])
    return all_points[(all_points>=old[0])&(all_points<=old[-1])]


def peak(errors,theta,s,select):
    if not np.any(select):return None
    sub=errors[:,select]
    i,j=np.unravel_index(np.argmax(sub),sub.shape)
    return [float(sub[i,j]),float(s[select][j]),float(theta[i])]


def origin_check(rep,odd,even,theta,c,m,warp,width,model):
    zero=np.array([0.0])
    fn=lambda i,j:eval_field(rep,zero,i,theta,odd,even,False,j)
    X={(3,0):fn(3,0)}
    lift(zero,width,X,lambda i,j:fn(i,j)[:,0],m,c,warp,theta)
    u=theta-.5*warp*np.sin(2*theta)
    w=center(m,c,0.,u)[2]
    n2=np.sum(w*w,axis=1)
    a=float(model.scale.mid);q=float(model.pieces[0]["q"].mid)
    D=-a**3*q*w/n2[:,None]
    D[:,2]-=24*float(model.delta.mid)/float(model.L.mid)**2
    reference={}
    for mm in (4,8):
        ix=np.flatnonzero(m==mm)
        if len(ix)!=1:continue
        dc=np.zeros(len(c));dc[ix[0]]=1
        dw=center(m,c,0.,u,dc)[2]
        deriv=a**3*q*(-dw/n2[:,None]+2*w*(np.sum(w*dw,axis=1)/n2**2)[:,None])
        reference[str(mm)]=float(np.linalg.norm(deriv,axis=1).max())
    return dict(true_material_scale=a,true_meridian_first_turn_q=q,
        true_atlas_third_vertical=float(D[0,2]),
        point_max_third_space_error=float(np.linalg.norm(X[3,0][:,0]-D,axis=1).max()),
        fixed_material_third_column_max=reference)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("shoulder","fixed","out"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--end",type=float,default=1.5949426040405668)
    p.add_argument("--quarter",type=int,default=48)
    p.add_argument("--sub",type=int,default=2)
    p.add_argument("--offset",type=float,default=.29)
    p.add_argument("--radial-offset",type=float,default=0.)
    p.add_argument("--edge-count",type=int,default=225)
    p.add_argument("--save-grid",action="store_true")
    p.add_argument("--whole",action="store_true")
    args=p.parse_args()
    receipt=json.loads(args.shoulder.with_suffix(".json").read_bytes())
    fixed_sha=sha(args.fixed);tensor_sha=sha(args.shoulder)
    assert receipt["arrays"]==tensor_sha and receipt["fixed_target"]==fixed_sha
    with np.load(args.shoulder) as raw:
        knots=raw["knots"];odd=raw["odd"];even=raw["even"]
        c=raw["core_coefficients"];m=raw["core_frequencies"]
        warp=float(raw["chart_E0"]);width=float(raw["lift_width"])
        assert float(raw["chart_Epp"])==0 and float(raw["chart_warp"])==warp and args.end in knots
        rep=SharedJetQuintic(knots,raw["jets"])
        model=TrueTurns(json.loads(args.fixed.read_bytes()),raw)
    s=mesh(knots,args.end,args.sub,args.radial_offset,args.edge_count,args.whole)
    assert s[0]==0 and s[-1]<=knots[-1] and np.isin(knots[knots<=args.end],s).all()
    theta=np.unique(np.r_[0.,(np.arange(args.quarter)+args.offset)*np.pi/(2*args.quarter),np.pi/2])
    if theta.min()<0 or theta.max()>np.pi/2:raise ValueError("Angular offset leaves the quadrant")
    hp=np.array([float(model.coordinate(exact(x))[1].mid) for x in s])
    radius=np.array([float(model.jets(exact(x))[0].mid) for x in s])
    u=np.clip(4*s/knots[-1]-3,0,1)
    e=warp*(1-u**3*(10-15*u+6*u*u));ep=-120*warp*u*u*(1-u)**2/knots[-1]
    V,T,G=[np.empty((len(theta),len(s),3)) for _ in range(3)]
    for j in range(0,len(theta),8):
        take=slice(j,min(j+8,len(theta)));th=theta[take]
        fn=lambda rad,i,an:eval_field(rep,rad,i,th,odd,even,False,an)
        X={(1,0):fn(s,1,0),(0,1):fn(s,0,1)}
        lift(s,width,X,lambda i,an:fn(s[:1],i,an)[:,0],m,c,warp,th)
        V[take]=X[1,0];T[take]=X[0,1]
        ps=-.5*np.outer(np.sin(2*th),ep);pt=1-np.outer(np.cos(2*th),e)
        G[take]=np.stack((hp**2+radius**2*ps**2,radius**2*ps*pt,radius**2*pt**2),axis=-1)
    h=np.sqrt(G[...,0]-G[...,1]**2/G[...,2]);r=np.sqrt(G[...,2]);ga=G[...,1]/G[...,2]
    _,errors=strain(V,T,h,r,ga)
    turn=float(model.pieces[-1]["start"].mid)
    physical=np.array([float(model.coordinate(exact(x))[0].mid) for x in s])
    out=dict(source=sha(Path(__file__)),tensor=tensor_sha,fixed_target=fixed_sha,
        shape=[len(theta),len(s)],inner_end=args.end,turned_meridian=turn,
        angular_offset=args.offset,radial_sub=args.sub,radial_offset=args.radial_offset,dense_edge_count=args.edge_count,
        endpoints_and_original_breaks=True,maximum=peak(errors,theta,s,np.ones_like(s,dtype=bool)),
        before_turn=peak(errors,theta,s,physical<=turn),short_cone_strip=peak(errors,theta,s,(physical>turn)&(s<=args.end)),
        outer_cone=peak(errors,theta,s,s>=args.end),center_third_diagnostic=origin_check(rep,odd,even,theta,c,m,warp,width,model),
        scope="Sampled physical relative spectral Gram on the stated mesh and the one-sided stored third jet at the material equator.")
    if args.save_grid:
        raw=args.out.with_suffix(".npz");tmp=raw.with_suffix(".partial")
        with tmp.open("wb") as f:
            np.savez_compressed(f,knots=s,theta=theta,target_Gram=G,source_s=V,source_theta=T,quadrant_only=True)
        tmp.replace(raw);out["arrays"]=sha(raw)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(out["maximum"],out["before_turn"],out["short_cone_strip"],out["center_third_diagnostic"],flush=True)


if __name__=="__main__":
    main()
