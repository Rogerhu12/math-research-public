from pathlib import Path
import numpy as np
import subprocess
import os
import physical_product_coframe_update as law

def piece(s,a,b):
    if s.count(a)!=1 or s.count(b)!=1:raise ValueError((a,b))
    return s[s.index(a):s.index(b)]

def complete_window(Y,reference,w,c,eps,reciprocal=None,net_den=None,reference_den=None):
    o=Path("world")
    orig=Path('original_registered_tensor.cpp').read_text();card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    Path('joined_cardinal_prefix.hpp').write_text(orig[:orig.index('V3 eval_cell(')]+piece(card,'struct PowerNet {','V3 eval_cell(')+piece(orig,'I ip(const V3&','struct BadDirection{')+piece(orig,'void read_values(','void prepare_slopes('))
    cpp=Path('joined_metric.cpp').read_text()
    start=cpp.index('bool pass(');mid=cpp.index('void remaining(')
    cpp=cpp[:start]+Path('frozen_product_tile.hpp').read_text()+cpp[mid:]
    start=cpp.index('    ifstream meta(');mid=cpp.index('    rest.open(')
    cpp=cpp[:start]+r'''
    ifstream meta("product.meta");int nt,nx,ny;
    if(!(meta>>nt>>nx>>ny>>tolerance>>weight1>>factor)||nt!=436||nx!=97||ny!=101||!(0<tolerance&&tolerance<1&&0<=weight1&&weight1<=1&&factor>0))return 4;
    physical={5,nx,ny,3,nt,{}};ifstream raw("product-world.f64",ios::binary);
    read_values(raw,physical.c,size_t(nt)*nx*ny*3);
    for(int a=0;a<2;a++){
        Grid g{5,nx,ny,3,1,{}};read_values(raw,g.c,size_t(nx)*ny*3);shears.push_back(std::move(g));
    }
    if(raw.peek()!=ifstream::traits_type::eof())return 6;
    for(int a=0;a<2;a++){
        Grid d=physical;
        for(size_t i=0;i<d.c.size();i++){
            // All fields are signed integer multiples of 2^-28, widths <2^33 integer ulps.
            d.c[i]=physical.c[i]-shears[a].c[i%(size_t(nx)*ny*3)];
        }
        shears.push_back(std::move(d));
    }
''' + cpp[mid:]
    if reciprocal is not None:
        reciprocal=np.asarray(reciprocal,dtype=np.float64)
        if reciprocal.shape!=(4*(len(Y)-1)+1,) or np.any(~np.isfinite(reciprocal)) or np.min(reciprocal)<=0:raise ValueError('unsupported continuous scale controls')
        start='double weight1,factor;'
        old='I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);'
        if cpp.count(start)!=1 or cpp.count(old)!=1 or cpp.count('    rest.open(')!=1:raise ValueError('unrecognized product tensor law')
        cpp=cpp.replace(start,start+'\n'+r'''vector<double> reciprocal;
I reciprocal_at(int k,double u){
    int j=min(3,int(4*u));I z=I(4)*I(u)-I(j);
    return lerp(I(reciprocal[4*k+j]),I(reciprocal[4*k+j+1]),z);
}
I reciprocal_on(const Tile&t){
    if(t.k1==t.k0+1){
        I a=reciprocal_at(t.k0,t.a),b=reciprocal_at(t.k0,t.b);
        double l=min(a.l,b.l),h=max(a.h,b.h);
        for(int j=0;j<=4;j++)if(t.a<=j*.25&&j*.25<=t.b){double v=reciprocal[4*t.k0+j];l=min(l,v);h=max(h,v);}
        return I(l,h);
    }
    auto v=minmax_element(reciprocal.begin()+4*t.k0,reciprocal.begin()+4*t.k1+1);
    return I(*v.first,*v.second);
}
''')
        cpp=cpp.replace(old,'I d=reciprocal_on(t);I lo=(I(1)-I(tolerance))*I(factor)*d,hi=(I(1)+I(tolerance))*I(factor)*d;')
        cpp=cpp.replace('    rest.open(','''    ifstream scale("reciprocal-scales.f64",ios::binary);
    reciprocal.resize(4*(nt-1)+1);
    scale.read(reinterpret_cast<char*>(reciprocal.data()),reciprocal.size()*sizeof(double));
    if(!scale||scale.peek()!=ifstream::traits_type::eof())return 8;
    for(double y:reciprocal)if(!isfinite(y)||y<=0)return 9;
    rest.open(''')
        reciprocal.astype('<f8').tofile('reciprocal-scales.f64')
    net_den=law.DEN if net_den is None else int(net_den)
    reference_den=net_den if reference_den is None else int(reference_den)
    big=max(net_den,reference_den)
    if min(net_den,reference_den)<=0 or net_den&(net_den-1) or reference_den&(reference_den-1) or int(np.abs(Y).max())*(big//net_den)+int(np.abs(reference).max())*(big//reference_den)>=2**53:raise ValueError('control differences would not be exactly representable')
    Path('frozen_product_metric.cpp').write_text(cpp)
    Path('product.meta').write_text(f'{len(Y)} {Y.shape[1]} {Y.shape[2]} {float(eps)} {float(w)} {float(c)}\n')
    raw=Path('product-world.f64')
    with raw.open('wb') as f:
        for grid in Y:(grid.astype('<f8')/net_den).tofile(f)
        for grid in reference:(grid.astype('<f8')/reference_den).tofile(f)
    try:
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','frozen_product_metric.cpp','-o','frozen_product_metric'],check=True)
        subprocess.run(['./frozen_product_metric',str(int(os.environ['BOUR_SCIENCE_START'])+300*60)],check=True)
    finally:raw.unlink(missing_ok=True)
    rows=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    if set(map(tuple,rows[:,:2]))!={(i,j) for i in range(Y.shape[1]) for j in range(Y.shape[2])} or len(rows)!=Y.shape[1]*Y.shape[2] or (rows[:,2:]<0).any():raise ValueError('incomplete material cover')
    return list(map(int,rows[:,2:].sum(axis=0)))
