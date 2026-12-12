"""Extend the inherited first-difference cardinal table and test the compiled second-derivative evaluator itself."""
from pathlib import Path
from contextlib import contextmanager
import hashlib
def digest(path):
    data=path.read_bytes()
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
OLD='''    if(dx&&!g.sx.empty())return g.sx[pos];if(dy&&!g.sy.empty())return g.sy[pos];'''
NEW='''    if(dx<0||dy<0||dx+dy>2)throw 121;
    if(dx+dy==2){
        I a=ctrl(g,k,i,j,c);
        if(dx==2)return I(g.nx)*I(g.nx)*(a-I(2)*ctrl(g,k,i-1,j,c)+ctrl(g,k,i-2,j,c));
        if(dy==2)return I(g.ny)*I(g.ny)*(a-I(2)*ctrl(g,k,i,j-1,c)+ctrl(g,k,i,j-2,c));
        return I(g.nx)*I(g.ny)*(a-ctrl(g,k,i-1,j,c)-ctrl(g,k,i,j-1,c)+ctrl(g,k,i-1,j-1,c));
    }
''' + OLD
TEST=r'''
void verify_cardinal_six_jet(){
    Grid test{5,12,13,3,1,{}};test.c.resize(12*13*3);
    for(int i=0;i<12;i++)for(int j=0;j<13;j++){
        test.c[(13*i+j)*3]=i*i;test.c[(13*i+j)*3+1]=i*j;test.c[(13*i+j)*3+2]=j*j;
    }
    shears.push_back(std::move(test));box_power_cache.clear();
    for(int a=0;a<=2;a++){
        int b=2-a;auto z=power_value(shears.back(),0,0,5,6,I(.2,.8),I(.1,.9),a,b);
        double expect[3]={double(a==2?288:0),double(a==1?156:0),double(b==2?338:0)};
        for(int k=0;k<3;k++)if(!(z[k].l<=expect[k]&&expect[k]<=z[k].h&&z[k].h-z[k].l<.00001))throw 122;
    }
    box_power_cache.clear();shears.pop_back();
    cerr<<"Actual material-table second derivatives proved on the independent polynomial controls. "<<12<<" "<<13<<endl;
}
'''
@contextmanager
def verified_second_differences():
    orig=Path('original_registered_tensor.cpp');header=Path('frozen_product_tile.hpp');cpp=Path('joined_metric.cpp')
    if digest(orig)!='ff225b5416262b8f88e75d9bfd218c6d157641b5':raise ValueError('different base table')
    base=orig.read_text();oldh=header.read_text();oldc=cpp.read_text()
    hook='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if base.count(OLD)!=1 or oldc.count(hook)!=1:raise ValueError('unknown compile-time cardinal hooks')
    try:
        orig.write_text(base.replace(OLD,NEW));header.write_text(oldh+'\n'+TEST)
        cpp.write_text(oldc.replace(hook,hook+'\n    verify_cardinal_six_jet();'));yield
    finally:orig.write_text(base);header.write_text(oldh);cpp.write_text(oldc)
