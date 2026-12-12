from pathlib import Path
import numpy as np
import subprocess
import os
import physical_product_coframe_update as law

def piece(s,a,b):
    if s.count(a)!=1 or s.count(b)!=1:raise ValueError((a,b))
    return s[s.index(a):s.index(b)]

def complete_window(Y,reference,w,c,eps,reciprocal=None,net_den=None,reference_den=None,affine=None):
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
    if affine is not None:
        matrices=np.asarray(affine,dtype=np.float64)
        if reciprocal is None or matrices.shape!=(4*(len(Y)-1)+1,6) or np.any(~np.isfinite(matrices)):raise ValueError('unknown registered physical matrix clock')
        cs=r'''
vector<array<double,6>> affine_controls;
I affine_at(int k,double u,int a){
    int j=min(3,int(4*u));I z=I(4)*I(u)-I(j);
    return lerp(I(affine_controls[4*k+j][a]),I(affine_controls[4*k+j+1][a]),z);
}
I affine_on(const Tile&t,int a){
    if(t.k1==t.k0+1){
        I l=affine_at(t.k0,t.a,a),h=affine_at(t.k0,t.b,a);double x=min(l.l,h.l),y=max(l.h,h.h);
        for(int j=0;j<=4;j++)if(t.a<=.25*j&&.25*j<=t.b){double b=affine_controls[4*t.k0+j][a];x=min(x,b);y=max(y,b);}
        return I(x,y);
    }
    double l=affine_controls[4*t.k0][a],h=l;
    for(int v=4*t.k0+1;v<=4*t.k1;v++){l=min(l,affine_controls[v][a]);h=max(h,affine_controls[v][a]);}
    return I(l,h);
}
array<I,3> affine_change(const Tile&t,const Tang&v){
    int a[6]={0,1,2,0,0,1},b[6]={0,1,2,1,2,2};
    array<I,3> out{I(0),I(0),I(0)};
    for(int e=0;e<6;e++){
        I q=affine_on(t,e)-I(a[e]==b[e]?1:0);int u=a[e],w=b[e];
        if(q.l==0&&q.h==0)continue;
        for(int i=0,k=0;i<2;i++)for(int j=i;j<2;j++,k++){
            I c=v[i][u]*v[j][w];if(u!=w)c=c+v[i][w]*v[j][u];
            out[k]=out[k]+q*c;
        }
    }
    return out;
}
'''
        key='double weight1,factor;'
        if cpp.count(key)!=1 or cpp.count('auto mv=gram(v);')!=1 or cpp.count('L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]);')!=1:raise ValueError('unknown correlated Gram law')
        cpp=cpp.replace(key,key+'\n'+cs)
        cpp=cpp.replace('auto mv=gram(v);','auto mv=gram(v); auto shift=affine_change(t,v); for(int k=0;k<3;k++)mv[k]=mv[k]+shift[k];')
        cpp=cpp.replace('L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]);','delta[k]=delta[k]+shift[k];L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]);')
        cpp=cpp.replace('    rest.open(','''    ifstream mat("spatial-matrix.f64",ios::binary);affine_controls.resize(4*(nt-1)+1);
    for(auto& row:affine_controls){mat.read(reinterpret_cast<char*>(row.data()),6*sizeof(double));for(double x:row)if(!isfinite(x))return 10;}
    if(!mat||mat.peek()!=ifstream::traits_type::eof())return 11;
    rest.open(''')
        matrices.astype('<f8').tofile('spatial-matrix.f64')
    net_den=law.DEN if net_den is None else int(net_den)
    reference_den=net_den if reference_den is None else int(reference_den)
    big=max(net_den,reference_den)
    if min(net_den,reference_den)<=0 or net_den&(net_den-1) or reference_den&(reference_den-1) or int(np.abs(Y).max())*(big//net_den)+int(np.abs(reference).max())*(big//reference_den)>=2**53:raise ValueError('control differences would not be exactly representable')
    if Path('full-static-metric.meta').exists():
        def exact_replace(a,b):
            nonlocal cpp
            if cpp.count(a)!=1:raise ValueError('unrecognized fixed tensor hook: '+a)
            cpp=cpp.replace(a,b)
        exact_replace('double weight1,factor;', '#include "full_static_metric.hpp"\n'+'double weight1,factor;')
        exact_replace('    rest.open(', '    read_full_tensor();\n    rest.open(')
        hook='    for(int k=0;k<3;k++){L[k]=mv[k]-lo*ref[k];U[k]=hi*ref[k]-mv[k];}'
        exact_replace(hook,r'''    auto hh=static_tensor_jet(i,j,I(t.x0,t.x1),I(t.y0,t.y1));
    Tang id={V3{I(1),I(0),I(0)},V3{I(0),I(1),I(0)}};id=whiten(id,f,c,h);V3 hc{};
    for(int x=0,k=0;x<2;x++)for(int y=x;y<2;y++,k++){
        hc[k]=full_alpha*I(factor)*ref[k]+id[x][0]*id[y][0]*hh[0]+(id[x][0]*id[y][1]+id[x][1]*id[y][0])*hh[1]+id[x][1]*id[y][1]*hh[2];
        L[k]=mv[k]-lo*ref[k]-lo/I(factor)*hc[k];U[k]=hi*ref[k]-mv[k]+hi/I(factor)*hc[k];
    }''')
        exact_replace('L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]);','L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]-lo/I(factor)*hc[k]);')
        exact_replace('U[k]=both(U[k],(hi-I(1))*ref[k]-delta[k]);','U[k]=both(U[k],(hi-I(1))*ref[k]-delta[k]+hi/I(factor)*hc[k]);')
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
