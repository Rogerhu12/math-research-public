"""Pointwise midpoint diagnostics from the two authenticated R1330 geometry packets.

The native angular argument is in radians in the closed first quadrant. For each
point, XYZ and P use jet order value,t,u,tt,tu,uu. The last output is A,R,Av,Rv.
The starred metric uses the original R1324 gate, the world the R1330 earlier gate.
"""
from pathlib import Path
import argparse
import ctypes as C
import hashlib
import importlib.util
import subprocess
import numpy as np

BODY="d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1"
MAT="03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e"


def build(sources,work,fast=False):
    sources=Path(sources).resolve();work=Path(work).resolve();work.mkdir(parents=True,exist_ok=True)
    mod=sources/"199e704e_normal_opposite.py"
    if hashlib.sha256(mod.read_bytes()).hexdigest()!="52f3f36e0a34c4b2a2e96de8cdaf5f81d823645f63ebcb7d914f66b3a802d7dd":
        raise ValueError("unexpected roll source")
    spec=importlib.util.spec_from_file_location("opposite",mod);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    signed,_=m.signed_sources(sources)
    # The certificate encloses roll positions with signed Taylor remainders. For
    # numerical pointwise second jets, evaluate the actual ramp integrals.
    # The original first, second and third derivative formulas remain intact.
    anchor="    return {chain(z,jx,-sv,-cv*tp,sv*sq(tp)-cv*tpp),chain(z,jz,cv-1,-sv*tp,-cv*sq(tp)-sv*tpp)};"
    nodes,weights=np.polynomial.legendre.leggauss(16)
    table=lambda vals:",".join(float(x).hex() for x in vals)
    setup="""
    auto md=[](H h){return h.a+.5*(h.b-h.a);};
    static const double gn[]={NODES},gw[]={WEIGHTS};
    double zz=md(arg),ee=md(eta),dd=md(d),kk=md(c);
    double ramp_fraction=std::clamp((zz-ee)/dd,0.,1.),sxsum=0.,szsum=0.;
    for(int l=0;l<16;l++){
        double x=.5*ramp_fraction*(1.+gn[l]);
        double th=kk*dd*(x*x*x*x)*(2.5+x*(-3.+x));
        sxsum-=gw[l]*std::sin(th);
        szsum-=2.*gw[l]*std::pow(std::sin(.5*th),2);
    }
    double oo=std::max(0.,zz-ee-dd);
    double dt=.5*kk*oo,middle=.5*kk*dd+dt;
    double dx=.5*dd*ramp_fraction*sxsum-2.*std::sin(middle)*std::sin(dt)/kk;
    double dz=.5*dd*ramp_fraction*szsum+2.*std::cos(middle)*std::sin(dt)/kk-oo;
    jx=H(dx);jz=H(dz);
""".replace("NODES",table(nodes)).replace("WEIGHTS",table(weights))
    if signed.count(anchor)!=1:raise ValueError("unexpected roll jet formula")
    signed=signed.replace(anchor,setup+anchor)
    if fast:
        signed=signed[:signed.index("bool certify_box(")].replace("#include <bits/stdc++.h>","")
    (work/"199e704e_construction_bound.cpp").write_text(signed)
    # The unblended Cartesian donor carries its own primary roll integration.
    # Use identical numerical roll values before applying the physical gate.
    identities={"c9e73f4a_curvature_bound.cpp":"3520fcc6d3223b2ba808be88a07a34d5a300aa8ca996d9d7e8d323e986555987",
                "c9e73f4a_cartesian_bound.cpp":"d3deefe0cd1318dcf20130f98d5e6a1e53b3dce9b130cccca717b23c75c3d8b8",
                "c9e73f4a_global_gram_bound.cpp":"817f1283d6cc69701fbe068de4478925fe7b9eaa33b73195f3cee6a3d332b9d5"}
    for name,key in identities.items():
        s=(sources/name).read_bytes()
        if hashlib.sha256(s).hexdigest()!=key:raise ValueError("unexpected archived geometry source")
        txt=s.decode()
        if name=="c9e73f4a_curvature_bound.cpp":
            token="        J f=chain(terr,jx,"
            if txt.count(token)!=1:raise ValueError("unexpected primary roll prefix")
            txt=txt.replace(token,setup.replace("md(arg)","md(zarg)")+token)
            if fast:
                left=txt.index("struct H{");right=txt.index("H clip(",left)
                pointops="""
struct H {
    double a,b;
    H(double x=0):a(x),b(x){if(!std::isfinite(x))throw std::domain_error("nonfinite point");}
    H(double lo,double hi):H(lo+.5*(hi-lo)){
        if(lo>hi)throw std::domain_error("reversed pair");
    }
};
double down(double x){return x;}
double up(double x){return x;}
H operator+(H x,H y){return H(x.a+y.a);}
H operator-(H x){return H(-x.a);}
H operator-(H x,H y){return H(x.a-y.a);}
H operator*(H x,H y){return H(x.a*y.a);}
H operator/(H x,H y){
    if(y.a<=0)throw std::domain_error("bad positive denominator");
    return H(x.a/y.a);
}
H sq(H x){return H(x.a*x.a);}
H root(H x){return H(std::sqrt(x.a));}
"""
                txt=txt[:left]+pointops+txt[right:]
                left,right=txt.index("pair<H,H> sc(H x){"),txt.index("struct J{")
                txt=txt[:left]+"""pair<H,H> sc(H x){return {H(std::sin(x.a)),H(std::cos(x.a))};}
H thpos(H x){return H(std::tanh(std::max(0.,x.a)));}
"""+txt[right:]
        if fast:
            if name=="c9e73f4a_curvature_bound.cpp":
                txt=txt[:txt.index("double fact(int n)")]
            elif name=="c9e73f4a_cartesian_bound.cpp":
                a,b=txt.index("enum class Test"),txt.index("#ifndef VISIBLE_CARTESIAN_ENTRY")
                globals_text=txt[txt.index("H fixed_upper="):txt.index("H Dupper()")]
                txt=txt[:a]+globals_text+txt[b:]
                a=txt.index("    V X=diff(body(data7[wi]")
                txt=txt[:a]+'    return 0;\n}catch(const exception& e){cerr<<e.what()<<"\\n";return 2;}}\n'
            elif name=="c9e73f4a_global_gram_bound.cpp":
                txt=txt[:txt.index("struct Sample{")]
        (work/name).write_text(txt)
    bridge=Path(__file__).resolve().with_suffix(".cpp")
    if fast:
        headers=("algorithm array cmath cstddef fstream iomanip iostream limits map stdexcept string utility vector").split()
        cpp=bridge.read_text().replace("#include <bits/stdc++.h>","\n".join("#include <"+h+">" for h in headers))
        bridge=work/"r1330_fast.cpp";bridge.write_text(cpp)
    subprocess.run(["g++","-std=c++17","-O2" if fast else "-O3","-ffp-contract=off","-fno-fast-math","-fPIC","-shared","-I",str(work),"-I",str(sources),
                    str(bridge),"-o",str(work/("points_fast.so" if fast else "points.so"))],check=True)


