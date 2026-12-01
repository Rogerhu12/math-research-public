#!/usr/bin/env python3
"""Directed signed volumes of the archived Run163 F3 torus; exact elimination of v.
Independent postprocessor. numpy reads original arrays; python-flint 0.9.0 provides Arb.
Each --part i/N covers its listed full longitudinal panels at both declared phases.
Use 'combine' to union disjoint partitions and sum the interval endpoints exactly.
"""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import numpy as np
import flint
from flint import arb, acb, arb_mat, ctx

SOURCE = {"scripts/run163_periodic_torus/run163_torus_geometry.py":{"bytes":15794,"sha256":"ca9d474c9811e450ba445c68ef11579f38adcadaacff386a0a72166a7480b09a"},"scripts/run163_periodic_torus/run163_torus_solver.py":{"bytes":16411,"sha256":"35489d7fe9fb0d3e8f36153d340835bfca2d1af4c8b777d53c8332c3086ca02c"},"scripts/run163_periodic_torus/run163_torus_audit.py":{"bytes":26874,"sha256":"04c4773dba99a1738a5ecfd2b79fb9d131bb2314c7a94e0fef5ba1dd31f94dca"},"computations/run163-periodic-torus-joint-frozen-metric.md":{"bytes":16780,"sha256":"b6ec423ea61c07a141ef0db7f8f7009293522358684ac4cab1b9dc31b8980d7e"},"computations/run163-periodic-torus-parameters.json":{"bytes":13487,"sha256":"36872980c0ae043d5f2a52f13b80812a761fee3671ed3492f95541a72a9dfd68"},"scripts/run158_spindle_cores/run158_spindle_geometry.py":{"bytes":23003,"sha256":"ef57246d599a3d268fd21537b04c68ec1968d57bdcc209e5f061e5cbf03f2739"},"scripts/run158_spindle_cores/run158_spindle_solver.py":{"bytes":23548,"sha256":"185bd23d96919fcb20179b54f0b7d660c6f34f1663169a7ecddafab7a1c0a3e7"},"computations/run163-periodic-torus-request.json":{"bytes":22024,"sha256":"1ddd4f7286019ea69e98682d452e940407d9bd5a2420939fbf1425937b29e5ef"}}
KEYS = ("knots","P","d","dd","heading","physical_constants")
N0, NF, NT, NV = 80,176,8,256
ECC = Q.from_float(1.e-4)
RHO = Q.from_float(.23)
B = Q(1,256)

def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for part in iter(lambda:f.read(1<<20),b""):h.update(part)
    return h.hexdigest()
