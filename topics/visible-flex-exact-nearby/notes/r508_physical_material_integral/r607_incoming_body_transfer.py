"""True R607 incoming body data against the already certified R524 initializer.

Only the moving-root/core comparison is new. The original full body trial is
not regenerated. Scalar time jets are truncated after first order everywhere;
the sole second-order coefficient below belongs to the radial metric.
"""
import argparse, hashlib, json, math, subprocess
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar, root_table
from r508_material_inner import J
from r518_pointwise_root_body import (
    angular_matrix, eval_jets, trace_coefficients, root_only, projected, T0, CWIDTH)
from projected_root_third import T, Pair
from projected_aligned_phase import sqrt_p

UP=1.000000000002
SHIFT=(3e-13,1.9e-12)
BAND=1062

def bp(x):
    return Ball.endpoints(*x)

def high(x):
    return float(np.nextafter(np.max(x.mag()),np.inf))*UP+1e-290

def hull(items):
    return Ball.endpoints(
        np.minimum.reduce([x.c-x.r for x in items]),
        np.maximum.reduce([x.c+x.r for x in items]))

def one(root,name):
    p=list(root.rglob(name))
    if len(p)!=1:
        raise ValueError((name,len(p)))
    return p[0]

METRIC_SOURCE=r"""
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const [notes,out]=process.argv.slice(1),read=p=>JSON.parse(fs.readFileSync(p));
const filename=notes+'/2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const source=fs.readFileSync(filename,'utf8');
const first=source.indexOf('function generateAlignedCaps(');
const last=source.indexOf('\nfunction amplitudeCells(',first);
if(first<0||last<0)throw Error('aligned metric source layout');
const imports=source.slice(0,first).replaceAll(
  /from '(\.\/[^']+)'/g,(_,p)=>"from '"+pathToFileURL(notes+'/'+p.slice(2)).href+"'");
const body=source.slice(first,last);
const loop='for(let n=0;n<=180;n++){';
const times="const ta=mul(I('.000005'),I(n)),tb=mul(I('.000005'),I(n+1));";
if(body.split(loop).length!==2||body.split(times).length!==2)throw Error('aligned metric patch identity');
async function variant(point){
 let b=body.replace(loop,point?'for(let n=0;n<1;n++){':'for(let n=0;n<4;n++){');
 if(point)b=b.replace(times,'const ta=I(0),tb=I(0);');
 const text=imports+b+'\nexport {generateAlignedCaps};';
 return await import('data:text/javascript;base64,'+Buffer.from(text).toString('base64'));
}
const data=read(notes+'/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const old=read(notes+'/2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
const opt={eta:'8.449e-13',southShift:'3e-13',northShift:'1.9e-12'};
const core=(await variant(false)).generateAlignedCaps(data,old,opt);
const point=(await variant(true)).generateAlignedCaps(data,old,opt);
fs.writeFileSync(out,JSON.stringify({core,point}));
"""

def bounds(states,lo,hi):
    rows=[np.asarray(r["jet"]) for r in states if r["l"]<=hi and r["r"]>=lo]
    if not rows:
        raise ValueError("missing true root perturbation")
    z=np.max(rows,axis=0)*UP+1e-125
    if z.shape!=(4,3):
        raise ValueError("actual scalar jets through time order three")
    return z

def band(z,k,l):
    if k>3:
        raise ValueError("unavailable scalar fourth time derivative")
    return float(z[k,min(l,2)])*(BAND**max(l-2,0))*UP+1e-124

def geometry(rows,side):
    eps=1-2*side
    root=bp(rows[0]["root"])+Ball(0.,SHIFT[side]+1e-14)
    kap=[hull([bp(r["kap"][j])+bp(r["deltaKap"][j]) for r in rows]) for j in range(3)]
    u=hull([bp(r["u"][0])+bp(r["deltaU"][0]) for r in rows])
    w=hull([bp(r["w"])+Ball(0.,high(bp(r["w"]))*r["dlogW"]*(1+2*r["dlogW"])+1e-17) for r in rows])
    return root,kap,u,w

