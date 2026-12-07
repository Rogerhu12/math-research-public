"""Directed material-Riesz audit of the exact stored LDL arrows, with a sparse row fallback."""
def edit_cpp(cpp):
    def change(a,b):
        nonlocal cpp
        if cpp.count(a)!=1: raise RuntimeError("unexpected arrow source: "+a[:55])
        cpp=cpp.replace(a,b)
    change("struct Core {", """using Quad=__float128;
Quad magnitude(Quad q){return q<0?-q:q;}
struct Core {
    Quad qgram[4][4]{};""")
    change("    // No inertia", """    constexpr int modes=span/2;
    std::array<Real,modes> omega{};
    std::array<std::array<Real,modes>,4> point{};
    Four borderSquare{};
    for(int j=0;j<modes;j++)omega[j]=std::sqrt(Real(1+9*j*j));
    // No inertia""")
    change("            Real rad=(std::abs(d)+(span+12)*e*b+1e-220L)/m0;", """            Real raw=std::abs(d)+(span+12)*e*b+1e-220L;
            Real denom=m0*omega[i%modes]*omega[j%modes];
            if(raw>denom*2e-9L){
                Quad aa=Quad(sign)*Quad(a[ij]),mm=Quad(shift)*Quad(mass[ij]);
                Quad value=aa-mm,size=magnitude(aa)+magnitude(mm);
                for(int k=lo;k<=j;k++){
                    Quad z=Quad(L[off+i-k])*Quad(D[k])*Quad(L[size_t(j)*span+j-k]);
                    value-=z;size+=magnitude(z);
                }
                raw=Real(magnitude(value)+Quad(4e-32L*(span+12))*size+Quad(1e-210L))*(1+1e-17L)+1e-210L;
            }
            Real rad=raw/denom;""")
    change("            Real rad=(std::abs(d)+(span+12)*e*b+1e-220L)/std::sqrt(m0);\n            err[i]+=rad;out.border[h]+=rad;", """            const Real exactCenter=coupling(h,i);
            Quad value=Quad(exactCenter),size=magnitude(value);
            for(int k=lo;k<=i;k++){
                Quad z=Quad(L[off+i-k])*Quad(D[k])*Quad(rows[h][k]);
                value-=z;size+=magnitude(z);
            }
            Real raw=Real(magnitude(value)+Quad(4e-32L*(span+12))*size+Quad(1e-210L))+
                     2e-18L*std::abs(exactCenter)+1e-210L;
            const int j=i%modes;
            Real rad=raw/(std::sqrt(m0)*omega[j]);
            borderSquare[h]+=rad*rad;point[h][j]+=raw;
""")
    a=cpp.index("    for(int i=0;i<n;i++) {\n        Real v=(ae[i]")
    b=cpp.index("    return out;",a)
    cpp=cpp[:a]+"""    constexpr int bands=15;
    const std::array<Real,bands> thresholds{0,1e-12L,1e-11L,1e-10L,1e-9L,3e-9L,1e-8L,3e-8L,1e-7L,
                                            3e-7L,1e-6L,3e-6L,1e-5L,3e-5L,1e-4L};
    std::array<std::array<Real,modes>,bands> excess{};
    for(int i=0;i<n;i++){
        int j=i%modes;
        Real v=(ae[i]+shift*massError[i])/(m0*omega[j]);
        out.assembly=maximum(out.assembly,v);
        Real row=err[i]+v+1e-100L;
        for(int k=0;k<bands;k++)excess[k][j]+=std::max(Real(0),row-thresholds[k]);
    }
    for(int j=0;j<modes;j++){
        Real best=1e100L;
        for(int k=0;k<bands;k++)best=std::min(best,thresholds[k]+2.000001L*m0*omega[j]*excess[k][j]);
        out.norm=maximum(out.norm,best);
    }
    for(int h=0;h<4;h++){
        Real traceSquare=0;
        for(int j=0;j<modes;j++)traceSquare+=2.000001L*point[h][j]*point[h][j]/omega[j];
        out.border[h]=std::sqrt(std::min(traceSquare,borderSquare[h]))*(1+1e-9L)+1e-100L;
    }
    for(int h=0;h<4;h++)for(int k=0;k<=h;k++){
        Quad sum=0,size=0;
        for(int i=0;i<n;i++){
            Quad z=Quad(rows[h][i])*Quad(D[i])*Quad(rows[k][i]);
            sum+=z;size+=magnitude(z);
        }
        out.qgram[h][k]=out.qgram[k][h]=sum;
        // The old final formula multiplies size by 100e. This covers
        // quad summation, final two additions and quad-to-Real conversion separately.
        out.size[h][k]=out.size[k][h]=Real((4e-32L*(n+10)/e)*size+Quad(1e-210L));
    }
"""+cpp[b:]
    change("A[i][j]=(i==j?diag[i]:0)-plus.gram[i][j]-minus.gram[i][j];",
"""A[i][j]=Real(Quad(i==j?diag[i]:0)-plus.qgram[i][j]-minus.qgram[i][j]);""")
    change("for(int i=0;i<4;i++){Real row=plus.border[i]+minus.border[i];",
"""Real rectangularSquare=0;
    for(int i=0;i<4;i++){Real row=0;
        rectangularSquare+=plus.border[i]*plus.border[i]+minus.border[i]*minus.border[i];""")
    change("for(int k=0;k<=std::min(i,j);k++){Real z=L[i][k]*D[k]*L[j][k];d-=z;b+=std::abs(z);}",
"""b+=std::abs(A[i][j]);
            for(int k=0;k<=std::min(i,j);k++){Real z=L[i][k]*D[k]*L[j][k];d-=z;b+=std::abs(z);}""")
    change("worst=worst*(1+1e-9L)", "worst=(worst+std::sqrt(rectangularSquare))*(1+1e-8L)")
    return cpp