def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)
def sha_json(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
def exact(x):return Q.from_float(float(x))
def ball(x):
    x=Q(x)
    return arb(x.numerator)/x.denominator
def hull(x,y):return x.union(y)
def bounds(x):return [str(x.lower().fmpq()),str(x.upper().fmpq())]
def write(path,obj):
    dest=Path(path);dest.parent.mkdir(parents=True,exist_ok=True)
    tmp=dest.with_suffix(dest.suffix+".tmp")
    tmp.write_text(canonical(obj)+"\n");tmp.replace(dest)
def require(ok,why):
    if not ok:raise ValueError(why)

def read_state(file,wanted,vhash,count,seed):
    with np.load(file,allow_pickle=False) as data:
        x=data["x"].copy();md=json.loads(str(data["meta"]))
        p={k:data["r163_"+k].copy() for k in KEYS}
    h=hashlib.sha256()
    for k in KEYS:
        a=np.asarray(p[k],dtype="<f8")
        h.update(k.encode()+b"\0"+str(a.shape).encode()+b"\0");h.update(a.tobytes(order="C"))
        require(np.all(np.isfinite(a)),"Nonfinite physical bank "+k)
    require(md["run163_original_primitive_sha256"]==h.hexdigest() and
            md["x_sha256"]==hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest()
            and md["frozen_metric_hash"]==vhash and md["seed"]==seed and
            md["stage"]==wanted and md["declared_steps"]==md["completed_steps"]==count and
            md["status"]=="complete" and md["source_identity"]==SOURCE and
            np.all(np.isfinite(x)),"Unbound or incomplete original "+wanted)
    return x,p,md
def read_binding(a):
    binding=json.loads(Path(a.binding).read_text())
    for key in ("source_commit","original_root_run","archive_run","archive_id","archive_sha256"):
        require(binding.get(key),"Missing external raw provenance "+key)
    for key in ("frozen_npz","f3_npz","frozen_json"):
        require(digest(getattr(a,key))==binding[key+"_sha256"],"Actual original member digest mismatch: "+key)
    desc=json.loads(Path(a.frozen_json).read_text())
    h=desc["sha256"];seed=desc["chosen_seed"]
    require(h==sha_json(desc["descriptor"]),"Frozen descriptor digest mismatch")
    x0,p0,m0=read_state(a.frozen_npz,"D3",h,160,seed)
    x,p,m=read_state(a.f3_npz,"F3",h,224,seed)
    off=N0*N0*3
    require(x0.shape==(off+5*80*80*3,) and x.shape==(off+NT*NF*NF*3,) and
            x[:off].tobytes()==x0[:off].tobytes() and
            m["manifest_hash"]==m0["manifest_hash"]==desc["manifest_hash"] and
            desc["descriptor"]["coeff_hex"]==[float(c).hex() for c in x[:off]] and
            desc["descriptor"]["actual_original_primitive_sha256"]==m["run163_original_primitive_sha256"] and
            m["run163_original_primitive_sha256"]==m0["run163_original_primitive_sha256"] and
            all(np.array_equal(p[key],p0[key]) for key in KEYS),"The two original states do not share their full frozen field")
    k=p["knots"];n=len(k)
    require(k.ndim==1 and k[0]==0 and k[-1]==1 and np.all(np.diff(k)>0) and
            p["heading"].shape==(n,3) and all(p[j].shape==(n,3,3) for j in ("P","d","dd"))
            and p["physical_constants"].shape==(2,) and 0<p["physical_constants"][0]<1,"Invalid archived bank")
    return binding,x[:off].reshape(N0,N0,3),x[off:].reshape(NT,NF,NF,3),p

def turn(x,j):
    a,b,c=x
    return ((a,b,c),(-b,a,-c),(-a,-b,c),(b,-a,-c))[j%4]
def add(x,y):return [u+v for u,v in zip(x,y)]
def sub(x,y):return [u-v for u,v in zip(x,y)]
def mul(k,x):return [k*z for z in x]
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def dot(x,y):return sum((a*b for a,b in zip(x,y)),arb(0))
def casteljau(rows,x):
    while len(rows)>1:rows=[add(mul(1-x,a),mul(x,b)) for a,b in zip(rows,rows[1:])]
    return rows[0]
def coeff_matrix(seq):
    return arb_mat([[ball(exact(c)) for c in row] for row in seq.reshape(seq.shape[0],-1)])
def build_moving(t,coeff):
    if not t:return None
    u=2*t-1;T=[Q(1),u]
    for _ in range(2,NT):T.append(2*u*T[-1]-T[-2])
    return sum((coeff_matrix(a)*ball(t*b) for a,b in zip(coeff,T) if b),arb_mat(NF,NF*3))
def support(i):
    lev=max(3,i.bit_length());g=1<<lev
    if lev==3:return g,i
    s=i-g//2
    return g,2*int(format(s,"0%db"%(lev-1))[::-1],2)+1
def exact_bs(z):
    a=abs(z);s=1 if z>0 else -1
    if a<1:return Q(2,3)-a*a+a**3/2,(-2*a+3*a*a/2)*s
    if a<2:return (2-a)**3/6,-(2-a)**2*s/2
    return Q(0),Q(0)
def vbs(i,u):
    g,j=support(i);z=(u*g-j+g//2)%g-g//2
    c,d=exact_bs(z);return c,d*g/NV
@lru_cache(None)
def transverse(p):
    rows=[]
    for i in range(NF):
        a,da=vbs(i,Q(p,NV));b,db=vbs(i,Q(p+1,NV))
        c=[a,da,3*(b-a)-2*da-db,2*(a-b)+da+db]
        if any(c):rows.append((i,[ball(z) for z in c]))
    return rows
def clipped(x,lo,hi):
    if x<lo or x>hi:return None
    return hull(max(x.lower(),arb(lo).lower()),min(x.upper(),arb(hi).upper()))
def bs_ball(x):
    vals=[];ders=[]
    if not (x>=-2 and x<=2):vals.append(arb(0));ders.append(arb(0))
    for lo,hi,sg,inner in ((-2,-1,-1,False),(-1,0,-1,True),(0,1,1,True),(1,2,1,False)):
        y=clipped(x,lo,hi)
        if y is None:continue
        z=sg*y
        if inner:
            vals.append(arb(2)/3-z*z+z**3/2);ders.append(sg*(-2*z+3*z*z/2))
        else:
            vals.append((2-z)**3/6);ders.append(-sg*(2-z)**2/2)
    def merge(v):
        e=v[0]
        for y in v[1:]:e=hull(e,y)
        return e
    return merge(vals),merge(ders)
def bs_rows(X,dX,n):
    rows=[[],[]]
    for i in range(n):
        g,j=support(i);y=arb(0);dy=arb(0)
        for k in (-1,0,1):
            z=g*X-j-k*g
            if z>2 or z< -2:continue
            f,df=bs_ball(z);y+=f;dy+=df*g*dX
        rows[0].append(y);rows[1].append(dy)
    return arb_mat(rows)
def warp(u,t):
    p=arb.pi();w=(4*u-ball(t)/2)*p;s=w.sin();c=w.cos();b=ball(B)
    den=(b+(1-b)*s**2)
    den=den.intersection(hull(b,arb(1)))
    X=u+(((1-b)*s*c)/den).atan()/(8*p)
    dX=(1+b/(b*b+(1-b*b)*s**2).intersection(hull(b*b,arb(1))))/2
    return X,dX
def raw_rows(u,t,n):return bs_rows(*warp(u,t),n)

class Phase:
    def __init__(self,t,p,fixed,moving):
        self.t=t;self.p=arb.pi(); self.tensors=[]
        for n,tt,X in ((N0,Q(0),fixed),(NF,t,moving)):
            if X is None:continue
            anchors=[]
            for j in range(4):
                row=raw_rows(ball(Q(j,4)),tt,n)*X
                pair=[]
                for v in (Q(0),Q(1,2)):
                    vv=[ball(vbs(i,v)[0]) for i in range(n)]
                    pair.append([sum((vv[k]*row[0,3*k+l] for k in range(n)),arb(0))
                                 for l in range(3)])
                anchors.append((mul(arb(1)/2,add(*pair)),mul(arb(1)/2,sub(*pair))))
            self.tensors.append((n,tt,X,anchors))
        self.A,self.K=[ball(exact(k)) for k in p["physical_constants"]]
        self.knots=[exact(x) for x in p["knots"]]
        angle=ball(t)*self.p
        mix=[arb(1)/2,ball(ECC)*angle.cos()/2,-ball(ECC)*angle.sin()/2]
        data=[]
        for i in range(len(self.knots)):
            d=[]
            for l,key in enumerate(("P","d","dd")):
                d.append([sum((mix[h]*ball(exact(p[key][i,h,j])) for h in range(3)),arb(0))
                          for j in range(3)]+[ball(exact(p["heading"][i,l]))])
            data.append(d)
        self.panels=[]
        for i in range(len(self.knots)-1):
            h=ball(self.knots[i+1]-self.knots[i])
            a,da,dda=data[i];b,db,ddb=data[i+1]
            bpol=[a,add(a,mul(h/5,da)),add(add(a,mul(2*h/5,da)),mul(h*h/20,dda)),
                  add(sub(b,mul(2*h/5,db)),mul(h*h/20,ddb)),sub(b,mul(h/5,db)),b]
            dpol=[mul(5/h,sub(y,x)) for x,y in zip(bpol,bpol[1:])]
            self.panels.append((bpol,dpol))
        end=data[-1][0][:3]
        self.offset=[[arb(0)]*3]
        for i in range(3):self.offset.append(add(self.offset[-1],turn(end,i)))
    def partition(self,n):
        breaks={Q(0),Q(1)}
        for j in range(-1,5):
            for z in self.knots:
                x=(j+z+self.t/2)/4
                if 0<x<1:breaks.add(x)
        nodes=sorted(breaks)
        return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for a,b in zip(nodes,nodes[1:]) for i in range(n)]
    def world(self,lo,hi):
        # This interval was split at every developed Hermite knot and deck.
        p=self.p;u=hull(ball(lo),ball(hi));m=(lo+hi)/2
        wmid=4*m-self.t/2; j=wmid.numerator//wmid.denominator
        i=bisect_right(self.knots,wmid-j)-1
        a=self.knots[i];b=self.knots[i+1]
        xl=(4*lo-self.t/2-j-a)/(b-a);xr=(4*hi-self.t/2-j-a)/(b-a)
        require(0<=xl<=xr<=1,"Longitudinal cell crosses an unsplit Hermite seam")
        X=hull(ball(xl),ball(xr))
        cv,cd=[casteljau(P,X) for P in self.panels[i]]
        G=add(self.offset[j%4],turn(cv[:3],j));Gu=mul(4,turn(cd[:3],j))
        alpha=(cv[3]+arb(j)/2)*p; alphau=4*p*cd[3]
        w=(4*u-ball(self.t)/2)*p; sw=w.sin();cw=w.cos()
        H=self.A*cw;Hu=-4*p*self.A*sw
        vmin=1-self.A*self.A
        V=(vmin+self.A*self.A*sw**2).intersection(hull(vmin,arb(1))).sqrt()
        Vu=-H*Hu/V
        e=[alpha.cos(),alpha.sin(),arb(0)];L=[-e[1],e[0],arb(0)];Z=[arb(0),arb(0),arb(1)]
        Lu=mul(-alphau,e);N=add(mul(-H,e),mul(V,Z))
        Nu=add(add(mul(-Hu,e),mul(-H*alphau,L)),mul(Vu,Z))
        bb=ball(B);psi=-self.K*(self.A*sw/bb).asinh()/2
        dmin=bb*bb
        den=(dmin+(self.A*sw)**2).intersection(hull(dmin,dmin+self.A*self.A)).sqrt()
        pu=-2*p*self.K*H/den
        c,s=psi.cos(),psi.sin()
        ac=mul(ball(RHO),add(mul(c,L),mul(s,N)))
        ass=mul(ball(RHO),add(mul(-s,L),mul(c,N)))
        acu=add(mul(ball(RHO),add(mul(c,Lu),mul(s,Nu))),mul(pu,ass))
        asu=sub(mul(ball(RHO),add(mul(-s,Lu),mul(c,Nu))),mul(pu,ac))
        center=[G,Gu];cos=[ac,acu];sin=[ass,asu]
        spline=[[ [arb(0),arb(0),arb(0)] for _ in range(NF)] for _ in range(2)]
        th=2*p*u; q=th+ball(ECC)*(4*th).sin()/4
        qu=2*p*(1+ball(ECC)*(4*th).cos())
        for n,tt,tensor,anchors in self.tensors:
            raw=raw_rows(u,tt,n)*tensor
            for l in range(2):
                for k in range(n):
                    spline[l][k]=add(spline[l][k],[raw[l,3*k+d] for d in range(3)])
            for k,(mean,diff) in enumerate(anchors):
                z=q-p*k/2
                cards=[(1+2*z.cos()+(2*z).cos())/4,
                       -qu*(z.sin()+(2*z).sin())/2]
                for l in range(2):
                    center[l]=sub(center[l],mul(cards[l],mean))
                    cos[l]=sub(cos[l],mul(cards[l],diff))
        # A phase-only translation (the exact phase origin) integrates to zero
        # on a closed torus. It has deliberately not been numerically subtracted.
        return center,cos,sin,spline

@lru_cache(None)
def moments():
    h=2*arb.pi()/NV
    J=acb(0,1)
    phi=[[(i,0,acb(1))] for i in range(4)]+[[(0,1,acb(1)/2),(0,-1,acb(1)/2)],
         [(0,1,-J/2),(0,-1,J/2)]]
    def differentiated(P):
        out=[]
        for power,freq,a in P:
            if power:out.append((power-1,freq,a*power))
            if freq:out.append((power,freq,a*J*(h*freq)))
        return out
    @lru_cache(None)
    def M(k,m):
        if not m:return acb(arb(1)/(k+1))
        z=acb(0,h*m)
        if not k:return (z.exp()-1)/z
        return (z.exp()-k*M(k-1,m))/z
    def triple(A,B,C):
        val=acb(0)
        for i,n,x in A:
            for j,m,y in B:
                for k,l,z in C:val+=x*y*z*M(i+j+k,n+m+l)
        return val.real
    result=[]
    for i in range(6):
        for k in range(i+1,6):
            row=[triple(phi[i],phi[j],differentiated(phi[k]))-
                 triple(phi[k],phi[j],differentiated(phi[i])) for j in range(6)]
            result.append((i,k,row))
    return result

@lru_cache(None)
def offset_angle(j):
    a=2*arb.pi()*j/NV
    return a.cos(),a.sin()
def full_density(world):
    center,c,s,spline=world
    out=arb(0)
    for j in range(NV):
        phasec,phases=offset_angle(j)
        basis=[]
        for l in range(2):
            poly=[[arb(0),arb(0),arb(0)] for _ in range(4)]
            poly[0]=center[l][:]
            for index,shape in transverse(j):
                value=spline[l][index]
                for i,b in enumerate(shape):
                    poly[i]=add(poly[i],mul(b,value))
            basis.append(poly+[add(mul(phasec,c[l]),mul(phases,s[l])),
                               add(mul(-phases,c[l]),mul(phasec,s[l]))])
        a,du=basis
        for i,k,M in moments():
            v=cross(a[k],a[i])
            for b,dm in zip(M,du):
                out+=b*dot(dm,v)
    return out/3

def calc(args):
    require(args.bits>=96 and args.subdivisions>=1,"Invalid precision or longitudinal budget")
    ctx.prec=args.bits
    binding,f,T,p=read_binding(args)
    times=[Q(z) for z in args.times]
    require(len(times)==2 and 0<=times[0]<times[1]<=1,"Expected two ordered original phases")
    j,jobs=map(int,args.part.split("/"))
    require(0<=j<jobs,"Invalid zero-based partition number")
    fixed=coeff_matrix(f)
    task={"binding":binding,"binding_sha256":digest(args.binding),"times":[str(t) for t in times],
          "bits":args.bits,"subdivisions_per_actual_hermite_span":args.subdivisions,"parts":jobs,
          "v_panels_per_cell":NV,"python_flint_version":flint.__version__,"script_sha256":digest(__file__)}
    identity=sha_json(task);directory=Path(args.out);directory.mkdir(parents=True,exist_ok=True)
    header=directory/"identity.json";data={"job":j,"task":task,"id":identity}
    if header.exists():require(json.loads(header.read_text())==data,"Resume binding changed")
    else:write(header,data)
    rows=[]
    for phase,t in enumerate(times):
        state=Phase(t,p,fixed,build_moving(t,T));cells=state.partition(args.subdivisions)
        low=high=Q(0);indexes=range(j,len(cells),jobs)
        for n in indexes:
            lo,hi=cells[n];file=directory/("p%d-cell-%07d.json"%(phase,n))
            expected={"id":identity,"phase":phase,"cell":n,"lo":str(lo),"hi":str(hi)}
            if file.exists():
                got=json.loads(file.read_text())
                require(all(got.get(k)==v for k,v in expected.items()),"Stored longitudinal cell changed")
            else:
                D=full_density(state.world(lo,hi))*ball(hi-lo)
                require(D.is_finite(),"Nonfinite ball; record failure and refine this budget")
                got={**expected,"enclosed_integral":bounds(D)}
                write(file,got)
            a,b=map(Q,got["enclosed_integral"]);require(a<=b,"Reversed bounds")
            low+=a;high+=b
        rows.append({"phase":phase,"total_cells":len(cells),"completed_cells":len(indexes),
                     "signed_volume_subsum":[str(low),str(high)]})
    write(directory/"part.json",{**data,"rows":rows})
def combine(args):
    files=[Path(x) for x in args.parts]
    parts=[json.loads(x.read_text()) for x in files]
    require(parts,"No complete original partitions")
    task=parts[0]["task"];d=sha_json(task);n=task["parts"]
    require(len(parts)==n and {p["job"] for p in parts}==set(range(n)) and
            all(p["id"]==d and p["task"]==task for p in parts),"Incomplete or mixed part set")
    volumes=[];absolute=[]
    for t in range(2):
        total=parts[0]["rows"][t]["total_cells"]
        lo=hi=Q(0);spans={}
        for p,path in zip(parts,files):
            row=p["rows"][t];ind=range(p["job"],total,n)
            require(row["phase"]==t and row["total_cells"]==total and row["completed_cells"]==len(ind),"Incorrect partition coverage")
            first=last=Q(0)
            for idx in ind:
                rec=json.loads((path.parent/("p%d-cell-%07d.json"%(t,idx))).read_text())
                require(rec["id"]==d and rec["phase"]==t and rec["cell"]==idx,"Returned original cell mismatch")
                a,b=map(Q,rec["enclosed_integral"]);require(a<=b,"Invalid original cell bounds")
                spans[idx]=(Q(rec["lo"]),Q(rec["hi"]))
                first+=a;last+=b
            require([first,last]==list(map(Q,row["signed_volume_subsum"])),"Partition sum mismatch")
            lo+=first;hi+=last
        previous=Q(0)
        for idx in range(total):
            l,r=spans[idx];require(l==previous and r>l,"Original integration spans have a gap or overlap");previous=r
        require(previous==1,"Longitudinal material circle not fully covered")
        volumes.append([str(lo),str(hi)])
        absolute.append((max(Q(0),lo,-hi),max(abs(lo),abs(hi))))
    gap=max(Q(0),absolute[0][0]-absolute[1][1],absolute[1][0]-absolute[0][1])
    write(args.out,{"id":d,"task":task,"verified_original_part_files":[{"name":str(p),"sha256":digest(p)} for p in files],
          "signed_continuum_volume_enclosures":volumes,"absolute_volume_enclosures":[list(map(str,a)) for a in absolute],
          "certified_absolute_volume_difference_lower":str(gap),"volume_intervals_disjoint":gap>0,
          "noncongruence_if_both_actual_surfaces_are_embedded":gap>0,
          "embedding_or_reach_certified_here":False,"scientific_budget_changed":False,"topic_completion_claimed":False})
def main():
    cli=argparse.ArgumentParser();cmd=cli.add_subparsers(dest="command",required=True)
    a=cmd.add_parser("integrate")
    for name in ("binding","frozen-npz","f3-npz","frozen-json","out"):a.add_argument("--"+name,required=True)
    a.add_argument("--times",nargs=2,required=True);a.add_argument("--bits",type=int,required=True)
    a.add_argument("--subdivisions",type=int,required=True);a.add_argument("--part",required=True)
    b=cmd.add_parser("combine");b.add_argument("--parts",nargs="+",required=True);b.add_argument("--out",required=True)
    args=cli.parse_args();(calc if args.command=="integrate" else combine)(args)
if __name__=="__main__":main()
