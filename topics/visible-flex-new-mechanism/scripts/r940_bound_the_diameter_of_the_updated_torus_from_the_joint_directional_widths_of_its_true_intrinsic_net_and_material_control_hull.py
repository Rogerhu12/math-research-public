"""Bound the initial diameter after adding a free material-coordinate spline.

At an extremum of a unit linear functional on the original closed surface,
the first tangential derivative vanishes. A certified intrinsic net of radius
ell and |II|<=B therefore loses at most B*ell**2 across both supporting
planes. The additive spline takes its values in the convex hull of its control
vectors, including when the old surface uses a different parametrization.
Bound the width of the sum of both finite hulls before adding B*ell**2.

The directions are all grids on the three signed cube-face pairs. On a face
with one coordinate fixed at 1, unit normalization is 1-Lipschitz. Rounding
the other two coordinates to the nearest multiple of 1/M changes the unit
vector by at most 1/(sqrt(2)*M), so its cosine is at least 1-1/(4*M**2).
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import subprocess

import numpy as np

CPP = r"""
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using I=std::int64_t;
using V=std::array<I,3>;
struct Box{V lo,hi;};
static_assert(sizeof(I)==8);
I exact_dot(const Box& box,const V& d){
    __int128 s=0;
    for(int j=0;j<3;j++)s+=(__int128)d[j]*(d[j]>=0?box.hi[j]:box.lo[j]);
    if(s<std::numeric_limits<I>::min()||s>std::numeric_limits<I>::max())throw std::overflow_error("support dot");
    return I(s);
}
struct Node{Box box;int first,last,left=-1,right=-1;};
struct Tree{
    std::vector<Box> boxes;
    std::vector<Node> nodes;
    explicit Tree(const char* name){
        std::ifstream f(name,std::ios::binary);
        std::array<I,6> rec;
        while(f.read((char*)rec.data(),sizeof(rec))){
            Box b;
            for(int j=0;j<3;j++){
                b.lo[j]=rec[2*j];b.hi[j]=rec[2*j+1];
                if(b.lo[j]>b.hi[j]||b.lo[j] < -(I(1)<<55)||b.hi[j] > (I(1)<<55))
                    throw std::runtime_error("physical box");
            }
            boxes.push_back(b);
        }
        if(!f.eof()||f.gcount()!=0||boxes.empty()||boxes.size()>100000000)
            throw std::runtime_error("physical station file");
        build(0,int(boxes.size()));
    }
    int build(int lo,int hi){
        Box b=boxes[lo];
        for(int i=lo+1;i<hi;i++)for(int j=0;j<3;j++){
            b.lo[j]=std::min(b.lo[j],boxes[i].lo[j]);b.hi[j]=std::max(b.hi[j],boxes[i].hi[j]);
        }
        int id=int(nodes.size());nodes.push_back({b,lo,hi});
        if(hi-lo>24){
            int axis=0;
            for(int k=1;k<3;k++)if(b.hi[k]-b.lo[k]>b.hi[axis]-b.lo[axis])axis=k;
            int mid=lo+(hi-lo)/2;
            std::nth_element(boxes.begin()+lo,boxes.begin()+mid,boxes.begin()+hi,
                [axis](const Box& a,const Box& b){return a.lo[axis]+a.hi[axis]<b.lo[axis]+b.hi[axis];});
            int left=build(lo,mid),right=build(mid,hi);
            nodes[id].left=left;nodes[id].right=right;
        }
        return id;
    }
    void visit(int id,const V& d,I& best) const{
        const Node& node=nodes[id];
        if(exact_dot(node.box,d)<=best)return;
        if(node.left<0){
            for(int j=node.first;j<node.last;j++)best=std::max(best,exact_dot(boxes[j],d));
        }else{
            int a=node.left,b=node.right;
            if(exact_dot(nodes[a].box,d)<exact_dot(nodes[b].box,d))std::swap(a,b);
            visit(a,d,best);visit(b,d,best);
        }
    }
    I support(const V& d) const{I best=std::numeric_limits<I>::min();visit(0,d,best);return best;}
};
int main(int argc,char** argv){
    if(argc!=2)return 2;const int m=std::stoi(argv[1]);if(m<4||m>256)return 3;
    Tree points("width-initial-net-boxes.bin"),controls("width-material-control-boxes.bin");
    std::ofstream out("exact-integer-widths-of-the-net-and-control-hull.txt");
    for(int face=0;face<3;face++)for(int j=-m;j<=m;j++)for(int k=-m;k<=m;k++){
        V q{},v{};q[face]=m;q[(face+1)%3]=j;q[(face+2)%3]=k;
        for(int i=0;i<3;i++)v[i]=-q[i];
        out<<face<<" "<<j<<" "<<k<<" "<<points.support(q)<<" "<<points.support(v)
           <<" "<<controls.support(q)<<" "<<controls.support(v)<<"\n";
    }
    return !out;
}
"""


def enclose(cover, net_path, actual_controls, sqrt_enclosure, resolution=40):
    if not cover["complete"]:
        raise ValueError("the certified intrinsic station cover is incomplete")
    with np.load(net_path) as data:
        st=data["integer_stations"]
        den=int(data["coordinate_denominator"])
        if int(data["unresolved"]) or len(st)!=int(cover["leaves"]) or st.shape[1]!=17 or den<=0:
            raise ValueError("the station table disagrees with its complete geometric proof")
        curvature=Q(int(data["curvature_upper"]))
        ell=Q(*map(int,data["net_radius"]))
        if curvature != Q(cover["global_curvature_upper"]) or ell!=Q(cover["cover_radius"]):
            raise ValueError("the intrinsic cover radius or curvature bound changed")
        np.ascontiguousarray(st[:,5:11],dtype="<i8").tofile("width-initial-net-boxes.bin")
    if resolution not in (24,40,64):
        raise ValueError("unknown direction grid")
    unit=2**32
    c=[]
    for row in actual_controls:
        vals=[]
        for v in row:
            v=Q(v)*unit
            vals.extend((v.numerator//v.denominator,-((-v.numerator)//v.denominator)))
        c.append(vals)
    np.ascontiguousarray(c,dtype="<i8").tofile("width-material-control-boxes.bin")
    Path("exact-updated-torus-width.cpp").write_text(CPP)
    subprocess.run(["g++","-std=c++17","-O3","exact-updated-torus-width.cpp","-o","exact-updated-torus-width"],check=True)
    subprocess.run(["./exact-updated-torus-width",str(resolution)],check=True)
    best_sqr=Q(0);winner=None;cnt=0
    output=Path("exact-integer-widths-of-the-net-and-control-hull.txt")
    with output.open() as f:
        for face in range(3):
            for j in range(-resolution,resolution+1):
                for k in range(-resolution,resolution+1):
                    a,b,c0,h0,l0,h1,l1=map(int,f.readline().split())
                    if (a,b,c0)!=(face,j,k) or h0+l0<0 or h1+l1<0:
                        raise ArithmeticError("the directional cover is incomplete")
                    width=Q(h0+l0,den)+Q(h1+l1,unit)
                    candidate=width**2/(resolution**2+j*j+k*k)
                    if candidate>best_sqr:
                        best_sqr=candidate;winner=[face,j,k]
                    cnt+=1
        if f.read().strip():raise ValueError("extra support records")
    cosine=1-Q(1,4*resolution**2)
    margin=curvature*ell**2
    upper=sqrt_enclosure(best_sqr)[1]/cosine+margin
    with output.open("rb") as stream:digest=hashlib.file_digest(stream,"sha256").hexdigest()
    return dict(diameter_upper=str(upper),net_size=len(st),control_count=len(actual_controls),
                direction_count=cnt,face_resolution=resolution,covering_cosine_lower=str(cosine),
                maximum_squared_directional_width=str(best_sqr),direction=winner,
                intrinsic_support_remainder=str(margin),direction_table_sha256=digest)