class Points:
    def __init__(self,lib,body,material):
        for path,key in [(body,BODY),(material,MAT)]:
            if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=key:raise ValueError("different packet: "+str(path))
        self.dll=C.CDLL(str(Path(lib).resolve()));ptr=C.c_void_p
        self.dll.r1330_error.restype=C.c_char_p
        self.dll.r1330_init.argtypes=[C.c_char_p,C.c_char_p]
        self.dll.r1330_batch.argtypes=[C.c_size_t,ptr,ptr,ptr,ptr,ptr]
        self.dll.r1330_metric.argtypes=[C.c_size_t,ptr,ptr]
        self._ok(self.dll.r1330_init(str(body).encode(),str(material).encode()))
    def _ok(self,ret):
        if ret:raise RuntimeError(self.dll.r1330_error().decode())
    def __call__(self,t,u,*,world=True,chart=True,profile=True):
        t,u=np.broadcast_arrays(np.asarray(t,float),np.asarray(u,float));shape=t.shape
        t=np.ascontiguousarray(t).reshape(-1);u=np.ascontiguousarray(u).reshape(-1);n=t.size
        x=np.empty((n,6,3)) if world else None;p=np.empty((n,6,2)) if chart else None;g=np.empty((n,4)) if profile else None
        ptr=lambda a:None if a is None else a.ctypes.data
        self._ok(self.dll.r1330_batch(n,ptr(t),ptr(u),ptr(x),ptr(p),ptr(g)))
        return tuple(None if y is None else y.reshape(shape+y.shape[1:]) for y in (x,p,g))
    def metric(self,v):
        a=np.asarray(v,float);shape=a.shape;v=np.ascontiguousarray(a).reshape(-1);g=np.empty((v.size,4))
        self._ok(self.dll.r1330_metric(v.size,v.ctypes.data,g.ctypes.data));return g.reshape(shape+(4,))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("sources",type=Path);parser.add_argument("build",type=Path)
    parser.add_argument("--fast",action="store_true",help="direct binary64 point arithmetic for numerical sampling")
    args=parser.parse_args();build(args.sources,args.build,args.fast)
