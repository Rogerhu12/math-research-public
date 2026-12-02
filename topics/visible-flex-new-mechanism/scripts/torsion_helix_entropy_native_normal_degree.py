"""Certify the addressed native material mesh as a degree-one normal chart of the smooth entropy torus."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np

from torsion_helix_true_regular_ruling_frontier import Faces
from torsion_helix_true_local_skin_graph import lower_sqrt, upper_sqrt


HASH = {
    "graft": "8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8",
    "regular": "4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce",
    "finite": "b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f",
    "native_return": "c68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134",
    "native": "63fb66a6ddd80c87c0278410c06f50479080c3b4a83658ce23691d270733a805",
}
ZERO = (Q(0),)*3


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def raw(a):
    return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def atomic(path, data):
    tmp = path.with_suffix(".new")
    tmp.write_text(json.dumps(data,sort_keys=True,separators=(",",":"))+"\n")
    tmp.replace(path)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def dy(x):
    return Q.from_float(float(x))


def lo(q):
    return Q((q*(1<<48))//1,1<<48)


def up(q):
    return -lo(-q)


def integer_points(p,center):
    arr=[[dy(v) for v in row] for row in list(p)+[center]]
    D=max(v.denominator for row in arr for v in row)
    rows=[tuple(v.numerator*(D//v.denominator) for v in row) for row in arr]
    return rows[:-1],rows[-1],D


def topology(f,n):
    star=[{} for _ in range(n)]
    for tri in f:
        if len(set(tri))!=3 or min(tri)<0 or max(tri)>=n:
            raise ValueError("invalid indexed triangle")
        for a,b,c in (tri,(tri[1],tri[2],tri[0]),(tri[2],tri[0],tri[1])):
            if b in star[a]:raise ValueError("unpaired oriented edge")
            star[a][b]=c
    for link in star:
        if len(link)<3 or set(link)!=set(link.values()):
            raise ValueError("open or disconnected vertex link")
        b=next(iter(link));seen=set()
        while b not in seen:seen.add(b);b=link[b]
        if len(seen)!=len(link):raise ValueError("a vertex has more than one link")
    reach={0};stack=[0]
    while stack:
        v=stack.pop()
        unseen=set(star[v])-reach;reach.update(unseen);stack.extend(unseen)
    if len(reach)!=n or n-sum(map(len,star))//2+len(f)!=0:
        raise ValueError("input is not a connected orientable closed torus")


def winding(P,c,f):
    for seed in range(1,41):
        d=(1,1+seed,2*seed*seed+1);total=0;hits=0;ambiguous=False
        for i,j,k in f:
            a,b,e=P[i],P[j],P[k]
            u=sub(b,a);v=sub(e,a);ca=sub(c,a);dxv=cross(d,v)
            den=dot(u,dxv)
            if not den:
                if not dot(ca,cross(u,v)):
                    ambiguous=True;break
                continue
            sgn=1 if den>0 else -1;w=cross(ca,u)
            t=sgn*dot(v,w);b1=sgn*dot(ca,dxv);b2=sgn*dot(d,w)
            b0=abs(den)-b1-b2
            if min(b0,b1,b2)<0 or t<0:continue
            if t==0:raise ArithmeticError("reference center lies on the input surface")
            if min(b0,b1,b2)==0:ambiguous=True;break
            total-=sgn;hits+=1
        if not ambiguous:return dict(ray=list(d),signed_winding=total,face_hits=hits)
    raise ArithmeticError("all supplied rational rays are nongeneric")


class Oracle:
    def __init__(self,sites,weights,tets,p,n,P,den,rad):
        self.faces=Faces(sites,weights,tets);self.p=p;self.n=n;self.P=P;self.den=den
        self.cache={};self.sigma={};self.rad=rad;self.fallbacks=0
        self.star=[defaultdict(list) for _ in sites]
        for g,(ss,_,_,_,_,_) in enumerate(self.faces.proposers):
            for j,s in enumerate(ss):
                for i in s:self.star[i][g].append(j)

    def propose(self,j):
        x=self.p[j];n=self.n[j];F=self.faces
        r0,r1=self.rad
        dual=x[None,:]+np.array([r0,(r0+r1)/2,r1])[:,None]*n[None,:]
        powers=dual@F.cf.T-F.df
        sites=np.unique(np.argpartition(powers,-5,axis=1)[:,-5:])
        found=[]
        for g,(ss,baseid,base,V,op,bias) in enumerate(F.proposers):
            ids=np.array(sorted({j for i in sites for j in self.star[int(i)].get(g,())}),int)
            if not len(ids):continue
            tt=2*op[ids]@x+bias[ids]
            score=1-tt.sum(axis=1)
            if tt.shape[1]:score=np.minimum(score,tt.min(axis=1))
            ok=score> -2.e-7
            ids=ids[ok];tt=tt[ok]
            if not len(ids):continue
            a=2*x-base[ids]-np.einsum('ni,nij->nj',tt,V[ids])
            loss=np.maximum(-score[ok],0)
            for i in np.unique(baseid[ids]):
                group=np.flatnonzero(baseid[ids]==i);nb=F.nb[i]
                z=a[group]@(F.cf[nb]-F.cf[i]).T-(F.df[nb]-F.df[i])
                loss[group]+=np.maximum(np.max(z,axis=1),0)
            found.extend((float(loss[t]),ss[ids[t]]) for t in np.argsort(loss,kind="stable")[:4])
        return [s for _,s in sorted(found)]

    def at(self,j):
        if j in self.cache:return self.cache[j]
        x=tuple(Q(v,self.den) for v in self.P[j]);v=ZERO
        for attempt in range(2):
            seeds=self.propose(j) if not attempt else self.faces.propose(self.p[j],36)
            if attempt:self.fallbacks+=1
            for s in dict.fromkeys(seeds):
                hit=self.faces.interval(s,x,v,Q(0),Q(1))
                if hit is not None:
                    # Zero direction gives the KKT value and full world gradient at x.
                    val=hit[2][0];grad=hit[3]
                    self.cache[j]=(val,grad);self.sigma[j]=list(s);return val,grad
        self.cache[j]=None
        return None


class Check:
    def __init__(self,P,f,D,oracle,delta,rho):
        self.P=P;self.f=f;self.D=D;self.oracle=oracle;self.delta=delta;self.rho=rho
        self.egrad=upper_sqrt(8*delta,66)
    def face(self,i,anchors):
        ids=self.f[i];P=self.P;D=self.D
        p,q,r=[P[j] for j in ids]
        e1,e2=sub(q,p),sub(r,p);n=cross(e1,e2)
        n2=dot(n,n)
        if not n2:raise ArithmeticError("collapsed physical triangle")
        n_up=upper_sqrt(Q(n2),70)
        edges=(e1,e2,sub(q,r))
        dsq=Q(max(dot(e,e) for e in edges),D*D)
        er=Q(0);m=None
        for j,k in zip(ids,anchors):
            evaluated=self.oracle.at(k)
            if evaluated is None:return None
            val,grad=evaluated;hi=tuple(Q(v,D) for v in sub(P[j],P[k]))
            h2=dot(hi,hi)
            er=max(er,abs(val+dot(grad,hi))+h2+self.delta)
            ng=dot(n,grad)
            if ng<=0:return None
            tilt=ng/n_up-2*upper_sqrt(h2,54)-self.egrad
            m=tilt if m is None else min(tilt,m)
        E=er+dsq/3;g=m-2*upper_sqrt(dsq/3,54)
        disc=g*g-4*E
        if g<=0 or disc<=0:return None
        foot=lower_sqrt(disc,58)
        radius=2*E/(g+foot)
        recorded_radius,recorded_foot=up(radius),lo(foot)
        if recorded_foot<=0 or recorded_radius>=self.rho:return None
        return recorded_radius,recorded_foot


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in HASH:ap.add_argument("--"+k.replace("_","-"),dest=k,required=True)
    ap.add_argument("--output",required=True);ap.add_argument("--budget",type=int,default=96)
    ap.add_argument("--group-size",default="1/25");ap.add_argument("--resume");ap.add_argument("--resume-sha")
    ap.add_argument("--wall-seconds",type=int,default=240)
    o=ap.parse_args();beg=time.perf_counter_ns()
    if not 0<=o.budget<=100000 or not 1<=o.wall_seconds<=1200 or bool(o.resume)!=bool(o.resume_sha):
        raise ValueError("invalid certificate/resume budget")
    for k,d in HASH.items():
        if sha(getattr(o,k))!=d:raise ValueError("mismatched input: "+k)
    gr=json.loads(Path(o.graft).read_text());na=json.loads(Path(o.native_return).read_text())
    obj=gr["whole_entropic_analytic_skin"];reg=gr["new_weight_regular_geometry"]
    if not obj["entropic_analytic_closed_torus_proved"] or reg["state_sha256"]!=HASH["regular"]:
        raise ValueError("missing actual smooth geometry")
    if na["native_cartesian_torus"]["archive_sha256"]!=HASH["native"]:
        raise ValueError("mismatched original material mesh")
    delta=Q(obj["softening_value_error_upper"]);rho=Q(obj["entire_analytic_entropy_skin_reach_lower"]["exact"])
    with np.load(o.regular,allow_pickle=False) as z:
        q=z["squared_radii"];t=z["tetrahedra"]
        if (str(z["finite_parent_sha256"])!=HASH["finite"] or raw(q)!=reg["new_weight_blob"] or
                raw(t)!=reg["tetrahedra_blob"]):
            raise ValueError("updated corrected lifts differ from the certified regular complex")
    with np.load(o.finite,allow_pickle=False) as z:c=z["centers"]
    with np.load(o.native,allow_pickle=False) as z:
        xyz=z["p"];norm=z["n"];f=[tuple(map(int,k)) for k in z["f"]]
        if json.loads(str(z["source_hashes"]))!=na["source_hashes"]:raise ValueError("native parents differ")
    site=int(np.argmax(q))
    if dy(q[site])<=rho**2:raise ArithmeticError("selected site ball is too small for the avoiding homotopy")
    P,center,D=integer_points(xyz,c[site]);topology(f,len(P));wr=winding(P,center,f)
    group=Q(o.group_size)
    if not Q(1,200)<=group<=Q(1,5):raise ValueError("requested coarse anchor size outside supported range")
    keygroups=defaultdict(list)
    for i,ids in enumerate(f):
        key=tuple((sum(P[j][k] for j in ids)*group.denominator)//(3*D*group.numerator) for k in range(3))
        keygroups[key].append(i)
    groups=[]
    for key,ids in sorted(keygroups.items()):
        verts=sorted(set(j for i in ids for j in f[i]))
        # Choose one proposal anchor near the exact group center, entirely in integer arithmetic.
        n0=group.numerator*D;den=2*group.denominator
        v=min(verts,key=lambda j:sum((den*P[j][k]-(2*key[k]+1)*n0)**2 for k in range(3)))
        groups.append((v,ids))
    if wr["signed_winding"]!=1:raise ArithmeticError("oriented material winding is not positive one")
    O=Oracle(c,q,t,xyz,norm,P,D,(float(rho),np.sqrt(float(q[site]))))
    solver=Check(P,f,D,O,delta,rho)
    import torsion_helix_true_regular_ruling_frontier as regular_source
    import torsion_helix_true_local_skin_graph as arithmetic_source
    sig=dict(input=HASH,source=sha(__file__),KKT=sha(regular_source.__file__),
             arithmetic=sha(arithmetic_source.__file__),group_size=str(group),
             plan=sha256(json.dumps(groups,separators=(",",":")).encode()).hexdigest())
    dst=Path(o.output);dst.mkdir(parents=True,exist_ok=True)
    if o.resume:
        if sha(o.resume)!=o.resume_sha:raise ValueError("unexpected frontier digest")
        state=json.loads(Path(o.resume).read_text())
        if state["signature"]!=sig:raise ValueError("different geometry or rules for the resumed proof")
    else:
        state=dict(signature=sig,next_group=0,rescue=[],rescue_cursor=0,held=[],passed=0,
                   max_radius="0",min_foot_normal_dot=None)
    def validate():
        k=state["next_group"];rc=state["rescue_cursor"];bad=state["rescue"];held=state["held"]
        if not 0<=k<=len(groups) or not 0<=rc<=len(bad) or (rc>0 and k<len(groups)):
            raise ValueError("invalid frontier cursors")
        covered={i for _,rows in groups[:k] for i in rows}
        if (len(bad)!=len(set(bad)) or not set(bad)<=covered or len(held)!=len(set(held)) or
              not set(held)<=set(bad[:rc]) or state["passed"]!=len(covered)-len(bad)+rc-len(held)):
            raise ValueError("frontier face coverage is inconsistent")
        if not 0<=Q(state["max_radius"])<rho or (state["passed"] and
                (state["min_foot_normal_dot"] is None or Q(state["min_foot_normal_dot"])<=0)):
            raise ValueError("invalid saved quantitative certificate")
    def accept(m):
        state["passed"]+=1
        state["max_radius"]=str(max(Q(state["max_radius"]),m[0]))
        old=state["min_foot_normal_dot"];state["min_foot_normal_dot"]=str(m[1] if old is None else min(Q(old),m[1]))
    def save():
        frontier=dst/"frontier.json";atomic(frontier,state)
        result=dict(signature=sig,site=site,site_squared_radius=str(dy(q[site])),reference_winding=wr,
                    components=1,euler=0,abstract_closed_oriented_torus=True,groups=len(groups),
                    completed_groups=state["next_group"],rescue_remaining=len(state["rescue"])-state["rescue_cursor"],
                    held_faces=len(state["held"]),sample_held_ids=state["held"][:10],
                    covered_faces=state["passed"],total_faces=len(f),maximum_certified_fiber_radius=state["max_radius"],
                    minimum_certified_foot_gradient_dot=state["min_foot_normal_dot"],
                    certified_complete_degree_one_normal_graph=state["passed"]==len(f),
                    newly_located_rational_anchors=len(O.sigma),positive_site_fallbacks=O.fallbacks,
                    frontier_sha256=sha(frontier),science_ns=time.perf_counter_ns()-beg,
                    scope="Global closest projection to the analytic entropy torus only when every face passes. The subsequent true shoulder chart is the proved column graft. A marked isometric through-family still requires the exterior metric equation.")
        atomic(dst/"return.json",result)
        return result
    validate();save()
    for j in range(o.budget):
        if time.perf_counter_ns()-beg>=o.wall_seconds*10**9:break
        k=state["next_group"];rc=state["rescue_cursor"]
        if k<len(groups):
            anchor,ids=groups[k]
            for i in ids:
                m=solver.face(i,[anchor]*3)
                if m is None:state["rescue"].append(i)
                else:accept(m)
            state["next_group"]+=1
        elif rc<len(state["rescue"]):
            i=state["rescue"][rc];m=solver.face(i,f[i])
            if m is None:state["held"].append(i)
            else:accept(m)
            state["rescue_cursor"]+=1
        else:break
        if (j+1)%24==0:
            z=save()
            print("ENTROPY_NORMAL_MAP_PROGRESS",z["completed_groups"],z["covered_faces"],z["held_faces"],flush=True)
    validate();out=save()
    print("ENTROPY_NORMAL_MAP_RETURN "+json.dumps(out,sort_keys=True),flush=True)


if __name__=="__main__":
    main()