def full_source(row,point,Z,side,ids,N,cs,radius,z,interval):
    eps=1-2*side
    root,kap,u,w=geometry(row,side)
    trace=trace_coefficients(Z,root)
    i,cf=trace
    mat=[angular_matrix(f,l,ids,cs,N,radius) for l,f in enumerate(cf)]
    raw=eval_jets(i,Z,mat,J(bp(interval),1.),root,eps,side)
    # No unused higher scalar time derivative is constructed or assumed.
    fields=[]
    for l,rr in enumerate(raw):
        fields.append(tuple(T([
            v.a[0]+Ball(0.,band(z,k,l)),
            v.a[1]+Ball(0.,band(z,k+1,l))
        ]) for k,v in enumerate(rr)))
    (v,p,q),(a,pa,qa),(aa,paa,_),(aaa,_,_)=fields
    mu=T(kap[:2]); mup=T([kap[1],2*kap[2]])
    time=T([bp(interval),1.])
    k=-time*mu
    uj=T([u,-eps*k.a[0]])
    wj=T([w,eps*w*u])
    W=2*v-(p*p+a*a)/(wj*wj)
    C=(aa+uj*p)/(wj*wj)-1
    M=(pa-uj*a)/(wj*wj)
    X=(q-uj*p)/(wj*wj)-1
    Ca=(aaa+uj*pa)/(wj*wj)
    Ma=(paa-uj*aa)/(wj*wj)
    Xa=(qa-uj*pa)/(wj*wj)
    determinant=X*C-M*M
    determinant_a=Xa*C+X*Ca-2*M*Ma
    Wa=-2*(p*M+a*C)
    U=p*determinant/(C*W)
    Ua=(pa*determinant+p*determinant_a)/(C*W)-U*(Ca/C+Wa/W)
    mass=eps*(uj*X/C+U-p*k/(wj*wj*C))
    gg=2*U-uj
    rt=mu.sqrt()
    aa0=rt.recip()/32
    h=eps*gg+mup/(2*mu)
    F=determinant-k*W/(wj*wj)
    potential=-(wj*wj)*(2*k*W/(wj*wj)+3*F)/(C*W*rt*2)
    qi=W.sqrt()/((-C)*wj)
    ell=rt*(Wa/W)*(Wa/W)*qi*qi/8
    # Zeroth-slot root coefficients are enclosed by this whole root-containing
    # tube. No identity between their value at different times is assumed.
    f0=-2*aa0/3
    d1=aa0*(4*eps*gg+1.5*mup/mu)
    m0=eps*(uj*X/C+U)
    ma0=eps*(uj*(Xa/C-X*Ca/(C*C))+Ua)
    f1=2*(m0*f0-d1)
    f1a=2*(ma0*f0-8*eps*aa0*Ua)
    root_rt=Ball.endpoints(0.,np.nextafter(math.sqrt(interval[1]),np.inf))
    b=eps*((-M/C).a[0]-root_rt*rt.a[0]*qi.a[0])
    # a''/2 is purely metric. mu[2] already means mu''/2.
    a2=aa0.a[0]*((kap[1]/kap[0])*(kap[1]/kap[0])*(3/8)-kap[2]/(2*kap[0]))
    G=2*(a2+4*(aa0*h).a[1]+4*(aa0*h*h).a[0]-potential.a[0]
         -(time*ell).a[0]-f0.a[0]*mass.a[1]-b*f1a.a[0]-mass.a[0]*f1.a[0])
    return G,b,mass.a[0],f1.a[0],f1a.a[0]

