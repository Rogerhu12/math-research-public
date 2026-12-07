"""Directed curvature and Q-support rows on the actual radial graph over the R1330 packet."""
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import argparse
import hashlib
import json
import math
import re
from pathlib import Path
import subprocess

import numpy as np


def check(path, key):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=key:
        raise ValueError("wrong input: "+str(path))
    return data


def outward(x):
    y=float(x)
    return f"{math.nextafter(y,-math.inf):.17g} {math.nextafter(y,math.inf):.17g}"


def emit(state, partition, dest):
    check(partition,"9adea0f6157ff2e446adeb092e6f0174787b30125fa9b6d0b81f2c5fc4d74995")
    word=hashlib.sha256(state.read_bytes()).hexdigest()
    with np.load(state,allow_pickle=False) as z:
        nr,ng,L,M=map(int,z["design"])
        p=z["p"].copy()
    base=[0,.0015,.004,.009,.018,.032,.05,.074,.1,.129,.16,.2,.25,.31,.38,.46,.55,.65,.76,.86,.94,.97]
    cuts=list(map(F,np.interp(np.linspace(0,1,nr),np.linspace(0,1,len(base)),base)))
    knots=[cuts[0]]*3+cuts+[cuts[-1]]*3
    free=len(knots)-10
    control=[[F(0)]*3 + list(map(F,row)) + [F(0)]*3 for row in p[:(L+1)*free].reshape(L+1,free)]
    if not all(row[:3]==row[-3:]==[0]*3 for row in control):
        raise ValueError("collar and waist jets must vanish")
    max_f=max(sum(abs(row[i]) for row in control) for i in range(len(control[0])))
    diameter=F("2.56925")*(1+max_f)
    if 2*L>128:raise ValueError("angle beyond exact table")
    edges=list(map(F,json.loads(partition.read_bytes())))
    def add(a,b):
        return [x+y for x,y in zip(a,b)]
    def linear(poly,a,b):
        return add([a*x for x in poly]+[F(0)], [F(0)]+[b*x for x in poly])
    data=[str(len(edges)-1)]
    for left,right in zip(edges,edges[1:]):
        width=right-left
        points=[left]+[s for s in cuts if left<s<right]+[right]
        data.append(str(len(points)-1))
        for lo,hi in zip(points,points[1:]):
            mid=(lo+hi)/2
            data.extend([outward((lo-left)/width),outward((hi-left)/width)])
            @lru_cache(None)
            def basis(i,d):
                if d==0:
                    return [F(int(knots[i]<=mid<knots[i+1]))]
                a=knots[i+d]-knots[i];b=knots[i+d+1]-knots[i+1];zero=[F(0)]*(d+1)
                X=linear(basis(i,d-1),(left-knots[i])/a,width/a) if a else zero
                Y=linear(basis(i+1,d-1),(knots[i+d+1]-left)/b,-width/b) if b else zero
                return add(X,Y)
            rows=[]; active=0
            for m,row in enumerate(control):
                c=[sum(row[i]*basis(i,3)[j] for i in range(len(row))) for j in range(4)]
                if any(c):
                    active+=1
                    rows+=[f"{2*m} 3",*(outward(x) for x in c)]
            data.append(str(active))
            data+=rows
    dest.write_text("\n".join(data)+"\n")
    print(json.dumps(dict(state=word,shape_cut_knots=[str(x) for x in cuts],packet=hashlib.sha256(dest.read_bytes()).hexdigest(),radial_amplitude_upper=str(max_f),diameter_upper=str(diameter),diameter_below_ten_reach=diameter<10*F(".256926"))),flush=True)


CPP = r"""
struct ClipModes { H lo,hi; vector<Mode> factor; };
vector<vector<ClipModes>> graph_pieces;
void load_graph(const char* file){
   ifstream f(file);int count;f>>count;
   if(!f || count!=308)throw runtime_error("wrong graph piece count");
   graph_pieces.resize(count);
   for(auto& p:graph_pieces){
       int n;f>>n;if(!f || n<1 || n>128)throw runtime_error("wrong spline subpieces");
       while(n--){H l=input(f),r=input(f);p.push_back({l,r,modes_in(f)});}
   }
   string tail;if(f>>tail)throw runtime_error("trailing graph packet");
}
J actual_graph(const Block& p,int angle,H s,H u){
    size_t idx=&p-data7.data();
    if(idx>=graph_pieces.size())throw runtime_error("body index mismatch");
    bool first=true;J result;
    for(const auto& seg:graph_pieces[idx]){
        double l=max(s.a,seg.lo.a),r=min(s.b,seg.hi.b);if(l>r)continue;
        J piece=fourier(seg.factor,angle,H(l,r),u,false);
        if(first){result=piece; first=false;}
        else for(int i=0;i<=3;i++)for(int j=0;i+j<=3;j++)
            result.w[i][j]=hull(result.w[i][j],piece.w[i][j]);
    }
    if(first)throw runtime_error("missing interval");
    return J(H(1))+result;
}
"""

