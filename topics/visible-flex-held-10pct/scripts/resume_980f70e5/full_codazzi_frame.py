"""Develop a real mixed Codazzi shoulder and compare six Cartesian jets to its own signed cone."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline

from actual_equator_cauchy import spectral
from arc_port_jet import sha
from mixed_codazzi_shoulder import AngularRows, Meridian
from project_inner_cone_port import parameters, values
from true_profile import v as exact


def magnitude(x):
    return np.linalg.norm(x, axis=1)


def dot(x,y):
    return np.einsum("ij,ij->i",x,y)


def angular(x, order):
    return spectral((x-x.mean(axis=0)).T, order=order).T


def triad(A,B):
    a=A/np.linalg.norm(A)
    t=B-(B@a)*a
    t/=np.linalg.norm(t)
    return np.vstack([a,t,np.cross(t,a)])


def six_and_geometry(U, gamma, er, et, rho, s, r, rp, L):
    v,A,T,n=U
    X=gamma+v
    X[:,2]+=s
    Xu=et+angular(v,1)
    Xuu=-er/rho[:,None]+angular(v,2)
    B=Xu/r
    aa,ab,bb=dot(A,A),dot(A,B),dot(B,B)
    normal=np.cross(B,A)
    area=magnitude(normal)
    normal/=area[:,None]
    Xll=L[:,None]*n
    Xlu=angular(A,1)
    h0=dot(normal,Xll);h1=dot(normal,Xlu)/r;h2=dot(normal,Xuu)/r**2
    det=aa*bb-ab*ab
    tr=(bb*h0-2*ab*h1+aa*h2)/det
    ga=(h0*h2-h1*h1)/det
    curvature=abs(tr/2)+np.sqrt(np.maximum(0,tr*tr/4-ga))
    error=abs((aa+bb)/2-1)+np.hypot((aa-bb)/2,ab)
    return [X,A,Xu,Xll,Xlu,Xuu],dict(s=float(s),radius=float(r),true_Gram=float(error.max()),
        min_area=float(area.min()),curvature=float(curvature.max()),support=float(dot(normal,X).min()),
        ambient_radius=float(magnitude(X).max()),angular_compatibility=float(magnitude(B-T).max()),
        frame_orthogonality=float(max(abs(dot(A,T)).max(),abs(dot(A,n)).max(),abs(dot(T,n)).max(),
                                     abs(dot(A,A)-1).max(),abs(dot(T,T)-1).max(),abs(dot(n,n)-1).max())))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("field","support","raw","fixed","physical","out"):
        p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--cut",type=float,default=1.5949426040405668)
    p.add_argument("--angles",type=int,default=1024)
    p.add_argument("--step",type=float,default=.0006)
    p.add_argument("--offset",type=float,default=.173)
    a=p.parse_args()
    rep=json.loads(a.field.with_suffix(".json").read_bytes())
    sources={k:sha(getattr(a,k)) for k in ("support","raw","fixed","physical")}
    if rep["inputs"]!=sources or rep["arrays"]!=sha(a.field):
        raise ValueError("The shape and fixed profiles do not match the actual mixed solution")
    with np.load(a.field) as z:
        g=z["grid"];yf=z["y"];labels=z["labels"].tolist();controls=z["controls"]
    K=(len(yf)-1)//2
    if a.angles<max(4*K+1,400) or a.angles%2:
        raise ValueError("Use an even independent physical circle resolving at least the raw input")
    fixed=json.loads(a.fixed.read_bytes())
    raw,R,W,rad,_=parameters(a.raw,a.fixed,a.physical,a.cut)
    eq=json.loads(a.support.read_bytes())
    modes=np.asarray(eq["core_frequencies"])
    c=np.array([float.fromhex(x) for x in eq["core_coefficients_hex"]])
    for name,value in zip(labels,controls):
        m=int(name[1:])
        if name.startswith("c"):
            c[np.flatnonzero(modes==m).item()]+=value
        elif name.startswith("z"):
            i=raw["even"].index(m)
            raw["z_even_cos_hex"][i]=(float.fromhex(raw["z_even_cos_hex"][i])+value).hex()
        else:raise ValueError("Unexpected physical shape control")
    counts=np.maximum(1,np.ceil(np.diff(g)/a.step).astype(int))
    grid=np.r_[0.,np.concatenate([np.linspace(g[j],g[j+1],n+1)[1:] for j,n in enumerate(counts)])]
    stops=set(np.cumsum(counts))
    profile=Meridian(fixed,g[-1])
    chart=None
    if rep.get("support_chart") is None:
        model=AngularRows(K,max(96,8*K+16),profile)
    else:
        from fixed_support_angular_chart import SupportChart,SupportAngularRows
        chart=SupportChart(eq,rep["support_chart"])
        model=SupportAngularRows(K,max(96,8*K+16),profile,chart)
    spline=CubicHermiteSpline(g,yf.T,model.rhs(g,yf).T)
    samples=np.empty(2*len(grid)-1);samples[::2]=grid;samples[1::2]=(grid[:-1]+grid[1:])/2
    rr,rp,rpp=profile.evaluate(samples)
    coeff=spline(samples)
    u=(np.arange(a.angles)+a.offset)*2*np.pi/a.angles
    phi=u.copy();w=(1-modes**2)*c
    for _ in range(18):
        ph=phi[:,None]*modes
        phi-=(phi+np.sin(ph)@(w/modes)-u)/(1+np.cos(ph)@w)
    ph=phi[:,None]*modes
    rho=1+np.cos(ph)@w
    if np.min(rho)<=0 or np.max(abs(phi+np.sin(ph)@(w/modes)-u))>2e-13:
        raise ValueError("The final support has no verified numerical material inverse on the grid")
    zero=np.zeros_like(phi)
    er=np.column_stack([np.cos(phi),np.sin(phi),zero])
    et=np.column_stack([-np.sin(phi),np.cos(phi),zero])
    ez=np.zeros_like(er);ez[:,2]=1.
    gamma=er*(1+np.cos(ph)@c)[:,None]-et*(np.sin(ph)@(modes*c))[:,None]
    U=np.stack([np.zeros_like(er),ez,et,er])
    sin=np.sin(u[:,None]*model.f)
    cos=np.column_stack([np.ones(len(u)),np.cos(u[:,None]*model.f)])
    def original(i):
        if chart is not None and samples[i]<chart.width:
            xi=chart.inverse(samples[i],u)
            pc=xi[:,None]*model.f
            M=np.sin(pc)@coeff[i,:K]
            N=coeff[i,K]+np.cos(pc)@coeff[i,K+1:]
        else:
            M=sin@coeff[i,:K];N=cos@coeff[i,K:]
        if np.max(N)>=0:
            raise ValueError("The actual Gauss denominator changed sign inside the finite field")
        return (M*M-rr[i]*rpp[i])/N,M/rr[i]
    def derivative(V,L,m):
        A,T,n=V[1:]
        return np.stack((A-ez,L[:,None]*n,m[:,None]*n,-L[:,None]*A-m[:,None]*T))
    records=[]
    for j,h in enumerate(np.diff(grid)):
        i=2*j
        L0,M0=original(i);L1,M1=original(i+1);L2,M2=original(i+2)
        k0=derivative(U,L0,M0)
        k1=derivative(U+h*k0/2,L1,M1)
        k2=derivative(U+h*k1/2,L1,M1)
        k3=derivative(U+h*k2,L2,M2)
        U+=h*(k0+2*k1+2*k2+k3)/6
        # Include alternating subdivisions as well as every original collocation node.
        if (j+1 in stops) or j%4==1:
            jets,rec=six_and_geometry(U,gamma,er,et,rho,grid[j+1],rr[i+2],rp[i+2],L2)
            records.append(rec)
    ideal,_,cone=values(raw,R,W,(exact(float(rad[0].mid)),exact(-1/np.sqrt(1+W*W)),exact(0)),
                        (0.,0.,0.),a.angles,a.offset)
    X,A,Xll=ideal
    target=[X,A,angular(X,1),Xll,angular(A,1),angular(X,2)]
    initial=triad(jets[1][0],jets[2][0]);goal=triad(target[1][0],target[2][0])
    rigid=initial.T@goal
    trans=target[0][0]-jets[0][0]@rigid
    dz=float(np.mean(jets[0][:,2]-target[0][:,2]))
    vertical=np.array([0.,0.,dz])
    free=[float(magnitude(v@rigid+(trans if i==0 else 0.)-q).max()) for i,(v,q) in enumerate(zip(jets,target))]
    fixed=[float(magnitude(v-q-(vertical if i==0 else 0.)).max()) for i,(v,q) in enumerate(zip(jets,target))]
    out=dict(source=sha(Path(__file__)),field=sha(a.field),inputs=sources,controls=rep["controls"],angles=a.angles,
        support_chart=rep.get("support_chart"),offset=a.offset,step=a.step,radial_steps=len(grid)-1,sampled_rows=len(records),right_radius=float(rr[-1]),
        maximum_Gram=max(q["true_Gram"] for q in records),maximum_curvature=max(q["curvature"] for q in records),
        minimum_support=min(q["support"] for q in records),minimum_area=min(q["min_area"] for q in records),
        maximum_radius=max(q["ambient_radius"] for q in records),maximum_compatibility=max(q["angular_compatibility"] for q in records),
        maximum_frame_error=max(q["frame_orthogonality"] for q in records),cone=cone,rigid_rotation=rigid.tolist(),
        rigid_translation=trans.tolist(),height_offset=dz,one_rigid_placement_six_jets=free,
        sole_height_placement_six_jets=fixed,worst_Gram_row=max(records,key=lambda r:r["true_Gram"]),
        scope="Independent sampled Cartesian development from the actual support and all six signed boundary jets. Supremum and reach still require continuous enclosures.")
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(out["maximum_Gram"],free,fixed,flush=True)


if __name__=="__main__":
    main()
