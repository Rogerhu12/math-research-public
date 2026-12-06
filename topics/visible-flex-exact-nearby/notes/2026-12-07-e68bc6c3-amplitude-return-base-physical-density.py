"""Physical angular density at the base of the full return in R496."""
import json,sys,importlib.util
from pathlib import Path
import numpy as np
sys.path.append(str(Path(__file__).parent/"r508_physical_material_integral"))
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix,EPS
def observe(field,metric,Z,N=2048):
    t=5.44979216741113;dl=np.nextafter(t-3e-14,-np.inf);dr=np.nextafter(t+3e-14,np.inf)
    rows=[m for m in metric if m["l"]<dr and m["r"]>dl]
    def one(row,dl,dr):
        v,p,_=field(Z,row["i"],dl,dr);c,s=root_table(N);j=np.arange(len(v.c));ix=(j[:,None]*np.arange(N//2+1))%N
        err=(3.141592653589794/N)*j[:,None]
        co=Ball(c.c[ix],(c.r[ix]+err)*(1+EPS));si=Ball(s.c[ix],(s.r[ix]+err)*(1+EPS))
        w=Ball.endpoints(*row["w"]);u=Ball.endpoints(*row["u"]);w2=w*w
        a=Ball(.43);A=(1+a*a)/(1-a*a);B=(a*2)/(1-a*a);J=A+B*co.at(1);Jy=-B*si.at(1)
        V=dot_matrix(v,co);Py=dot_matrix(p,co);Vy=dot_matrix(v*Ball(-j),si);Vyy=dot_matrix(v*Ball(-j*j),co)
        U=3*J*Vy;C=9*J*(J*Vyy+Jy*Vy)+u*Py-w2
        W=2*(V+Ball(0.,2.39490e-8))-(U*U+Py*Py)/w2
        Q=-C/(w*W.sqrt())
        return {"time":t,"state":"27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203","absC":2.3949e-8,"closedAngularCells":N,"Q":[float(np.nextafter(np.min(Q.c-Q.r),-np.inf)),float(np.nextafter(np.max(Q.c+Q.r),np.inf))]}
    pieces=[one(row,max(dl,row["l"]),min(dr,row["r"])) for row in rows]
    if not pieces or rows[0]["l"]>dl or rows[-1]["r"]<dr:raise ValueError("incomplete base")
    result=pieces[0].copy();result["Q"]=[min(r["Q"][0] for r in pieces),max(r["Q"][1] for r in pieces)];return result
if __name__=="__main__":
    d=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location("density",sys.argv[3]);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    print(json.dumps(observe(m.field,json.loads(Path(sys.argv[2]).read_text()),Scalar(d/"meta.json",d/"jets.bin"))))