WRAP = r"""
int main(int argc,char**argv){
    if(argc!=6)return 2;
    KM=128;
    try{load_graph(argv[1]);}catch(exception& e){cerr<<e.what()<<"\n";return 2;}
    char* a[]={argv[0],argv[2],argv[3],argv[4],argv[5]};
    return archived_cart_main(5,a);
}
"""


def build(source, work):
    name="c9e73f4a_cartesian_bound.cpp"
    data=check(source/name,"d3deefe0cd1318dcf20130f98d5e6a1e53b3dce9b130cccca717b23c75c3d8b8").decode()
    check(source/"c9e73f4a_curvature_bound.cpp","3520fcc6d3223b2ba808be88a07a34d5a300aa8ca996d9d7e8d323e986555987")
    def once(a,b):
        nonlocal data
        if data.count(a)!=1:raise ValueError("missing source anchor")
        data=data.replace(a,b)
    once("array<J,3> body(",CPP+"\narray<J,3> body(")
    once("    return X;\n}","    J g=actual_graph(p,a,s,u); for(auto& v:X)v=v*g;\n    return X;\n}")
    once("H Ctest(){return fixed_curvature;}","H Ctest(){return frac(3892155,1000000);}")
    once("#define VISIBLE_CARTESIAN_ENTRY main","#define VISIBLE_CARTESIAN_ENTRY archived_cart_main")
    work.mkdir(parents=True,exist_ok=True)
    code=work/"graph.cpp"
    code.write_text(data+"\n"+WRAP)
    subprocess.run(["g++","-O3","-std=c++17","-ffp-contract=off","-fno-fast-math","-I",str(source.resolve()),str(code),"-o",str(work/"graph")],check=True)


def run(work, packet, jobs):
    check(packet,"d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1")
    def shard(i):
        log=work/f"graph{i}.log"
        args=[str(work/"graph"),str(work/"graph.packet"),str(packet),"tube",str(i),str(jobs)]
        with log.open("w") as out:
            subprocess.run(args,stdout=out,check=True)
        return log
    with ThreadPoolExecutor(jobs) as pool:
        logs=list(pool.map(shard,range(jobs)))
    pieces={}
    pat=r"^piece (\d+) of 308 tube ok 1 tested (\d+) leaves (\d+) depth (\d+) lower (\S+)$"
    for log in logs:
        for m in re.finditer(pat,log.read_text(),re.M):
            i,n,l,d,h=m.groups(); idx=int(i)
            if idx in pieces or not float(h)>0:
                raise ValueError("duplicate or unclosed tile")
            pieces[idx]=(int(n),int(l),int(d),float(h))
    if sorted(pieces)!=list(range(308)):raise ValueError("missing complete radial piece")
    v=list(pieces.values())
    print(json.dumps(dict(pieces=308,angles=256,tests=sum(x[0] for x in v),
                          leaves=sum(x[1] for x in v),depth=max(x[2] for x in v),
                          min_raw_margin=min(x[3] for x in v),
                          curvature="3.892155",Q_offset_radius=".256926")),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("source",type=Path);a.add_argument("work",type=Path)
    a.add_argument("state",type=Path);a.add_argument("partition",type=Path)
    a.add_argument("--run",type=Path,help="verified R1330 original body.packet")
    a.add_argument("--jobs",type=int,default=4)
    o=a.parse_args();o.work.mkdir(parents=True,exist_ok=True)
    emit(o.state,o.partition,o.work/"graph.packet")
    build(o.source,o.work)
    if o.run is not None:
        if o.jobs<1:raise ValueError("positive job count required")
        run(o.work.resolve(),o.run.resolve(),o.jobs)