if __name__=="__main__":
    import math
    from pathlib import Path
    import sys
    import runpy
    import tempfile
    import subprocess

    here=Path(__file__).resolve().parent
    src=runpy.run_path(str(here/'2026-12-07-e68bc6c3-R575-intermediate-local-inertia.py'))
    if len(sys.argv)!=3:raise SystemExit('directory m')
    area,m=Path(sys.argv[1]).resolve(),int(sys.argv[2])
    if m not in (31,39,46): raise ValueError("unexpected degree")
    q=1/4549.86
    t=3*m*q
    d0=math.floor((.1004-2*.437*math.sqrt(.1004)*t-16.4*t*t-39*q*q-1e-10)*1e7)/1e7
    src["moments"](area,m,d0)
    original=src["run_source"]
    def updated(s, suffix, command, args):
        if suffix==".py" and "local_boxes()" in s and "EXTENDED_ARROW" not in s:
            start=s.index('results=[]\nfor units,young in ')
            stop=s.index(':\n    r=subprocess.run',start)
            # Each shift is a new certified witness. Any successful positive
            # separation for the whole block may stop this scan.
            pairs=[(6,20),(12,20),(20,20),(35,20),(50,20),(80,20),(120,20),(170,20),
                   (220,20),(255,19),(320,19),(450,19),(600,19),(35,18),(90,18),(180,18),
                   (3,21),(5,21),(7,21),(9,21),(14,21),(24,21),(45,21),(70,21),
                   (2,20),(4,20),(3,19),(9,19),(24,19),(55,19),(100,19),(160,19)]
            s=s[:start]+'results=[]\nfor units,young in '+repr(pairs)+s[stop:]
            token="with tempfile.NamedTemporaryFile(suffix='.cpp',mode='w') as p:"
            s=s.replace(token,"import runpy\ncpp=runpy.run_path("+repr(str(Path(__file__).resolve()))+")['edit_cpp'](cpp)\n"+token)
        original(s,suffix,command,args)
    src["inertia"].__globals__["run_source"]=updated
    src["inertia"](area,m,d0)