def endpoint_difference(point,Z,side,ids,N,cs,radius,z):
    eps=1-2*side
    old=root_only(point,side)
    root=bp(point["root"])
    trace=trace_coefficients(Z,root)
    i,cf=trace
    mat=[angular_matrix(f,l,ids,cs,N,radius) for l,f in enumerate(cf)]
    raw=eval_jets(i,Z,mat,J(0.,1.),root,eps,side)
    moving=eval_jets(i,Z,mat,J(0.,1.),root+Ball(0.,SHIFT[side]+1e-14),eps,side)
    def field(l,k):
        # R607 uses the literal R497 Scalar (new c=0); R516 has |old c|<CWIDTH.
        const=CWIDTH if (l,k)==(0,0) else 0.
        change=band(z,k,l)+(SHIFT[side]+1e-14)*high(moving[l][k].a[1])+const
        return Pair(T([raw[l][k].a[0]+(Ball(0.,CWIDTH) if (l,k)==(0,0) else 0.)]),
                    T([Ball(0.,change*UP+1e-125)]))
    v,p,q=field(0,0),field(0,1),field(0,2)
    a,pa,aa=field(1,0),field(1,1),field(2,0)
    def metric(name,j):
        return Pair(T([bp(old[name][j])]),T([bp(point["deltaKap" if name=="kap" else "deltaU"][j])]))
    u=metric("u",0)
    mu,mup=metric("kap",0),metric("kap",1)
    wold=bp(old["w"][0])
    dw=high(wold)*point["dlogW"]*(1+2*point["dlogW"])+1e-17
    w=Pair(T([wold]),T([Ball(0.,dw)]))
    W=2*v-(p*p+a*a)/(w*w)
    C=(aa+u*p)/(w*w)-1
    M=(pa-u*a)/(w*w)
    X=(q-u*p)/(w*w)-1
    U=p*(X*C-M*M)/(C*W)
    gg=2*U-u
    m=eps*(u*X/C+U)
    a0=sqrt_p(mu).recip()/32
    f0=-2*a0/3
    f1=2*(m*f0-a0*(4*eps*gg+1.5*mup/mu))
    return f0.b.a[0],f1.b.a[0]

def measure(root,notes,N):
    out=root/"incoming-body";out.mkdir(exist_ok=True)
    subprocess.run(["node","--input-type=module","-e",METRIC_SOURCE,str(notes),str(out/"metric.json")],check=True)
    rays=json.loads((out/"metric.json").read_text())
    perturbation_path=one(root,"root-jets.json")
    perturbation=json.loads(perturbation_path.read_text())
    Z=Scalar(one(root,"meta.json"),one(root,"jets.bin"))
    cs=root_table(N);reports=[]
    for side in (0,1):
        point=rays["point"][side][0]
        core=rays["core"][side]
        z=bounds(perturbation[side],0.,T0+1e-14)
        root0=bp(point["root"])
        trace=trace_coefficients(Z,root0)
        if core[-1]["t"][1]<T0:
            raise ValueError("metric core coverage")
        tube=np.nextafter(np.pi/N+7.53*4*T0+1e-14,np.inf)
        start=np.nextafter(np.pi/N+1e-14,np.inf)
        caps=np.zeros(8)
        for j in range(0,N,128):
            ids=np.arange(j,min(j+128,N))
            G,b,m,f1,f1a=full_source(core,point,Z,side,ids,N,cs,tube,z,(0.,T0))
            G0=projected(root_only(point,side),trace,Z,side,ids,N,cs,start,(0.,0.))[0]
            mm,bb=high(m),high(b)
            if bb>=4 or mm*T0>=.5:
                raise ArithmeticError("incoming characteristic tube")
            e=(high(G-G0)+mm*T0/(1-mm*T0)*high(G))*math.sqrt(T0)
            df0,df1=endpoint_difference(point,Z,side,ids,N,cs,start,z)
            caps=np.maximum(caps,[e,mm,bb,high(G),high(df0),high(df1),high(f1),high(f1a)])
        e,mm,bb,gs,df0,df1,f1,f1a=map(float,caps*UP+1e-124)
        report=dict(side=side,angles=N,core=T0,
                    initialBVersusOldSqrtT0G0=e,
                    trueMass=mm,trueSpeed=bb,trueSource=gs,
                    rootF0Difference=df0,rootF1Difference=df1,
                    rootF1Bound=f1,rootF1ThetaBound=f1a,
                    rootLengthChange=SHIFT[side]+2e-14,
                    singularInitialChange=df0/T0**1.5+df1/math.sqrt(T0),
                    scope="uniform whole-angle incoming root data; no body or complete matching claim")
        reports.append(report)
        print("R607_TRUE_INCOMING_BODY",json.dumps(report),flush=True)
    report=dict(reports=reports,newScalarConstant=0.,oldScalarConstantAbs=CWIDTH,rootJetsSha256=hashlib.sha256(perturbation_path.read_bytes()).hexdigest(),
                rootGeometrySha256=hashlib.sha256((out/"metric.json").read_bytes()).hexdigest())
    (out/"report.json").write_text(json.dumps(report,indent=2)+"\n")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("input",type=Path)
    parser.add_argument("notes",type=Path)
    parser.add_argument("--angles",type=int,default=8192)
    args=parser.parse_args()
    measure(args.input,args.notes,args.angles)
